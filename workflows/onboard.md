# Workflow — Onboard (first run)

**Triggers:** `/onboard`, "set me up", or any coaching request when `athlete/PROFILE.md` doesn't exist. It turns intervals.icu data plus one intake conversation into the athlete's own files in `athlete/`. Plan for ~20–30 minutes (~15 if they skip the optional section). **The athlete is new to this system:** explain each step in a sentence, avoid jargon (or define it once), and never assume they know a file or a template ID.

**Ends with:** `athlete/` filled from `templates/athlete/`, a reviewed PROFILE, one commit, and a pointer to `/block-plan`.

**When the data and the intake disagree:**
- **Data wins** for what happened: weekly hours, ride types, power, HR, past race results.
- **The athlete wins** for who they are and what they want: name, location, goals, races, preferences, injuries.
- **Weight and age:** use what the athlete says (if they skipped fueling, use intervals.icu's weight and say so); note the intervals.icu value if it differs by more than ~2 kg or a year, and suggest they update intervals.icu.
- **Every disagreement gets named** in the review (§5), never silently resolved.

---

## 0. Preflight
1. **Already onboarded?** If `athlete/PROFILE.md` exists, stop. Ask whether they want to update specific facts (edit PROFILE directly) or start over (rename `athlete/` to `athlete_old_<date>/` first; never delete it).
2. **MCP connection:** call `get_athlete_profile`. If it fails or the tool doesn't exist, stop and run `/setup` (`workflows/setup.md`). Don't continue on guesses.
3. **Confirm the account, with more than a name.** Profile names are often usernames. Show these and ask "Is this you?":
   - the profile name and city (if set);
   - the number of rides in the last 4 weeks and the most recent ride's date and name (`get_recent_activities(days_back=28, limit=5)`).

   A wrong athlete ID is the most common setup mistake. If they hesitate, stop and re-check `.env` (`workflows/setup.md` §4). **Don't write email or date of birth** from the profile into any file.
4. Say what happens next in two lines: you'll pull their data, go through a short set of questions one topic at a time, write their files, and they'll review the result.

## 1. Pull data (scoped; one call each)
| Call | For |
|---|---|
| `get_sport_settings` | FTP (indoor/outdoor), LTHR, Max HR, and power/HR zone tables for the Ride group. Older connector versions return FTP only; whatever's missing becomes an intake question (topic 6, FTP and heart rate). |
| `get_fitness_summary` | CTL, ATL, TSB (if TSB is missing, it's CTL − ATL) |
| `get_load_summary(start_date=<Monday 12 full weeks ago>, end_date=<last Sunday>)` | **Actual** weekly hours, hard days, longest rides: the basis for the time budget. Use `totals.median_ride_hours_full_weeks` and the min/max, not the mean (one big week skews it); weeks marked `partial` don't count. |
| `get_load_summary(start_date=<Monday ~52 weeks ago>, end_date=<last Sunday>, totals_only=true)` | Twelve-month hours, load, median week, and the five longest rides (~1 KB). |
| `get_power_curves(days_back=365)` and `get_power_curves(days_back=42)` | Power profile (5 s, 1, 5, 20, 60 min). **Ignore the zone table these return;** zones come from §3. |
| `get_wellness_data(days_back=28)` | Whether HRV / RHR / sleep sync at all, and the baselines |
| `get_calendar_events(days_ahead=365, include_descriptions=false)` | Races already on the calendar (RACE_A/B/C). Read the events, not the summary counts. |
| `get_ride_type_calibration(days_back=365)` | Only if there are ≥8 weeks of rides. Calibrated IF table. |

- **No power data** in the last 12 weeks: note it. Zones and targets will be HR-based; say so plainly in step 2.
- **Very little data** (<4 weeks of rides): say so. The time budget and IF table come from the intake instead, labeled as estimates.
- **FTP sanity check:** compare FTP with ~95% of the best 20 min in the last 42 days. More than ~5% apart, or FTP older than ~60 days: flag it as **possibly stale**, and treat every zone as provisional until a test.

**Present a short summary before asking anything**, in plain words: FTP/LTHR/Max HR as intervals.icu has them (and what's missing), the last 12 weeks' median and range of weekly hours, the ride mix (road / gravel / MTB / indoor / commutes), CTL now, the power profile, wellness data yes/no, and any races found on the calendar.

## 2. Intake (preview first, then one topic at a time)
**Don't send a wall of questions.** Show the whole list once so they know what's coming, then go topic by topic, **2–3 short questions per message**. After each answer, acknowledge it in a line (and mention anything the data already shows, e.g. "your rides cluster on Saturdays, so I'll treat that as your long-ride day unless you say otherwise"), then move to the next topic. **"Don't know" and "skip" are always fine;** those fields become TBD.

**2a. The preview.** Send this as one message (adapt the wording, keep it short):

> Here's everything I'll ask, so you can see it all up front. We'll go one topic at a time; short answers are fine.
>
> **The essentials** (needed to plan your training):
> 1. **You:** name, where you live, age, riding background
> 2. **Your races:** what, when, how long, how important, and what would make the season a success
> 3. **Your week:** hours you usually have, your rest day, group rides, commutes
> 4. **Your body:** injuries, aches, anything a PT is working on
> 5. **Strength:** what you do now and what equipment you have
> 6. **FTP and heart rate:** how your numbers were set
>
> **Optional** (you can skip this whole section):
> 7. **Fueling:** what you eat and drink on long rides
> 8. **Setup:** trainer, wellness device, calendar, bikes
>
> Ready? Let's start with you.

**2b. The essentials, one topic per message.** Open each topic with its **why line** (in italics, as below): one sentence, two at most, saying concretely what changes in their plan. No jargon (no "CTL", "scoreboard", "tier"). Then ask the questions.
1. **You.**
   *Why: this sets your local climate and season for heat, cold, and indoor months. Your age matters too: past 40, I build in more recovery between hard days.*
   What should I call you? Where do you live (city/region)? How old are you, and what's your riding background (disciplines, years, racing)?
2. **Your races.**
   *Why: I plan backward from your main race. Each race gets a short list of things to prove before race day (like one ride of race length by a set date), and your past results there anchor your pacing and time goals.*
   - *If races were found on the calendar:* "I found these on your intervals.icu calendar: <list>. Which are you racing, and is the priority right?"
   - For each target event: the **exact name** (as it would appear in a ride title), date, distance, expected duration, surface and bike, and priority (**A** = the season's goal, **B** = important, **C** = training race). Done it before? Which year(s), and what happened?
   - What would make this season a success?
   - *Ask for one race at a time if they have several.*
3. **Your week.**
   *Why: every week gets built from the time you actually have. Your "busy week" number is the floor I design first, so a rough week still has a plan that works. Your rest day stays yours. I'll never suggest giving it up to fit in more riding.*
   - Hours per week in a **normal** week, a **busy** week (the floor you can protect), and a **great** week (the ceiling).
   - Usual rest day, any regular group ride (day, what it's like), commutes, when long rides happen, and anything the plan must work around (family, work, travel).
   - *Split into two messages if the first answer is long.*
4. **Your body.**
   *Why: anything that tends to flare up gets planned around: strength and mobility work aimed at it, and quick resets on long rides. If a PT gave you exercises, theirs come first.*
   Any injuries, recurring pain, or anything a PT/physio is treating? What fails first on a long ride (back, neck, hands, knees, legs, stomach)?
5. **Strength.**
   *Why: strength sessions get built around your equipment and space, and placed so they don't hurt your key rides (heavy legs never the day before a hard or long ride).*
   What do you do now (or nothing)? How many sessions a week would you realistically do? What equipment and space do you have?
6. **FTP and heart rate.**
   *Why: every workout target is in watts from your FTP, so an old or guessed number makes every session too hard or too easy. If it looks stale, I'll suggest a test before the first hard block.*
   How was your current FTP set (test, date)? Indoor and outdoor different? Power meter on each bike? *(If `get_sport_settings` didn't return them: LTHR and Max HR, if known, from intervals.icu → Settings → the Ride sport, or a recent test.)*

**2c. The optional section.** Before asking, say something like:

> That's the essentials. The last two topics are optional. You can skip both: I'll ask about fueling the first time you debrief a long ride or plan a race, and about your setup at your first check-in. Answering now gives your coach a fuller picture from day one, which makes the first plans fit you better. Want to do them, or skip?

If they skip, mark every field TBD and move on. If they go ahead:

7. **Fueling.**
   *Why: I use this to set how many carbs per hour to practice on long rides, and to build race-day fueling from what your gut is actually used to, not a generic chart.*
   Your weight; what you eat and drink on long rides now (roughly g carbs/hr if you know it); allergies or foods you avoid; daily caffeine; any GI trouble or cramping in races.
8. **Setup.**
   *Why: this tells me how far to trust your heart rate on the trainer, whether I can use your sleep and HRV to judge how recovered you are, and whether I can read your calendar to spot busy days.*
   Do you run hot on the trainer (cooling setup)? Which device syncs HRV/RHR/sleep to intervals.icu, if any? Is a personal calendar connected to Claude (e.g. Google Calendar)? What bikes do you ride (race bike, training bike, trainer and app); singlespeed?

## 3. Decide modules and the starting point
- **Modules** (`athlete/PROFILE.md` → Active modules):
  - `ultra` if any A or B race is ~8 h+;
  - `singlespeed` if they race or train singlespeed;
  - `body-care` if they have PT prescriptions or want a daily mobility card on the calendar. Explain it in one line and let them choose.
- **Time budget — a decision, made with the athlete.** Compare their typical / floor / ceiling with the 12-week median and range. If the stated "normal" is well above what the data shows, **propose** building the typical week from the data ("weeks start from real capacity", `coaching/PLANNING.md`) and say what that means in one line (e.g. "plan for 6 h; anything above is a bonus"). Same check for the floor: if most recent weeks were below it, say so. **Put the proposal in the §5 review as a choice; the athlete decides.**
- **Zones:** power and HR zones from the `get_sport_settings` zone tables (they match intervals.icu). If those are missing, compute power zones from FTP with the percentages and rounding in `workflows/ftp-change.md` step 1, and HR zones from LTHR (topic 6). If LTHR is unknown, leave HR zones TBD, record the highest HR seen recently as a placeholder Max HR (labeled observed), and suggest a test.
- **Ride-type IF:** copy the calibration result (category × duration, median IF, n) into PROFILE if it was run; otherwise leave the table pointing at `coaching/PLANNING.md` §7 defaults.
- **Strength program:** pick by where the season is (`coaching/STRENGTH_MOBILITY.md` → Strength by phase):
  - **Next A race more than ~16 weeks away:** the off-season (strength-led) program.
  - **Closer:** the default Session A/B (Current A/B sessions).
  - Adapt to their equipment with the substitutions table (under Equipment). Match the session count to their answer in topic 5 (Strength).
  - Loads stay "establish at first session". Never lifted: start with the lowest-complexity variants and say so.
- **Fueling:** fill what they told you (or TBD if they skipped the optional section). Any rate they haven't actually done is TBD, with a starting point from `coaching/NUTRITION.md` labeled **estimate**.

## 4. Write the files
Copy from `templates/athlete/` into `athlete/`. Always: `PROFILE.md`, `STATE.md`, `LOG.md`, `SESSION_LOG.md`, `STRENGTH_LOG.md`, `RACE_HISTORY.md`, `FUELING.md`. Only with the module: `SINGLESPEED.md` (singlespeed), `Daily Body Care.md` and `BODY_CARE_CARDS.md` (body-care). Also create the empty folders `races/`, `reviews/`, `references/` (with a `.gitkeep`).

- Replace `<Name>`, dates, and every field you have a value for. **Leave TBD where you don't.** Don't invent numbers (`CLAUDE.md` hard rule 1). Remove template guidance lines that don't apply (e.g. commute lines for a non-commuter).
- **PROFILE:** everything from steps 1–3.
- **RACE_HISTORY:** for each target race they've done before, `search_activities(<exact race name>)`; confirm the match with the athlete if the date or distance looks off. For each edition, `get_long_ride_report(id)` gives NP/IF, HR, stops, and temperature; add a projection-table row and state the FTP used. *(Older connector versions report IF in `get_activity_details` as a percent, e.g. 77.9 → 0.78.)* Recaps can wait for a `race-debrief`.
- **STATE:** the season table (races with priority, expected duration, and a status: confirmed / unconfirmed), "Block: not yet planned — run `/block-plan`", the "Now" section left as "filled at the first check-in", and open items (e.g. FTP test due, TBD fields worth filling).
- **LOG:** first entry, `**<date> — Onboarded.**`: data summary, budget decision and why, modules, data-vs-intake disagreements, open items.
- **Body Care (if active):** if they shared PT prescriptions, put them in `Daily Body Care.md`; otherwise seed the daily minimum from `coaching/STRENGTH_MOBILITY.md` → Mobility Structure. Render `BODY_CARE_CARDS.md` from it per `workflows/templates/body-care.md`.

## 5. Review with the athlete
Show a short summary, not the files:
- name, location, modules;
- FTP / LTHR / Max HR and the Z2, Z4, and Z5 watt ranges. **If FTP is flagged stale, say the zones are provisional** and suggest a test before the first hard block (`coaching/PLANNING.md` §9);
- **the budget decision** (§3): their numbers, the data, your proposal, and the choice;
- the default weekly shape;
- races by priority, with any unconfirmed ones called out;
- limiters noted;
- **every data-vs-intake disagreement** and how it was recorded;
- the TBD list (what's still unknown, and which items matter first).

Ask for corrections and the budget choice in one message. Apply them everywhere they appear (PROFILE, STATE, LOG).

## 6. Close
- **Commit** `athlete/`, `races/`, `reviews/`, `references/`: `Onboard <name>`. This commits locally only. Never push to `upstream`.
- **Calendar safety:** onboarding writes nothing to the intervals.icu calendar.
- **Tell them what's next**, in plain words:
  1. `/block-plan` now (or next session) to plan the weeks up to the first target race.
  2. `/weekly-checkin` once a week, usually the day before the week starts.
  3. After a ride they want feedback on: `/ride-debrief`. After a race: `/race-debrief`. After lifting: `/strength-log`.
  4. Their files live in `athlete/`, which they can read and edit anytime. Everything else is the shared engine; ask before changing it.
