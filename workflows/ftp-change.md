# Workflow — FTP / LTHR / Max HR change

**Run this when FTP, LTHR, or Max HR changes in intervals.icu** (typically 2–4×/year, after a test or a phase transition).

---

Engine files (`coaching/`, `library/`, `workflows/`) use zone names and %FTP, never watts, so they need no edits. **The athlete's watts live in `athlete/PROFILE.md` only.** The Power Profile (12-Month Bests) is historical and does NOT change with FTP. `athlete/RACE_HISTORY.md` metrics (NP/IF and zone figures) are likewise frozen historical snapshots and are NOT recomputed.

**1. `athlete/PROFILE.md` (the source of truth):**
- The Physiology table: FTP value(s), LTHR, Max HR, and the "Last FTP test" row with its date and protocol.
- The power-zones heading (the parenthetical FTP) and all zone bounds, using the standard percentages: Z1 <55%, Z2 56–75%, Z3 76–90%, Sweet Spot 84–97%, Z4 91–105%, Z5 106–120%, Z6 121–150%, Z7 >150%.
- The HR-zones table if LTHR or Max HR changed.
- Any athlete-specific watt figures elsewhere in PROFILE (e.g. warmup overrides).

**2. Check intervals.icu sport settings match.** `get_sport_settings`: FTP, LTHR, Max HR, and zone bounds should match PROFILE. If they don't, ask the athlete which is right before writing either.

**3. Future calendar events.** `get_calendar_events(days_ahead=14, include_descriptions=false)`, then list planned ride sessions with watt targets written into them. Offer to re-push them with new watts (via `workflows/calendar-push.md`). Structured `workout_doc` steps don't rescale on their own.

**4. Other athlete files.** Grep `athlete/STATE.md` and `races/` for watt values tied to current zones (e.g. a race plan in progress). Race recaps are frozen; don't touch them.

**5. Verification:**
- Spot-check three zone bounds against the new FTP.
- Add a dated entry at the top of `athlete/LOG.md` and note the change at the next weekly check-in.

**Frequency:** typically 2–4 times per year. The manual step is intentional — the athlete confirms the new zones feel right in practice before training to them.
