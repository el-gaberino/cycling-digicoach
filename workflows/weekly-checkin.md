# Workflow — Weekly check-in (and mid-week rework)

**Triggers:** "check in", "plan my week", "what's on tap", "let's plan the week", or a crunched-week rework. It runs the model in `coaching/PLANNING.md`, so read §3–§6 and §8 of that file. **Don't load** `coaching/STRENGTH_MOBILITY.md` or `coaching/NUTRITION.md`: the templates and cards below cover what's needed.

## 1. Load (small files only)
- `athlete/STATE.md`: block, scoreboard, open items.
- The first ~40 lines of `athlete/LOG.md`: the last entries.
- `coaching/PLANNING.md`.
- `athlete/PROFILE.md` if any zone or time-budget number will be written.

## 2. Pull data (scoped; one call each)
| Call | Use |
|---|---|
| `get_readiness_snapshot(phase=<phase from the PLANNING §8 table>)` | The §8 decision, already computed: signals, P-level, suggested adjustment, and consecutive days at baseline (the recovery-exit gate). **Map the block to `phase` with the §8 table** (builds → `build`, off-season → `default`, taper → `taper`, race week → `race_week`, recovery → `recovery`) and **state the phase you used** in the check-in. **Don't recompute by hand.** |
| `get_load_summary(start_date=<last Monday>, end_date=<yesterday>)` | Last week's actuals: ride hours vs tier, longest ride, strength count, and **hard days with their source rides** (§5 ladder, already classified). |
| `get_calendar_events(days_ahead=8, include_descriptions=false)` | What's already planned. Fetch one event's text with `get_event` only when you're about to edit it. |
| Personal calendar (if a connector is available), the coming 7 days | **Scoped:** total daily load, travel, early starts and late nights, Rule #9 physical activity. Ignore meeting detail and apparent double-bookings. No connector: ask in step 3. |

## 3. Ask the athlete, in one message
1. Feel and life: sleep, stress, anything physical off the bike.
2. This week's shape: rest day, group ride, commutes, anything moving. *(No calendar connector: also ask for busy days, travel, and early starts.)*
3. Weekend window and weather.
4. *(If missing)* last week's lifts for `athlete/STRENGTH_LOG.md`, and RPE for last week's key session.
5. *(First check-in only, if PROFILE's setup fields are TBD)* onboarding topic 8 (`workflows/onboard.md` §2c), with its why line. Fill PROFILE.

## 4. Decide
1. **Tier** (floor / typical / ceiling / recovery), from the calendar, feel, and life. Separate a *time* decision from a *fatigue* decision (§8).
2. **The week's priority:** from the block (§6) plus the scoreboard item that's furthest behind. In strength-led blocks it's the strength floor.
3. **Fill in** from the tier and block composition (§3, §6). Session templates come from `library/WORKOUT_REFERENCE.md` (Grep the ID).
4. **Check:**
   - intensity budget vs sources (races > terrain/group > structured);
   - ≥48 h between hard days;
   - heavy legs never the day before a hard ride or long ride;
   - the recovery-week count (§6);
   - per-day readiness gates;
   - the rest day is the athlete's (never propose trading it for load).

## 5. Confirm (one table, then wait for the athlete's OK)
`Day | Session | Duration | TSS | Hard?` Then one line each:
- "**N hard stimuli:** sources…"
- "**Priority:** …"
- "**Scoreboard items advanced:** …"

## 6. Push
Follow `workflows/calendar-push.md`: ride and strength events, plus Body Care cards through the end of the week (if the module is active).

## 7. Close
- **Overwrite `athlete/STATE.md`** in place (tier, priority, scoreboard status, open items). Keep it small.
- **Add a dated entry at the top of `athlete/LOG.md`:** readiness numbers, tier and why, priority, hard-stimulus count, scoreboard changes, anything the athlete decided.
- **Append rows** to `athlete/SESSION_LOG.md` (last week's key session and long ride) and `athlete/STRENGTH_LOG.md`.
- **Commit** the changed files: `Check-in YYYY-MM-DD`.

## Mid-week rework (crunched week)
- Run the same reads (calendar and readiness especially).
- **Re-tier down**, protect the week's priority, **never double up**, and cut for sleep and calendar friction first.
- If the athlete says balance matters more this week, honor it. The job is the cut that costs least, not arguing them out of it.
