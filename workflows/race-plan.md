# Workflow — Race plan and race week

**Triggers:** "race plan", "pre-race guide", "race week", or T-10 days before any race on the scoreboard. It produces one sparse race-morning doc plus the race-week calendar.

## 1. Load
- **`athlete/RACE_HISTORY.md`: the projection table, plus that race's recap** (Grep the race name). **Anchor every projection to the athlete's own finishes on that course before any model.** Models built from generic speed or FTP regularly miss by hours on long off-road races. If the race isn't in RACE_HISTORY yet, pull the history with `search_activities(<race name>)` → `get_activity_details`.
- `coaching/PRINCIPLES.md` §1, **pacing ceilings by duration** (always NP/IF). 12 h+: `coaching/modules/ultra.md`.
- `athlete/FUELING.md`: rates, carriage, caffeine, carb load, pre-race meal, alcohol cutoff. **Mostly TBD** (they skipped fueling at onboarding)? Ask onboarding topic 7 first (`workflows/onboard.md` §2c), with its why line, and fill the card.
- `athlete/STATE.md`: the race's scoreboard. Any item that's still open becomes a race-week risk to name.
- `athlete/SINGLESPEED.md` (singlespeed races only).
- Anything already in `races/<race>/`.

## 2. Decide with the athlete
- **Goal and projection band,** anchored as above, and the *reason* for the goal (time, seeding, fun, rehearsal).
- **Pacing:**
  - the ceiling as NP/IF for the duration, plus an HR cap;
  - the start strategy (mass start: how long to go with it, and the settle target);
  - where the race is won or lost.
- **Fueling:** g/hr by phase, bottle and bag plan, caffeine timing **relative to the actual start time**, pre-race meal timing, sodium.
- **Stop and aid budget:** stated explicitly, never buried.
- **Kit and equipment:** bike setup, tires and pressure, gearing, weather layers. Below 5 °C, use the cold notes in `library/PROTOCOL.md` and extend the warmup.
- **Warmup:** canonical WU-GR-FULL (`library/WORKOUT_REFERENCE.md`), timed to the start and to access to the start corral. Long races may need little more than the first easy miles.
- **Resets** (long races): the athlete's limiter resets at every stop, if PROFILE lists any.
- **In-race capture:** a wrapper bag or intake tally; a 10-second voice memo at each stop (time, limiter, stomach, last intake); a crew log if there's a crew; a note the same night.

## 3. Race-week calendar (via `workflows/calendar-push.md`)
| When | What |
|---|---|
| T-7 | Alcohol cutoff (A/B races), sleep banking starts |
| T-4/5 | Openers (MIX-2: 45–60 min Z2 with 3 × 1 min Z5 and 2 × 30 s Z6) |
| T-3 → T-1 | Carb load (A/B races of ~6 h+: 3 days per FUELING). **Short races: one high-carb day at T-1.** |
| T-1 | Short shake-out with 2–3 × 1 min race-effort openers, plus a kit and bike check |
| Race day | A NOTE card with the plan's key numbers; the race event (RACE_A/B/C) |

Body Care cards continue (if active): race-week lines, then a gentle post-race card.

## 4. Write
- **`races/<race>/<RACE>_PLAN.md`:** sparse bullets at the top (the athlete reads it on race morning), context and rationale below a line.
- **STATE:** scoreboard status and race-week notes. **LOG:** a dated entry.
