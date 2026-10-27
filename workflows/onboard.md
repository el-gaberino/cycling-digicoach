# Workflow — Onboard (first run)

**Triggers:** `/onboard`, "set me up", or any coaching request when `athlete/PROFILE.md` doesn't exist. It turns intervals.icu data plus one intake conversation into the athlete's own files in `athlete/`. Plan for ~20–30 minutes. **The athlete is new to this system:** explain each step in a sentence, avoid jargon (or define it once), and never assume they know a file or a template ID.

**Ends with:** `athlete/` filled from `templates/athlete/`, a reviewed PROFILE, one commit, and a pointer to `/block-plan`.

---

## 0. Preflight
1. **Already onboarded?** If `athlete/PROFILE.md` exists, stop. Ask whether they want to update specific facts (edit PROFILE directly) or start over (rename `athlete/` to `athlete_old_<date>/` first; never delete it).
2. **MCP connection:** call `get_athlete_profile`. If it fails or the tool doesn't exist, stop and send them to `SETUP.md` → Troubleshooting. Don't continue on guesses.
3. **Confirm the account:** "I'm connected to intervals.icu athlete **<name from profile>**. Is that you?" A wrong athlete ID is the most common setup mistake.
4. Say what happens next in two lines: you'll pull their data, ask one batch of questions, write their files, and they'll review the result.

## 1. Pull data (scoped; one call each)
| Call | For |
|---|---|
| `get_athlete_profile` | Name, weight, location if set |
| `get_sport_settings` | FTP (indoor/outdoor), LTHR, Max HR, zone bounds per sport. Note when FTP was last changed if shown. |
| `get_fitness_summary` | Current CTL / ATL / TSB |
| `get_load_summary(start_date=<12 weeks ago>)` | **Actual** weekly hours, load, hard days, longest rides — the basis for the time budget |
| `get_power_curves(days_back=365)` and `get_power_curves(days_back=42)` | Power profile (5 s, 1, 5, 20, 60 min) |
| `get_wellness_data(days_back=28)` | Whether HRV / RHR / sleep sync at all, and the baselines |
| `get_calendar_events(days_ahead=365, include_descriptions=false)` | Races already on the calendar (RACE_A/B/C) |
| `get_ride_type_calibration(days_back=365)` | Only if there are ≥8 weeks of rides. Calibrated IF table. |

- **Twelve-month totals** (hours, TSS, CTL peak): `get_load_summary(start_date=<365 days ago>)`. If the result is large, run it in a subagent and keep only the totals.
- **No power data** in the last 12 weeks: note it. Zones and targets will be HR-based; say so plainly in step 2.
- **Very little data** (<4 weeks of rides): say so. The time budget and IF table come from the intake instead, labeled as estimates.

**Present a short summary before asking anything:** FTP/LTHR/Max HR as intervals.icu has them, last 12 weeks' average and range of weekly hours, CTL now, the power profile, wellness data yes/no, and races found. Flag an FTP older than ~60 days or one that looks off against recent 20-min power (≈95% of best 20 min is a rough sanity check, not a replacement for a test).

## 2. Intake (ask all at once; two messages at most)
Number the questions so they can answer by number. **"Don't know" and "skip" are fine answers;** those fields become TBD.

**Round 1 — needed to plan:**
1. **Name** (or what to call you), **location** (city/region), **age**.
2. **Riding background:** disciplines, years riding, racing experience.
3. **Target events:** for each, the name, date, distance, expected duration, surface and bike, and priority (**A** = the season's goal, **B** = important, **C** = training race). Done it before? When, and what happened?
4. **Time:** hours per week in a **normal** week, a **busy** week (the floor you can protect), and a **great** week (the ceiling). Compare with the data from step 1 and say so if they differ a lot.
5. **Weekly shape:** usual rest day, any regular group ride (day, what it's like), commutes (routes, length), when long rides happen.
6. **Body:** injuries, recurring pain, or anything a PT/physio is treating. What fails first on a long ride (back, neck, hands, legs, stomach)?
7. **Strength:** what you do now (or nothing), and the equipment and space you have.
8. **FTP:** how was the current FTP set (test protocol, date)? Indoor and outdoor different? Power meter on the outdoor bike?

**Round 2 — fills in the details (can be skipped now and added later):**
9. **Fueling:** weight; what you eat and drink on long rides now (roughly g carbs/hr if known); allergies or foods you avoid; daily caffeine; any GI trouble in races.
10. **Indoor:** run hot on the trainer? Cooling setup?
11. **Wellness:** which device syncs HRV/RHR/sleep to intervals.icu, if any?
12. **Calendar:** is a personal calendar connected to Claude (e.g. Google Calendar)? If not, check-ins will just ask about the week.
13. **Bike:** singlespeed? Anything else about equipment that matters.
14. **Why:** what would make this season a success?

## 3. Decide modules and the starting point
- **Modules** (`athlete/PROFILE.md` → Active modules):
  - `ultra` if any A or B race is ~8 h+;
  - `singlespeed` if they race or train singlespeed;
  - `body-care` if they have PT prescriptions or want a daily mobility card on the calendar. Explain it in one line and let them choose.
- **Time budget:** typical / floor / ceiling from the intake, sanity-checked against the 12-week data. If the stated "normal" is well above what the data shows, propose building from the data (`coaching/PLANNING.md` — "weeks start from real capacity") and let them decide.
- **Zones:** power zones from FTP using the standard percentages (`workflows/ftp-change.md` step 1). HR zones from `get_sport_settings`. If intervals.icu has no LTHR, leave HR zones TBD and suggest a test.
- **Ride-type IF:** the calibration result if run; otherwise leave the table pointing at `coaching/PLANNING.md` §7 defaults.
- **Strength program:** build Session A/B from the default in `coaching/STRENGTH_MOBILITY.md` → Current A/B sessions, adapted to their equipment and any injury. Loads stay "establish at first session". If they've never lifted, start with the module's lowest-complexity variants and say so.
- **Fueling:** fill what they told you. Any rate they haven't actually done is TBD, with a starting point from `coaching/NUTRITION.md` labeled **estimate**.

## 4. Write the files
Copy from `templates/athlete/` into `athlete/`. Always: `PROFILE.md`, `STATE.md`, `LOG.md`, `SESSION_LOG.md`, `STRENGTH_LOG.md`, `RACE_HISTORY.md`, `FUELING.md`. Only with the module: `SINGLESPEED.md` (singlespeed), `Daily Body Care.md` and `BODY_CARE_CARDS.md` (body-care). Also create the empty folders `races/`, `reviews/`, `references/` (with a `.gitkeep`).

- Replace `<Name>`, dates, and every field you have a value for. **Leave TBD where you don't.** Don't invent numbers (`CLAUDE.md` hard rule 1).
- **PROFILE:** everything from steps 1–3.
- **RACE_HISTORY:** for each target race they've done before, `search_activities(<race name>)` → `get_activity_details` for each edition, and add a projection-table row (state the FTP used). Recaps can wait for a `race-debrief`.
- **STATE:** the season table (races with priority and expected duration), "Block: not yet planned — run `/block-plan`", and open items (e.g. FTP test due, TBD fields worth filling).
- **LOG:** first entry, `**<date> — Onboarded.**`: data summary, budget decision and why, modules, open items.
- **Body Care (if active):** if they shared PT prescriptions, put them in `Daily Body Care.md`; otherwise seed the daily minimum from `coaching/STRENGTH_MOBILITY.md` → Mobility Structure. Render `BODY_CARE_CARDS.md` from it per `workflows/templates/body-care.md`.

## 5. Review with the athlete
Show a short summary, not the files:
- name, location, modules;
- FTP / LTHR / Max HR and the Z2, Z4, and Z5 watt ranges;
- weekly budget (typical / floor / ceiling) and the default weekly shape;
- races by priority;
- limiters noted;
- the TBD list (what's still unknown, and which items matter first).

Ask for corrections in one message. Apply them.

## 6. Close
- **Commit** `athlete/`, `races/`, `reviews/`, `references/`: `Onboard <name>`. This commits locally only. Never push to `upstream`.
- **Calendar safety:** onboarding writes nothing to the intervals.icu calendar.
- **Tell them what's next**, in plain words:
  1. `/block-plan` now (or next session) to plan the weeks up to the first target race.
  2. `/weekly-checkin` once a week, usually the day before the week starts.
  3. After a ride they want feedback on: `/ride-debrief`. After a race: `/race-debrief`. After lifting: `/strength-log`.
  4. Their files live in `athlete/`, which they can read and edit anytime. Everything else is the shared engine; ask before changing it.
