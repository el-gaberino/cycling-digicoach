# Workflow — Writing to the intervals.icu calendar

**Use this for every calendar write:** ride sessions, strength sessions, Body Care cards, notes, and race events. **Never copy text from existing calendar events.** They go stale across phases. The files named below are the source.

## Tools
- `create_event` for single events; `update_event` for changes; `bulk_create_events` for a week of cards.
- **After a bulk create, check the returned dates.** If dates come back wrong, fall back to `create_event`.
- **Never add tags.**
- Categories: `WORKOUT` for sessions and cards, `NOTE` for notes, `RACE_A/B/C` for races.
- Types: `Ride`, `VirtualRide`, `MountainBikeRide`, `GravelRide`, `WeightTraining`, `Yoga` (Body Care).

## Ride sessions
- **Indoor (Zwift or another trainer app):** set **both** `workout_doc` (it syncs to the trainer app for ERG) **and** `description`. **Outdoor:** `description` only.
- **Steps:** one per line, `- <duration> <power>` (e.g. `- 4m 300w`, `- 30s 120w`).
  - **No repeat blocks.** List every step; the API doesn't render repeats reliably.
  - Section headers (Warmup / Main Set / Cooldown) go on plain-text lines above the steps.
- **Watts** come from the zones in `athlete/PROFILE.md`. Templates come from `library/WORKOUT_REFERENCE.md`: Grep `id: <ID>` and read only that template.
- **Warmup before any Z4+ work:** the canonical **WU-GR-FULL** (Grep it in the library). Use WU-SHORT only when time forces it (≥10 min).
- **Description layout:**
  1. One coaching-context sentence.
  2. A blank line.
  3. A short structural summary (e.g. "3×30 s primers, then 2×20 min in Z4 at <watts> with 5 min easy between").
  4. The steps.
  5. Coaching notes.
- **Long rides and races:** put the athlete's on-bike resets in the ride description, if `athlete/PROFILE.md` → Limiters lists any (e.g. a hip hinge at every stop for a back limiter).
- **Fueling numbers:** load `athlete/FUELING.md` first. Never write a generic rate.
- **Load estimate:** structured workouts auto-compute from their steps; check the result is sane. For everything else, TSS = minutes × IF² / 0.6, using the IF table in `athlete/PROFILE.md` → Ride-type IF (fallback: `coaching/PLANNING.md` §7).

## Strength sessions (`WeightTraining`)
- **Content:** the athlete's current sessions in `athlete/STRENGTH_LOG.md` → Current program (movement selection rules: `coaching/STRENGTH_MOBILITY.md`). **Loads** come from `athlete/STRENGTH_LOG.md`, never estimates.
- Put the current-phase **core finisher** at the bottom, as loaded core work.
- **No mobility content** in strength events; point to the day's Body Care card in one line (if the `body-care` module is active).
- **Set `duration_seconds` explicitly.**
- **Card format: minimal words, maximum clarity.**
  - **Top line:** the session-wide rules only (scope, reps in reserve, what to log).
  - **Numbered sections in execution order, time in the header:** `**1. Superset** (about ten minutes)`.
  - **Arrows for sequence** within a round: `push-ups twelve to twenty → rest → TRX row ten to fifteen → rest`.
  - **`× 3` for sets or rounds**; one `*` line per round pattern; cues as a short `Cue:` line.
  - **A `**Short on time:**` line** saying what to drop first.
  - **No rationale on the card.** The why lives in the files and the chat.

## Body Care cards (`Yoga`) — only if the `body-care` module is active
- **One per day, every day,** rest and travel days included. Write them **through the end of the coming week** at each check-in.
- **Assemble from `workflows/templates/body-care.md`** (rules) and `athlete/BODY_CARE_CARDS.md` (the athlete's blocks). Don't load STRENGTH_MOBILITY or Daily Body Care for this step.
- **No mobility content in ride or strength events.** The card is the one place for it.

## Formatting hazards (intervals.icu parser)
- **Bullets:** use `*` Markdown bullets with a blank line after each header, and `**bold**` for headers.
  - Never `•`: it runs together in view mode.
  - **Never `- `** outside workout steps: it gets parsed as a step and corrupts the duration.
- **Spell durations out in words** in strength and Body Care text ("thirty seconds", "about three seconds down"). Tokens like `3s`, `30s`, `60s`, or `10m` can be parsed as steps even inside `*` bullets.
- **Check `metadata.warnings` on every write response.** The server lints descriptions for these exact hazards. If warnings come back, fix the text and re-send.
- **After every non-cycling write, check the response:** `duration_seconds` should be as set and `workout_doc.steps` should be `[]`. If the duration got clobbered, reword the offending token **and** re-send the duration. Re-sending the duration alone gets re-parsed away.
- **Writes are last-write-wins.** If the athlete wants to check an event in intervals.icu, ask them to *view* it, not edit it, while Claude is writing.
