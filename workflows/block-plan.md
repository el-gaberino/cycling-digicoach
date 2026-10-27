# Workflow — Plan a block (phase transition or new target race)

**Triggers:** a block ending, a new race on the calendar, "plan the next N weeks", or the end of a recovery block. It sets the season and block levels of `coaching/PLANNING.md`, and weekly check-ins fill in the weeks. Right after `/onboard`, this is the first workflow to run.

## 1. Load and pull
- `athlete/STATE.md`, `athlete/PROFILE.md` (limiters, time budget, active modules), and `coaching/PLANNING.md` §2 and §6. For a 6 h+ race with `ultra` active, also `coaching/modules/ultra.md`.
- `get_calendar_events(days_ahead=<to race + 7>)` for race events (RACE_A/B/C) and trips or holidays.
- **The race's history:** `athlete/RACE_HISTORY.md` first; otherwise `search_activities(<race>)` → `get_activity_details` for each prior edition (time, IF, HR, load).
- Readiness: `get_readiness_snapshot()`, which includes the recovery-exit streak.
- Recent capacity: `get_load_summary(start_date=<~8 weeks ago>)` for hours per week, hard days, and the longest rides.
- For a capability gap: power-curve bests from PROFILE, or `get_power_curves` for a recent window only.

## 2. Build
1. **Block type and dates** (§6), counting back from the race. Include the recovery-exit gate if coming out of recovery.
2. **Race demand vs current capability.** Duration, intensity pattern (IF band from history), start dynamics, terrain, and conditions, set against current bests and limiters. **Name the gap.**
3. **Scoreboard:** 6–10 items using the §2 types, each with a target and a by-date. Include **logistics items that change the plan** (start time, bike, travel).
4. **Week sketch:** per week, the tier, the week's priority, hard-day sources (races, group rides, structured), and the long ride. Place known trips and events.
5. **Strength emphasis** for the block (§6). Include any holds, e.g. "lower body held until after the race".

## 3. Ask the athlete, in one message
Only what changes the plan:
- the goal and why;
- equipment or bike;
- known conflicts and trips (and whether a trip day can hold a ride);
- hard-day sources available (group rides, local races, indoor racing);
- appointments (PT, physio) that shape strength;
- readiness gut-check.

## 4. Write
- **`athlete/STATE.md`:** the block, the week table, and the scoreboard.
- **`athlete/LOG.md`:** a dated entry with the anchor, the gap, the decisions, and what's open.
- **`athlete/PROFILE.md`:** only durable facts (history, recurring group rides).
- **Commit.** The first weekly check-in of the block pushes the calendar.
