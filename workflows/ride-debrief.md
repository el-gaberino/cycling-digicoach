# Workflow — Ride debrief

**Triggers:** the athlete shares a ride or asks how a ride, session, or week went. For a **race**, use `workflows/race-debrief.md`.

## 1. Pull (cheapest first)
1. `get_activity_details(id)`: duration, IF, load, HR, temperature, the athlete's notes.
2. **Structured session:** `get_activity_intervals(id)` for per-rep watts and HR.
3. **Zone time or hard-stimulus check:** `get_power_histogram(id)` (or HR histogram if there's no power).
4. **Key long ride** (≥3 h, a limiter test, or a scoreboard duration item): `get_long_ride_report(id)`. It computes everything below on the server and returns a ~3 KB digest. **Never call `get_activity_streams` for this.**

## 2. Assess
- **Against intent:** target vs actual watts, zone, and duration. For VO2 work, full intensity or it doesn't count (communication standards Rule 3).
- **Hard stimulus?** Use the zone ladder in `coaching/PLANNING.md` §5. It counts toward this week's budget.
- **Key long rides** (from `get_long_ride_report`):
  - IF by hour
  - aerobic decoupling
  - power distribution (P5/P50/P95)
  - off-power %
  - stops
  - torque minutes above Z3/Z4 (singlespeed module only)
- **Scoreboard:** mark any item this ride demonstrates (`athlete/STATE.md`).

## 3. Capture while it's fresh
Recall fades within a day of a hard long effort. Ask the athlete for:
- **when** any limiter first spoke up, and whether resets cleared it;
- **what they ate and drank** (log it in `athlete/FUELING.md` → Test log for rides ≥3 h). If FUELING is still mostly TBD, also ask onboarding topic 7 (`workflows/onboard.md` §2c) and fill the card;
- **anything that surprised them.**

## 4. Record
- `athlete/SESSION_LOG.md`: a row for any key session, long ride, or test.
- Singlespeed rides: a row in `athlete/SINGLESPEED.md` (`coaching/modules/singlespeed.md`).
- `athlete/STATE.md`: scoreboard status, if it changed.
- `athlete/LOG.md`: only for decisions or notable findings. Routine rides don't need an entry.

## Output
Keep it short. Say what the data shows, whether the ride did its job, and the one thing to carry forward. Follow the communication standards: watts and zone for any intensity advice, and cite the rule.
