# Workflow — Race debrief

**Triggers:** a completed race. Do it **within 1–2 days.** The felt account fades fast after a long effort.

## 1. Capture the felt account first, before any data
Ask the athlete, in one message:
- when any limiter (`athlete/PROFILE.md` → Limiters) first spoke up, and whether resets cleared it;
- fueling: what went in, and where it fell off;
- stops: where and why;
- low points and turnarounds;
- equipment or logistics issues;
- what they'd change.

Pull in voice memos, a wrapper tally, or a crew log if they exist.

## 2. Data
- `get_activity_details(id)`: moving and elapsed time, IF, load, HR, temperature.
- **`get_long_ride_report(id, stop_min_minutes=3)`** returns the digest from the server; no subagent or raw streams needed:
  - NP/IF and HR by hour;
  - time over LTHR;
  - off-power %;
  - stops ≥3 min (where and how long);
  - torque minutes above Z3/Z4 (singlespeed module only);
  - decoupling.

  For per-lap or per-landmark splits, add `get_activity_intervals(id)`. Use a subagent with streams only for a question the report can't answer.
- **Metrics basis:** compute power-relative figures against the FTP in force on race day, and state it. Race rows are frozen snapshots and are never recomputed.

## 3. Write
- **`athlete/RACE_HISTORY.md`:**
  - a **projection-table row** (surface/bike, distance, moving, elapsed, NP/IF, HR, stopped, temperature, one-line takeaway);
  - a recap: result, goal vs actual, pacing execution, limiters, stops, conditions, the pre-race plan scorecard;
  - update the **cross-race projection notes** if the race taught something new.
- Singlespeed races: `athlete/SINGLESPEED.md` race log (`coaching/modules/singlespeed.md`).
- `athlete/FUELING.md` → Test log: fueling actuals. If a spec changed, update the spec too.
- **Close out the race's scoreboard** in STATE. Next comes a recovery/transition block (`coaching/PLANNING.md` §6): set its dates and its return-to-structure gate.
- LOG entry; `races/<race>/` notes.
