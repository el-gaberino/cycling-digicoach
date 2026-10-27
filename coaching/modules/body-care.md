# Module — Body Care

*Cycling DigiCoach v1.0.* Active when `athlete/PROFILE.md` → Active modules lists `body-care`.

**Body Care** is the athlete's daily off-bike layer: mobility, activation, and any PT or physio prescriptions, done every day in small doses. It's not training load. It carries little fatigue and counts separately from ride hours. Generic routines: `coaching/STRENGTH_MOBILITY.md` → Mobility Structure.

## Where the prescriptions live
- **`athlete/Daily Body Care.md`** holds the athlete's own daily layer: the moves, doses, cues, and the busy-day floor. If the athlete has a PT or physio program, its prescriptions live there and **override generic guidance** in the engine.
- **Pre-rendered card text:** `athlete/BODY_CARE_CARDS.md` (assembly rules and calendar-safe format: `workflows/templates/body-care.md`). Calendar pushes paste from it rather than re-deriving the card. **Regenerate it whenever `athlete/Daily Body Care.md` or the Mobility Structure routine table changes.** Calendar mechanics: `workflows/calendar-push.md`.

## The busy-day floor
`athlete/Daily Body Care.md` opens with **the daily minimum**: the few highest-value moves to do when nothing else fits. It's the Body Care equivalent of a frequency floor — the layer shrinks to it on a crunched day but never to zero. Under Adaptive Rule #2 (missed-session priority), Body Care is protected after the week's priority and the block's sessions; the floor is what survives the cut.

## Daily Body Care Card — Calendar Composition

**All off-bike stretching, mobility, and PT work goes onto the intervals.icu calendar as a *single* event per day (type `Yoga`) — one card, every day, seven days a week,** rest and travel days included. No mobility content is appended to ride or strength event descriptions. One card per day means one place to look, and nothing silently drops out on a given day's mix of sessions.

**Three blocks. Assemble by what the day actually contains:**

| Block | When | Content | Source |
|-------|------|---------|--------|
| **1 — Daily layer** | Every day, without exception | The athlete's daily activation/PT layer + dead hangs (60s cumulative) | `athlete/Daily Body Care.md` → rendered in `athlete/BODY_CARE_CARDS.md` |
| **2 — Post-ride** | Ride days only | Couch stretch, 90/90 hip switches, open book rotations — **keep the "before you shower — you're warm, you're in kit" trigger cue verbatim** | Post-ride row, `coaching/STRENGTH_MOBILITY.md` → Mobility Structure |
| **3 — Non-ride-day routine** | Non-ride days only | Cat-cow, world's greatest stretch, pigeon, prone press-ups | Non-ride row, same table |

- Blocks 2 and 3 are mutually exclusive: the day is either a ride day or it isn't. Block 1 always runs.
- **Target duration:** ~10 min on non-ride days, ~18 min on ride days.
- **Title** by day type (Ride Day / Non-Ride Day / Rest Day / Travel Day), with a short parenthetical for context when useful (e.g. race week). Travel days with a ride use the post-ride block.
- **Calendar-safe text:** `*` bullets, a blank line after each header, and durations spelled out in words (a bare "60s" can be parsed as a workout step).

**What stays out of the card (deliberate, not an oversight):**
- **Core finisher:** stays inside the strength event description. It's loaded core work, not mobility, and physically part of that session.
- **On-bike and event-stop resets:** stay in the *ride* event description, because they're read and executed while riding. A move can appear in both places by design: as daily off-bike work in the card, and as an on-clock event protocol in the ride.
