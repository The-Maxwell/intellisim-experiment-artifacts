"""Thin IntelliSim REST client (harness spec §3).

Single class over requests.Session. Auth = auth-mock client_credentials bearer
(re-minted once on 401). Idempotent GETs retry 3x with backoff; state-changing
verbs are NEVER auto-retried (the ensemble layer re-polls instead, spec §3.2).
No delete methods exist (D20).
"""

from __future__ import annotations

import random
import time
from typing import Any, Optional

import requests

DEFAULT_BASE_URL = "http://localhost:8080/api/v1/intellisim"
DEFAULT_TOKEN_URL = "http://localhost:9090/token"
DEFAULT_TIMEOUT_S = 30
DOWNLOAD_TIMEOUT_S = 300
GET_RETRIES = 3


class IntelliSimAPIError(Exception):
    """APIError envelope {code, message, fields?} with the HTTP status."""

    def __init__(self, status: int, code: str, message: str, fields: Any = None):
        super().__init__(f"HTTP {status} {code}: {message}")
        self.status = status
        self.code = code
        self.message = message
        self.fields = fields


class IntelliSimClient:
    def __init__(self, base_url: str = DEFAULT_BASE_URL, token_url: str = DEFAULT_TOKEN_URL):
        self.base_url = base_url.rstrip("/")
        self.token_url = token_url
        self.session = requests.Session()
        self._token: Optional[str] = None

    # ---- auth (spec §3.1) -------------------------------------------------

    def _mint_token(self) -> str:
        last_err: Optional[Exception] = None
        for attempt in range(GET_RETRIES):
            try:
                r = requests.post(
                    self.token_url,
                    data={"grant_type": "client_credentials"},
                    timeout=DEFAULT_TIMEOUT_S,
                )
                r.raise_for_status()
                return r.json()["access_token"]
            except Exception as e:  # noqa: BLE001 - retried, re-raised below
                last_err = e
                time.sleep(0.5 * 2**attempt + random.random() * 0.2)
        raise RuntimeError(f"auth-mock token mint failed after {GET_RETRIES} attempts: {last_err}")

    def _headers(self) -> dict:
        if self._token is None:
            self._token = self._mint_token()
        return {"Authorization": f"Bearer {self._token}"}

    # ---- core request plumbing (spec §3.2) --------------------------------

    def _request(self, method: str, path: str, *, params=None, json=None,
                 stream: bool = False, timeout: float = DEFAULT_TIMEOUT_S) -> requests.Response:
        url = self.base_url + path
        retriable = method == "GET"
        attempts = GET_RETRIES if retriable else 1
        reauthed = False
        attempt = 0
        while True:
            try:
                r = self.session.request(
                    method, url, params=params, json=json, headers=self._headers(),
                    stream=stream, timeout=timeout,
                )
            except requests.ConnectionError:
                attempt += 1
                if not retriable or attempt >= attempts:
                    raise
                time.sleep(0.5 * 2**attempt + random.random() * 0.2)
                continue

            if r.status_code == 401 and not reauthed:
                self._token = None  # re-mint once, then hard-fail (spec §3.1)
                reauthed = True
                continue
            if r.status_code >= 500 and retriable and attempt + 1 < attempts:
                attempt += 1
                time.sleep(0.5 * 2**attempt + random.random() * 0.2)
                continue
            if r.status_code >= 400:
                try:
                    body = r.json()
                except ValueError:
                    body = {}
                raise IntelliSimAPIError(
                    r.status_code,
                    body.get("code", "unknown"),
                    body.get("message", r.text[:500]),
                    body.get("fields"),
                )
            return r

    def _get_json(self, path: str, params=None) -> Any:
        return self._request("GET", path, params=params).json()

    # ---- operations (spec §3.3) -------------------------------------------

    def get_llms(self) -> Any:
        return self._get_json("/llms")

    def get_model(self, model_id: str) -> dict:
        return self._get_json(f"/models/{model_id}")

    def create_model(self, model_body: dict) -> dict:
        """POST /models — body is wrapped: {"model": {...}} (RUNBOOK §2 gotcha)."""
        return self._request("POST", "/models", json={"model": model_body}).json()

    def update_model(self, model_id: str, model_body: dict) -> dict:
        """PUT /models/:id — body is wrapped: {"model": {...}}."""
        return self._request("PUT", f"/models/{model_id}", json={"model": model_body}).json()

    def create_simulation(self, model_id: str, *, name: str | None = None,
                          description: str | None = None, steps: int | None = None,
                          seed: int | None = None, llm_generation_target: dict | None = None,
                          llm_execution_target: dict | None = None) -> dict:
        body: dict[str, Any] = {"model_id": model_id}
        if name is not None:
            body["name"] = name
        if description is not None:
            body["description"] = description
        if steps is not None:
            body["steps"] = steps
        if seed is not None:
            body["seed"] = seed
        if llm_generation_target is not None:
            body["llm_generation_target"] = llm_generation_target
        if llm_execution_target is not None:
            body["llm_execution_target"] = llm_execution_target
        return self._request("POST", "/simulations", json=body).json()

    def get_simulation(self, sim_id: str) -> dict:
        return self._get_json(f"/simulations/{sim_id}")

    def update_simulation(self, sim_id: str, body: dict) -> dict:
        """PUT /simulations/:id — FULL replace (UpdateSimulationRequest, unwrapped)."""
        return self._request("PUT", f"/simulations/{sim_id}", json=body).json()

    def generate_simulation(self, sim_id: str, *, kind: str = "full",
                            agent_uids: list[str] | None = None, parts: list[str] | None = None,
                            seed: int | None = None, llm_generation_target: dict | None = None) -> dict:
        scope: dict[str, Any] = {"kind": kind}
        if agent_uids:
            scope["agent_uids"] = agent_uids
        if parts:
            scope["parts"] = parts
        body: dict[str, Any] = {"scope": scope}
        if seed is not None:
            body["seed"] = seed
        if llm_generation_target is not None:
            body["llm_generation_target"] = llm_generation_target
        return self._request("POST", f"/simulations/{sim_id}/generate", json=body).json()

    def duplicate_simulation(self, sim_id: str, name: str | None = None) -> dict:
        body = {"name": name} if name else {}
        return self._request("POST", f"/simulations/{sim_id}/duplicate", json=body).json()

    def run(self, sim_id: str, llm_execution_target: dict | None = None) -> dict:
        body: dict[str, Any] = {}
        if llm_execution_target is not None:
            body["llm_execution_target"] = llm_execution_target
        return self._request("POST", f"/simulations/{sim_id}/run", json=body).json()

    def control(self, sim_id: str, action: str, speed_ms: int | None = None) -> None:
        body: dict[str, Any] = {"action": action}
        if speed_ms is not None:
            body["speed_ms"] = speed_ms
        self._request("POST", f"/simulations/{sim_id}/control", json=body)

    def get_steps(self, sim_id: str, from_: int = 0, to: int | None = None,
                  page: int = 1, page_size: int = 500) -> dict:
        params: dict[str, Any] = {"from": from_, "page": page, "page_size": page_size}
        if to is not None:
            params["to"] = to
        return self._get_json(f"/simulations/{sim_id}/steps", params=params)

    def export_steps(self, sim_id: str, out_path: str, *, format: str = "csv",
                     from_: int | None = None, to: int | None = None) -> str:
        """U3 streaming export written straight to disk. Returns out_path."""
        params: dict[str, Any] = {"format": format}
        if from_ is not None:
            params["from"] = from_
        if to is not None:
            params["to"] = to
        r = self._request("GET", f"/simulations/{sim_id}/steps/export",
                          params=params, stream=True, timeout=DOWNLOAD_TIMEOUT_S)
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1 << 16):
                f.write(chunk)
        return out_path

    def results_summary(self, sim_id: str) -> dict:
        return self._get_json(f"/simulations/{sim_id}/results/summary")

    def results_series(self, sim_id: str, property: str, aggregation: str, *,
                       agents: list[str] | None = None, entity_type: str | None = None,
                       from_: int | None = None, to: int | None = None) -> dict:
        params: dict[str, Any] = {"property": property, "aggregation": aggregation}
        if agents:
            params["agents"] = agents
        if entity_type:
            params["entity_type"] = entity_type
        if from_ is not None:
            params["from"] = from_
        if to is not None:
            params["to"] = to
        return self._get_json(f"/simulations/{sim_id}/results/series", params=params)

    def get_model_snapshot(self, sim_id: str) -> dict:
        return self._get_json(f"/simulations/{sim_id}/model-snapshot")

    def create_analysis(self, sim_id: str, context_message: str, language: str,
                        llm_target: dict, *, name: str | None = None,
                        selection: dict | None = None) -> dict:
        body: dict[str, Any] = {
            "context_message": context_message,
            "language": language,
            "llm_target": llm_target,
        }
        if name is not None:
            body["name"] = name
        if selection is not None:
            body["selection"] = selection
        return self._request("POST", f"/simulations/{sim_id}/analyses", json=body).json()

    def list_analyses(self, sim_id: str) -> Any:
        return self._get_json(f"/simulations/{sim_id}/analyses")

    def get_analysis(self, sim_id: str, analysis_id: str) -> dict:
        return self._get_json(f"/simulations/{sim_id}/analyses/{analysis_id}")

    def download_analysis_pdf(self, sim_id: str, analysis_id: str, out_path: str) -> str:
        r = self._request("GET", f"/simulations/{sim_id}/analyses/{analysis_id}/file",
                          params={"download": 1}, stream=True, timeout=DOWNLOAD_TIMEOUT_S)
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1 << 16):
                f.write(chunk)
        return out_path

    # ---- helpers (spec §3.4/3.5) -------------------------------------------

    def set_run_seed(self, sim_id: str, seed: int) -> dict:
        """PUT-seed on a READY sim (D21): GET → echo editable fields → PUT with
        only `seed` changed. The stored seed then describes run dynamics, not
        world generation (record world provenance separately)."""
        sim = self.get_simulation(sim_id)
        body = simulation_to_update_request(sim)
        body["seed"] = seed
        return self.update_simulation(sim_id, body)

    def wait_until(self, sim_id: str, statuses: set[str], *, interval_s: float = 2.0,
                   timeout_s: float = 600.0) -> dict:
        deadline = time.monotonic() + timeout_s
        while True:
            sim = self.get_simulation(sim_id)
            if sim.get("status") in statuses:
                return sim
            if time.monotonic() > deadline:
                raise TimeoutError(
                    f"simulation {sim_id} not in {statuses} after {timeout_s}s "
                    f"(status={sim.get('status')})"
                )
            time.sleep(interval_s)


def simulation_to_update_request(sim: dict) -> dict:
    """Map a GET /simulations/:id response to an UpdateSimulationRequest body
    (full replace): echo every editable field, strip read-only ones.

    Verified against modules/simulations/dtos.go (UpdateSimulationRequest,
    2026-07-18): name, description, steps, seed, termination, llm targets,
    agents, environment, widgets. Response agents/environment/widgets DTOs are
    the same shapes the update request takes, so they echo verbatim.
    """
    body = {
        "name": sim["name"],
        "description": sim.get("description", ""),
        "steps": sim["steps"],
        "seed": sim["seed"],
        "agents": sim.get("agents") or [],
        "environment": sim.get("environment"),
        "widgets": sim.get("widgets") or [],
    }
    if sim.get("termination") is not None:
        body["termination"] = sim["termination"]
    if sim.get("llm_generation_target") is not None:
        body["llm_generation_target"] = sim["llm_generation_target"]
    if sim.get("llm_execution_target") is not None:
        body["llm_execution_target"] = sim["llm_execution_target"]
    return body
