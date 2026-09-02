# Third-Party Notices

The PolyForm Noncommercial 1.0.0 license of this repository (see [LICENSE](LICENSE)) applies to
the IntelliSim source code, documentation, and experiment data authored by the repository owner.
It does **not** apply to the third-party files listed below, which remain under their own
licenses.

## NetLogo Models Library models (CC BY-NC-SA 3.0)

The wildfire and epidemic baselines archive the exact NetLogo Models Library models used by the
experiments (adapted only in world size / naming, as documented in the experiment reports):

- `experiments/results/exp-f/netlogo/Fire-101.nlogox`, `Fire-61.nlogox` (plus per-battery copies
  under `pilot/raw/`, `pilot-61/raw/`, `sweep-61/raw/`) — derived from **Fire**,
  Copyright 1997 Uri Wilensky, NetLogo Models Library,
  http://ccl.northwestern.edu/netlogo/models/Fire
- `experiments/results/exp-g/netlogo/epiDEM-50.nlogox` (plus per-battery copies under
  `chance-scan/raw/`, `sweep/raw/`) — derived from **epiDEM Basic**,
  Copyright 2011 Uri Wilensky, NetLogo Models Library,
  http://ccl.northwestern.edu/netlogo/models/epiDEMBasic

These files are licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 3.0
License** (CC BY-NC-SA 3.0, https://creativecommons.org/licenses/by-nc-sa/3.0/), and the copies
and derivatives here are distributed under that same license, not under PolyForm Noncommercial.
Each file retains its embedded copyright and license text.

## DejaVu fonts (Bitstream Vera / DejaVu license)

- `intellisim.core/assets/fonts/DejaVuSans.ttf`, `DejaVuSans-Bold.ttf` — DejaVu fonts
  (Bitstream Vera derivative). License text:
  `intellisim.core/assets/fonts/LICENSE-DejaVu.txt`.

## Not redistributed

- The third-party evacuation baseline for the docking experiment — **"A Bayesian Nash
  Equilibrium (BNE)-informed ABM for pedestrian evacuation in different constricted spaces"**,
  v2.0.0, by Wang, Ge & Comber (University of Leeds), GPL-3.0 — is **not included** in this
  archive. Retrieve it from CoMSES via DOI
  [10.25937/8bf3-h968](https://doi.org/10.25937/8bf3-h968); the exact file used is identified by
  SHA-256 in `experiments/results/exp-d/baseline-model/FACTSHEET.md`.
