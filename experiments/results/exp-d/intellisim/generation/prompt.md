# EXP-D Path A — neutral ODD-style generation prompt (protocol §3.2)

Composed from `results/exp-d/baseline-model/FACTSHEET.md` only — no IntelliSim jargon, no
benchmark numbers, no mention of the baseline's identity. Coordinate frame: NetLogo
(x −34..34, y −10..10) → IntelliSim 0-based (x+34, y+10), 69×21 grid, 1 cell = 1 patch = 0.7 m,
1 step = 1 tick = 0.5 s (D31).

Geometry conversion table (authoritative for refinement checks):

| Feature | NetLogo | IntelliSim cells |
|---|---|---|
| World | 69×21 patches | 69×21 cells (x 0..68, y 0..20) |
| Upper barrier block | x −5..30, y 2..8 | x 29..64, y 12..18 (36×7) |
| Lower barrier block | x −5..30, y −8..−3 | x 29..64, y 2..7 (36×6) |
| Central corridor | y −2..1 | rows 8..11 (4 rows) |
| Top passage | y 9..10 | rows 19..20 (2 rows) |
| Bottom passage | y −10..−9 | rows 0..1 (2 rows) |
| Exit | x=34, y −2..2 | x=68, rows 8..12 (5 cells) |
| Spawn strip | x ≤ −23 | x 0..11 (12 cols), all rows |

## Prompt (sent verbatim as the initial message of a fresh LLM-model chat, target gpt-4.1)

```
Create a pedestrian evacuation model of a rectangular hall.

The hall is a discrete grid of 69 by 21 cells; each cell is 0.7 m by 0.7 m (the hall is
48.3 m by 14.7 m). The boundary is closed - nobody can leave except through the exit.

Two solid rectangular obstacle blocks stand in the middle of the hall:
- an upper block occupying cells x 29..64, y 12..18;
- a lower block occupying cells x 29..64, y 2..7.
They leave three horizontal passages through the middle of the hall: a central corridor
(rows 8..11), a top passage (rows 19..20), and a bottom passage (rows 0..1).

The single exit is on the east wall: cells at x = 68, rows 8..12. A pedestrian who steps
onto an exit cell (or comes within one cell of it) immediately leaves the hall and is
removed from the simulation.

300 pedestrians start at uniformly random positions in the western strip of the hall
(columns 0..11, any row). Several pedestrians may occupy the same cell - bodies never
block one another; there are no collisions between pedestrians.

Each time step represents 0.5 seconds. Every step, each pedestrian walks toward the exit
along the shortest route around the obstacle blocks, at a base speed of 1 cell per step
(1.4 m/s). Walking speed decreases with local crowding: while the local density around a
pedestrian (pedestrians in the 3x3 cell neighbourhood, divided by the neighbourhood area
of 4.41 square meters) is 4 persons per square meter or less, they walk at full speed;
at 8 persons per square meter or more they crawl at 1/14 of base speed; between 4 and 8
the speed declines steeply with density.

The simulation ends when no pedestrians remain in the hall. Track the number of
pedestrians remaining over time.
```

Mechanical note (logged deviation from `31-generation-protocol.md` mechanics): generation is
driven via the REST API (`POST /models` with `llm_target` gpt-4.1 + `initial_message`, then
`GET /models/:id/chat/messages`) rather than the Playwright-timed UI — creation timing is not a
measured object in EXP-D (that was EXP-A), and Playwright-driven UI automation was not used for this run.
Same Level-1 code path (companion chat, async generation, merge).
