# Strength, Core & Mobility

*Cycling DigiCoach v1.0.*

**Module file.** Loaded when discussing strength training, core work, mobility routines, dead hangs, or physical maintenance. Athlete profile and zones: `athlete/PROFILE.md`. Rules and communication standards: `coaching/PRINCIPLES.md`. Block-level strength dosing and lift placement: `coaching/PLANNING.md` §5–6.

**Where the athlete's numbers live (never in this file):**
- **Loads in lbs always come from `athlete/STRENGTH_LOG.md`.** Never estimate a load that isn't in the log; ask for one.
- **The athlete's current program** (the sessions actually being run, with their substitutions) lives in `athlete/STRENGTH_LOG.md` → Current program. It overrides the default structures below.
- **Equipment and space limits** come from `athlete/PROFILE.md` → Equipment. Respect them; use the substitution logic under *Equipment* below.
- **If the athlete has a PT or physio program, its prescriptions live in `athlete/` (`athlete/Daily Body Care.md`, with the mechanism notes in `athlete/PROFILE.md` → Limiters) and override generic guidance here.**

---

## Strength Training for Durability

**Strength by phase (the emphasis moves through the year):**

| Phase / block (`coaching/PLANNING.md` §6) | Emphasis | Dose |
|---|---|---|
| **Off-season** (strength-led block) | **Build general max strength.** Compound lifts — squat, deadlift, bench, overhead press, row — on a 5×5-style linear-progression program. This is where max strength is built, off the aerobic-ramp clock. | ×2–3/week, progressive, logged |
| **Early base / short-race build** | Same lifts, half the volume (2×5 "lite"), same progression logic. Plateaued lifts (often the overhead press) progress by microloading with fractional plates. Core finisher expands (below). | ×1–2/week |
| **Build for the A race** (biggest aerobic ramp) | **Maintenance, biased to the limiters.** Positional and muscular-endurance work (see *Build-Phase Redesign*), with an optional cut-first compound anchor. No new movement learning mid-ramp. | ×1–2/week, maintain |
| **Peak / taper** | **Frozen.** Hold current loads and reps even when sets finish with 3+ in reserve; sessions should not feel challenging. Volume tapers ×1 → 0. | ×1 → 0 |
| **Race week** | None. | — |

If the lite volume feels undertrained mid-phase, going back up to full volume is trivial. Going the other direction (overreaching into a recovery hole) is harder to reverse.

- **Core integration (from the early build on):** renegade rows (anti-rotation under load), single-leg Romanian deadlifts (glute/hamstring + balance), Pallof press (anti-rotation), dead bugs (deep core activation). Extended plank holds build from 2×60s → 3×90s.
- **Key insight — engagement, not just strength:** back discomfort on long rides is often a hip/glute engagement issue, not just core weakness. Under-engaged glutes transfer stress to the quads and lower back. Single-leg glute work and hip mobility are essential.
- **Key insight — read the failure mode:** note whether discomfort tracks **load** (high-torque, low-cadence or standing climbs) or **duration**. Load-correlated discomfort points as much at mobility and tension balance as at strength, which is why a daily mobility/activation layer sits *underneath* the strength work, not beside it. Gearing and cadence are complementary, non-strength levers on the same load (singlespeed gearing: `coaching/modules/singlespeed.md`). Mechanism calls belong to the athlete's PT, if they have one (`athlete/`).
- **Event-day resets:** on long rides and events, off-bike resets (the moves come from the athlete's own mobility or PT file) go **on a clock at every stop, not on symptoms**. Frequent resets are what keep a limiter dormant; letting them lapse is when it surfaces. Long-event protocol: `coaching/modules/ultra.md`.

---

## Build-Phase Redesign: Postural & Position-Specific Durability

**When to use it:** the limiters that surface in-season (on long rides, recon, camps) are usually endurance/positional, not max-strength. When they are, bias the A-race build toward muscular endurance and position-specific durability and away from heavy force production. General max strength is the off-season's job. Treat the specifics as a working plan, adjusted by what actually responds.

**Typical limiter shapes:**
1. **Back under sustained load** — tracks climbing torque or hours in one position; often a hip-flexor-tension / glute-balance contribution.
2. **Upper body in the riding position** — triceps, shoulders, neck, and grip fatigue from holding the position for hours. This is positional/isometric endurance, a demand 5×5 does not train directly.
   - **MTB emphasis:** the ready (attack) position on technical terrain — "arms as suspension" — is the extreme case.

**Dropping heavy 5×5 for the build — price it, the athlete decides.** Rationale for dropping: the limiters are endurance/positional; the build is the season's biggest aerobic ramp, where heavy compound work competes hardest for recovery capacity. The cost: some max-strength detraining, acceptable because 5×5 resumes in the off-season. State that trade; don't default it.

**Maintenance anchor (optional, cut-first):** one lower-body compound to hold a strength floor and ease the off-season ramp-back — **front squat off the rack, ~2 working sets, ~1×/week, not pushed toward a PR or failure.** Front squat (vs. heavy back squat or conventional deadlift) for lower spinal load and a shorter warmup. **This is the first thing to cut** if it steals from the limiter work or from recovery during the ramp. Maintaining strength needs far less volume than building it.

**Three working buckets:**

1. **Lower body — hip/glute positional endurance (the back lever).** Single-leg emphasis: Bulgarian split squats, reverse lunges, single-leg RDLs (DB- or TRX-supported), step-ups where ceiling height allows. Goal: glutes stay engaged under sustained load so force doesn't dump into the low back. Moderate load, ~8–12 reps, endurance bias.
   - **No room for a box?** Reverse lunges are the standing substitute for step-ups: same glute-dominant single-leg drive, plus an eccentric component and a trailing-leg hip-flexor stretch. The step-up's one edge (drive out of a deeply flexed hip) is small at endurance rep ranges, and real climbs train it under actual load.
2. **Upper body — position endurance.** Tempo/endurance pressing biased to triceps and anterior shoulder (DB floor/bench press, TRX or floor push-ups at adjustable difficulty, dips if shoulder-comfortable); **pulling** (TRX row, inverted row, chin-up/pull-up, assisted as needed) for an open, upright posture; loaded carries (which double as anti-extension core for the back); and dead hangs (grip/shoulder endurance, below). Cheap cardiovascularly, so it adds little to the ramp.
   - **Prefer spine-unloaded pulls** (TRX, inverted, chin-up) over the bent-over barbell row when the low back is a limiter or the session sits the day before intensity: same mid-back exposure, no isometric low-back load.
   - **Pull-to-press balance:** if the athlete's PT or physio prescribes a ratio, it lives in `athlete/` and governs set counts. Cutting press sets is cheaper than multiplying pull sets inside a time-capped session.
   - **Honest limit:** the gym builds the *supporting* capacity but can't replicate the reactive, eccentric demand of the real position under terrain and fatigue. That part only comes from riding (see *Terrain note*).
3. **Daily mobility/activation layer (permanent foundation, underneath both).** Dosed like mobility, run daily, permanent rather than a temporary rehab block. Generic structure under *Mobility Structure*; the athlete's own prescriptions under the Body Care module (`coaching/modules/body-care.md`).

**Current A/B sessions — default mixed-day structure.** The athlete's live sessions are in `athlete/STRENGTH_LOG.md` → Current program; this is the default to build them from.

Use two **mixed** sessions rather than a lower/upper split:
- **Robustness:** with mixed days, a missed session costs half of every quality instead of all of one. Missed sessions are not rescheduled (Adaptive Rule #8, missed anchor), so a split can leave one bucket untouched for weeks.
- **Frequency:** at endurance volumes (3–4 movements, 8–20 reps, 2–3 RIR), two weekly touches per pattern beat one dense day. Body-part splits only earn their keep at much higher per-session volumes.
- **Interference:** spreading the single-leg work across both sessions cuts the leg volume of either one ahead of an intensity day (the strength interference check, `coaching/PLANNING.md` §8).
- Superset press and pull (alternate sets) to keep sessions inside ~40 min.

| | Session A | Session B |
|---|---|---|
| Anchor | Front squat 2×5 (cut-first, Session A only) | — |
| Single-leg | Bulgarian split squat 3×8–10/side | Reverse lunge (or step-up) 3×8–10/side + single-leg RDL 3×8–10/side |
| Press (superset w/ pull 1) | DB or barbell bench press, ~3s eccentric, 2–3×10–12 | Push-ups (TRX/floor, adjustable difficulty) 2–3×12–20 |
| Pull 1 (superset w/ press) | TRX row 3×10–12 | TRX row 3×10–15 |
| Pull 2 (pairs w/ carry) | Chin-up/pull-up 3× to 2 RIR (TRX- or band-assisted as needed) | Inverted/TRX row, feet forward, 3×10–15 |
| Carry | Loaded carry (farmer/suitcase) 3×~40 m | Loaded carry (farmer/suitcase) 3×~40 m |
| Finisher | Core finisher (current phase) | Core finisher (current phase) |

**TRX row cues:** rigid plank body; set the shoulder blades down-and-back before pulling; ~2s pull + controlled lower; walk the feet to adjust difficulty. Fallback without a TRX: single-arm DB row 3×10–12/side.

**Placement:** the lift-placement rules are in `coaching/PLANNING.md` §5 (heavy lower-body lifts on the same day as hard cycling, ideally 6+ h after the ride, or ≥48 h before the next hard or long ride; never the day before). Within that:
- The most DOMS-prone movement (Bulgarian split squats) goes in the session furthest from the week's priority.
- Low-soreness posterior-chain work (single-leg RDL) is fine ~48 h before a key ride.
- Dead hangs go in the setup.

**Load rule:** 2–3 reps in reserve; the last rep of the last set is the first genuinely hard one.

**Progression rule (reps before weight):** top of the rep range on all sets with 2+ reps in reserve → add ~5 lb (upper) or ~10 lb (lower). Apply any **block hold** in `athlete/STATE.md`, and the taper freeze above. If a session is missed, don't reshuffle the other: under the mixed structure every quality still got one touch that week.

**Log technique changes** in `athlete/STRENGTH_LOG.md` (a new tempo, a new cue, a harder variant). Loads and reps can drop sharply when technique changes; the note keeps the drop from being read as detraining.

**Phasing:**
- **Recovery / transition block:** introduce and *groove* new patterns at low load. There's spare capacity to learn movement without competing with a ramp.
- **Build block:** progress volume on the grooved patterns. **No new movement learning mid-ramp.**

**Equipment:** limits come from `athlete/PROFILE.md` → Equipment. A barbell/rack (front-squat anchor) plus a suspension trainer (TRX) covers the single-leg, anti-rotation/anti-extension (fallouts), row, and adjustable-difficulty press work. **When the equipment caps load** (e.g. the heaviest dumbbells push single-leg or carry work into 20+ rep territory, off the endurance-strength intent):
- **Use the bar.** Single-leg work moves to a **front-rack barbell** position (front-rack reverse lunge, front-rack Bulgarian split squat) or goblet-style with a plate at the chest. Front rack keeps spinal load low, consistent with the front-squat choice. Carries run as **pinch-grip plate carries** (which also load grip endurance) or a weighted backpack plus one plate.
- **Cheapest purchase:** loadable dumbbell handles, if there's already a bar and plates. Adjustable dumbbells buy convenience over collar-fiddling. Kettlebells are unnecessary here.
- **No box or low ceiling:** reverse lunges instead of step-ups; no box jumps or step-downs.

**Substitutions when the default kit isn't there** (pick the first that fits the athlete's equipment):

| Default | No barbell/rack | No suspension trainer (TRX) | No bands |
|---|---|---|---|
| Front squat / back squat | Goblet squat (DB or KB); heavy DB front-rack squat | — | — |
| Deadlift | DB Romanian deadlift; single-leg RDL | — | — |
| Bench press | DB bench or floor press | — | — |
| Overhead press | DB seated or half-kneeling press | — | — |
| Barbell row | Single-arm DB row (bench-supported) | — | — |
| TRX row / inverted row | — | Single-arm DB row; inverted row under a sturdy table or a bar in a rack | — |
| Assisted chin-up | — | — | Eccentric-only chin-ups (jump up, ~3–5 s down); feet-assisted chin-up from a chair |
| Pallof press | — | Half-kneeling DB or cable-free anti-rotation hold (suitcase hold, single-arm farmer carry) | Same as left |
| TRX fallout | Ab wheel or stability-ball rollout; long-lever plank | Same as left | — |

**Off-season with dumbbells only:** run the off-season compounds as their DB versions above in a 3×5–8 range (5×5 needs more load than most dumbbell sets go to). When the heaviest dumbbell no longer gets the athlete to the rep target, slow the eccentric, pause at the bottom, or move to the single-leg version before adding reps.

**Off-season:** full 5×5 resumes and general max strength is built. If the athlete's PT has an off-season strengthening block (e.g. posterior/mid-back), it lives in `athlete/` and slots into the strength-led block as a priority.

**Terrain note (position specificity):** the positional adaptation is built primarily by time in the riding position under real conditions; the gym only supports it.
- **MTB emphasis:** ready-position and technical durability come from time in the attack position on rooty, rocky, off-camber singletrack. Make technical trail a regular build-phase ride, not just a gym proxy. Check local trail seasonal closures (`athlete/PROFILE.md` → location); if technical options thin out late in the build, the gym proxy work and a course-area pre-ride gain value.
- **Road/gravel:** long blocks in the race position (hoods, drops, or aero) on rides of race-like duration.

---

## Core Finisher (~10 min, after every strength session)

Added to every strength session as a finisher. Covers the usual gaps in a compound-lift program: no anti-rotation work, no core endurance, no unilateral stability. It's loaded core work, so it stays inside the strength session (not the Body Care card).

| Exercise | Sets × Reps | Tempo/Hold | Notes |
|----------|-------------|------------|-------|
| Dead bugs | 2×8/side | 3s lower, 1s hold at bottom | Deep core activation, anti-extension |
| Pallof press | 2×10/side | 2s press, 2s hold at extension | Anti-rotation under load |
| Side planks | 2×25s/side | Building to 40s over the phase | Lateral core endurance |

**Progression into the next phase:** the finisher expands to heavier accessory work — renegade rows (anti-rotation under load), single-leg RDLs (glute/hamstring + balance), and extended plank holds (building toward 3×90s). Pallof press and dead bugs stay in the rotation.

---

## Mobility Structure

Two routines targeting the common riding limiters: hip flexor tightness, thoracic mobility, and posterior chain flexibility. **Post-ride is the non-negotiable piece.**

| When | What | Time | Trigger |
|------|------|------|---------|
| After any ride | Couch stretch (60s/side), 90/90 hip switches (8–10/side), open book rotations (60s/side) | 5–8 min | Before you shower — you're warm, you're in kit |
| Non-ride days (mornings or evenings) | Cat-cow (10 reps), world's greatest stretch (5/side), pigeon (60s/side), prone press-ups (10 reps) | 10 min | Same time every day — floor in front of TV works fine |

### PT Activation & Tension-Balancing

**Athlete-specific.** If the athlete has a PT or physio program, its prescriptions live in `athlete/Daily Body Care.md` and override generic guidance here. Generic principle: activation and tension-balancing work is dosed like mobility (light, frequent, low fatigue), not like strength, and runs *underneath* the strength work as a permanent foundation.

### Posture & Upper-Back Daily Layer

**Athlete-specific.** Lives in `athlete/Daily Body Care.md` if the athlete has one. Generic principle: for desk-bound athletes, *the best posture is the one you just moved from* — frequent resets beat a held "correct" position.

### Daily Body Care Card — Calendar Composition

Moved to `coaching/modules/body-care.md` (optional module).

---

## Dead Hangs

Accumulate 60 seconds per day from a bar or rings with **active tone in the shoulders** (not passive hanging — light lat/scapular engagement). Targets spinal decompression, shoulder health, and grip endurance. If the athlete's PT sets conditions or a stop-rule, they live in `athlete/` and govern.

**Daily touchpoints:**
- **Before strength sessions:** 2–3 hangs as part of setup — decompresses the spine before loading it.
- **Post-ride:** one hang before starting the mobility routine.
- **Opportunistically at home:** throughout the day to accumulate total time.

The 60s/day target is cumulative, not a single hang. Sets of 15–20s are fine.

**Position relevance:** the grip and shoulder endurance dead hangs build directly supports holding the riding position for hours, which makes the habit *more* valuable heading into a build — keep it, don't replace it.
- **MTB emphasis:** this is the "arms as suspension" demand of the ready position on technical terrain.
