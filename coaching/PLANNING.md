# Planning Model

*Cycling DigiCoach v1.0.* This file is how seasons, blocks, weeks, and days get planned. The procedures that run this model live in `workflows/`: `weekly-checkin`, `block-plan`, `calendar-push`, and the rest. Every athlete number it refers to (time budget, zones, weekly shape) lives in `athlete/PROFILE.md`.

**Why it's built this way:**
- **Weeks start from real capacity.** A plan built from an aspirational hours template fails when life delivers less. Build from the time the athlete actually has.
- **Plans work backward from what the race tests.** CTL targets are easy to track and poor at predicting results.
- **Terrain and group-ride intensity gets counted.** For many time-crunched athletes most intensity comes from those rides, not from planned sessions.
- **Durability and race systems get a scoreboard.** They are usually the least-trained qualities and the most tested.

---

## 1. The planning stack

| Level | Horizon | Question | Lives in |
|---|---|---|---|
| **Season** | A race → today | What must be true on race day, and by when? | Race-readiness scoreboard (§2), in `athlete/STATE.md` |
| **Block** | 3–20 wk | What is this block for? | Block type (§6) + purpose line in STATE |
| **Week** | 7 days | How much time is there, and what's protected first? | Capacity tier (§3) + the week's priority (§4) |
| **Day** | Today | Go, modify, or skip? | Readiness gates (§8) |

Each level constrains the one below it. **CTL is bookkeeping at every level, never a target** (§7).

## 2. Race-readiness scoreboard (replaces CTL targets)

For each A race (and optionally B races), list the **capabilities that must be demonstrated, each with a by-date**, working backward from race day.
- **Check it at every check-in.**
- **An item behind its date gets an explicit conversation, never a silent slide.**
- **An item counts only when a ride or test demonstrates it,** not when a session is scheduled.

Scale each item type to the race:

| Type | Long / ultra race (6–16 h) example | Short race (~2–4 h) example |
|---|---|---|
| **Duration** | Long-ride ladder, e.g. 4 → 5 → 6 → 7 h; the longest ride by T-5 weeks | ~Race duration at race-ish effort once, by T-3 weeks |
| **Durability** | Fatigue-gated quality: holds target power after a set amount of work (e.g. ~2,000 kJ) | Race-pace blocks late in a ride ~80% of race duration |
| **Intensity specificity** | Race-pattern sessions (MIX-3, terrain) | Race-pace intervals, group-ride racing, openers |
| **Terrain / skills** | Rides on race-like terrain, including late in the day | Course-type terrain at speed |
| **Limiters** | Limiter onset (`athlete/PROFILE.md` → Limiters) later than the last benchmark | Same, scaled |
| **Systems** | Fueling at race rate across long rides, carriage, resupply (see `coaching/modules/ultra.md`) | Fueling rehearsal at race rate (`athlete/FUELING.md`), race kit |
| **Gear** | Confirmed on race terrain **late in a long day** | Confirmed on course-like terrain at race effort |
| **Recon** | Camp or pre-ride, including the worst sections | Course pre-ride if feasible |

**Format in STATE.md:** `item | target | by | status (✓ date / behind / on track)`, about 6–10 items per race.

## 3. Capacity tiers (the week is built from time)

**Budget:** typical / floor / ceiling hours from `athlete/PROFILE.md` → Time budget. **Ride hours count, including commutes; strength and Body Care count separately.**

At each check-in, choose the tier from three inputs:
- the athlete's personal calendar, if a calendar connector is available (scoped: total daily load, Rule #9 inputs, early starts, late nights); otherwise ask;
- how the athlete feels;
- life load.

**Design the floor week first.** Typical and ceiling weeks add to it; they never reshape it.

The compositions below assume a typical budget around 7 h. Scale ride lengths proportionally for a different budget; keep the counts (priority, hard stimuli, strength).

| Tier | Ride hours | In-season composition | Strength-led block composition (§6) |
|---|---|---|---|
| **Floor** | the floor budget | The week's priority · one ride ≥2 h · **1** hard stimulus · strength ×1–2 (short) · commutes as they happen | **Strength ×2** · 1 hard stimulus (an indoor race or group ride) · one ride ≥1.5–2 h |
| **Typical** | the typical budget | Floor + a long ride of 2.5–3.5 h · the group ride · strength ×2 · hard stimuli ×2 | **Strength ×2–3** · hard stimuli ×2 · one ride ≥2 h |
| **Ceiling** | the ceiling budget | Typical + a 4–6 h ride **or** a stacked pair (e.g. Fri PM 2 h + Sat AM 4 h) · extra Z2. Hard stimuli **≤2–3**, only with green readiness. | **Strength ×3** · hard stimuli ×2 · a long ride of 3 h+ |
| **Recovery** | ~60% of recent | No ride over ~2 h · **one** short quality touch at full intensity with reduced sets · strength volume reduced (fewer sets, same load) · group ride at conversational pace | Same, with strength ×1–2 at reduced sets |

*In strength-led blocks, ride hours can sit a tier lower than the week otherwise allows. Strength time comes first.*

**Mid-week collapse:** re-tier down, protect the week's priority, and **never double up** to make up for missed work (Adaptive Rule #2).

**Weekly shape: a default, reshaped at each check-in as the schedule shifts.**
- **Default:** from `athlete/PROFILE.md` → Weekly shape (rest day, group ride day, commute days, the volume slot such as early mornings).
- **The athlete can move any of these week to week.** One guardrail: **Claude never proposes giving up the rest day just to add load.** Only the athlete trades it, eyes open, and the cost gets priced.

## 4. The week's priority (protected first, cut last)

Every week names what it protects first: scheduled first, in the best-rested slot, and cut last. It comes from the block type (§6) and whichever scoreboard item is furthest behind. **It's usually one key session. In strength-led blocks it's a frequency floor instead.**

| Block | The week's priority |
|---|---|
| Off-season strength & race-intensity | **Strength ×2** (the floor), with a 3rd session when the tier allows. No single key session. |
| Build for a long / ultra race | The long ride or a stacked pair |
| Build for a short race | The race-pace session (or the race-simulation group ride) |
| Taper | The openers |

**Adaptive Rule #2 (missed-session priority):**
1. Protect the week's priority.
2. Then protect sessions in the block's order (§6).
3. Then Body Care (if the athlete runs one).

## 5. Intensity budget

Each week gets a **budget of hard stimuli**: floor 1, typical 2, ceiling 2–3. Fill it from what the week actually produces, most race-specific first:

1. **Races**, including indoor races.
2. **Terrain and group rides**, classified after the ride.
3. **Structured sessions**, as the **top-up** when (1) and (2) don't deliver, or when the block needs something terrain can't give.

**A hard stimulus** is judged after the ride using the zone ladder in `library/WORKOUT_REFERENCE.md` §3.1. A day is hard if it hits **any** rung:

| Zone | Minutes |
|---|---|
| Z3+ | ≥30 |
| Z4+ | ≥10 |
| Z5+ | ≥5 |
| Z6+ | ≥2 |
| Z7 | ≥1 |

It's deterministic. `get_load_summary` and `get_long_ride_report` compute it.

**Rules:**
- **Spacing:** ≥48 h between hard stimuli by default. Tighter spacing needs green readiness and a stated cost.
- **Heavy lower-body lifts** go either on the same day as hard cycling (after the ride, ideally 6+ h later) or ≥48 h before the next hard ride or long ride. Never the day before.
- **Over budget** (e.g. a spicy group ride on top of a planned session): the next planned hard stimulus converts to Z2. Don't stack.
- **Under budget by Friday** in a typical or ceiling week: the weekend ride carries a quality block, if readiness is green.
- **VO2-type sessions are full intensity or not done** (communication standards Rule 3). Racing and terrain count toward VO2 maintenance.

**Intensity distribution: pyramidal-with-specificity.**
- Most time is genuinely easy (Z1–2).
- Race-specific tempo is legitimate when it's the point of the session (MIX-3, race-pace blocks, terrain).
- High intensity comes from races, terrain, and intervals.
- **The guardrail that survives from the polarized model:** no unplanned tempo on easy rides. Commutes and Z2 rides stay easy.

## 6. Block types

| Block | Purpose | The week's priority | Then protect | Intensity budget | Long ride | Strength |
|---|---|---|---|---|---|---|
| **Recovery / transition** (1–3 wk) | Absorb and reset | — | Body Care | 0 structured; fun rides only | None required | Body Care, or light |
| **Short-race build** (4–6 wk, for a ~2–4 h race) | Race-pace fitness and systems | Race-pace session | Hard stimulus → long ride → strength → commutes | 2 | ~Race duration once by T-3 | ×1–2, maintain |
| **Off-season strength & race-intensity** (typically ~3–5 months of the off-season) | Build strength (including any PT-directed block); keep specificity and intensity through indoor racing or group rides | **Strength ×2** (3rd when the tier allows) | Indoor race / hard stimulus → ride ≥2 h → commutes | 1–2, from racing | ≥2 h most weeks (indoor is fine) | **×2–3, progressive, logged** |
| **Long / ultra build** (6–10 wk before a 6 h+ race) | Advance the scoreboard | Whichever item is furthest behind (often the long ride) | Long ride → hard stimulus → strength → commutes | 2 (race-pattern) | Ladder per the scoreboard | ×1–2, maintain; no new movements |
| **Peak / taper** (1–3 wk) | Freshness plus systems checks | Openers (MIX-2) | Short Z2 → strength | 1 (openers) | Shortening | ×1 → 0, frozen loads |
| **Race week** | Execute | The race | — | — | — | None |

**The off-season block is one continuous block.** Its emphasis shifts inside it (strength-heavier early, racing-heavier late), decided at block check-ins. **Its end date is set by the first target race of the next season:** a short-race build starts ~4–6 weeks before it.

**Session menu by block** (template IDs in `library/WORKOUT_REFERENCE.md`; targets come from zones in `athlete/PROFILE.md`; **WU-GR-FULL** is the warmup before any Z4+ work):

| Block | Menu |
|---|---|
| Recovery | AE-1, AE-4, fun rides |
| Short-race build | TH-1 (3×12 → 2×20), TH-2 (Seiler 4×8), SS-3 (over-unders), a race-start sim (a hard 3–5 min start, then Z4 blocks with surges), MIX-1, VO2-1 or VO2-2 at most 1×/wk for top end, group-ride racing |
| Off-season strength & race-intensity | Indoor races first. When there's no race: VO2-2/VO2-5 or VO2-1 as maintenance. AE-2/AE-3 for indoor or outdoor long rides. |
| Long / ultra build | MIX-3 (Sweet Spot base with 30 s Z5 surges; 4×15 → 3×20), AE-6/AE-7 long-ride finishes, a fatigued MIX-3 block late in long rides. Ultra-specific templates: `coaching/modules/ultra.md`. |
| Peak / taper | MIX-2 openers; deload changes per library §4.2 |

**Recovery weeks float.**
- Count loading weeks (typical or ceiling tier). After **3**, or after **2** when life load is high, the next week is a recovery week.
- **A life-forced floor week counts as the recovery week** if it lands at recovery load (≤~60% of the recent average). That resets the count.
- Readiness triggers (§8) can also force one.

## 7. Load accounting (bookkeeping, not targets)

- **CTL, ATL, and TSB are recorded but never targeted.** They're guardrails:
  - flag a CTL ramp above 8/week sustained for 2+ weeks (Adaptive Rule #7);
  - ACWR >1.3 means modify, and >1.5 means skip hard sessions;
  - when the athlete proposes extra load, project ACWR and TSB forward to **price** it.
- **Planned TSS** exists only for those projections and for calendar events.
  - Structured workouts auto-compute from their steps.
  - Everything else uses `TSS = minutes × IF² / 0.6` with the IF defaults below.
  - Generic IF tables tend to run high, which inflates planned load. Calibrate.

**IF defaults.** The athlete's calibrated table lives in `athlete/PROFILE.md` → Ride-type IF and wins over this one. Use these starting defaults until there are ~8 weeks of data, then run `get_ride_type_calibration` (365 days once available) and write the results to PROFILE. Re-check each quarter.

| Ride type | Starting IF |
|---|---|
| Commute (any length) | 0.50 |
| Z2 road or gravel long ride | 0.56 |
| MTB, easy or flow intent | 0.60 |
| MTB, technical or hard | 0.67 |
| Group or social ride | 0.75 |
| Spicy group ride | 0.90 |
| Long race (~8 h) | 0.67 |
| Ultra race (~16 h) | 0.52 |
| Short race (~2–4 h) | 0.80–0.88 |
| Unfamiliar ride | Ask: conversational 0.55 / moderate 0.65 / hard 0.80 / all-out 0.92 |

*Singlespeed rows: `coaching/modules/singlespeed.md`.*

## 8. Readiness gates (daily)

Full definitions are in `library/PROTOCOL.md`. **`get_readiness_snapshot` computes the ladder below.**
- **Hard stops (not negotiable):**
  - P0: RI <0.6, illness, or an alarm.
  - P1: ACWR >1.5, or TSB <−30 with HRV down >10%.
  - Adaptive Rule #5 (illness).
- **Modify** when the count of amber-or-worse signals reaches the **phase threshold** in the table below.
  - The signals are HRV down ≥10% vs baseline, RHR up ≥3, and sleep <7 h, plus TSB, ACWR, and RI per `library/PROTOCOL.md`.
  - Also modify on the athlete's reported feel, CNS-fatigue signs (Adaptive Rule #4), or heavy non-tracked load (Rule #9), whatever the count.

| Block (§6) | Pass `phase=` | Modify at | Notes |
|---|---|---|---|
| Recovery / transition | `recovery` | 2 amber/red | |
| Short-race build, long / ultra build | `build` | **3** amber/red | Fatigue accumulation is the point. TSB counts as amber only below −20. |
| Off-season strength & race-intensity | `default` | 2 amber/red | |
| Peak / taper | `taper` | 1 amber/red; a single red also modifies | Protect freshness |
| Race week | `race_week` | 1 amber/red; a single red also modifies | |

*Two red signals always mean skip, in every phase.*
- **Separate a time-and-life decision from a fatigue decision.** If the signals are green and the week still has to shrink, cut for the calendar and protect the week's priority.
- **Price, don't veto.** Short of a hard stop, state the quantified downside and the tripwires, then the athlete decides.
- **No wellness data?** If the athlete doesn't sync HRV/RHR/sleep, readiness runs on TSB, ACWR, and feel only. Say so (confidence Medium or Low, `library/PROTOCOL.md`), and lean on Adaptive Rule #4.
- **Strength interference check:** strength session load is hrTSS, which understates it, so treat it as a floor. Flag possible strength-to-cycling interference if either happens:
  - interval sessions miss prescribed power by >5 W repeatedly;
  - Z2 ride power sits >5% under target for two weeks.

  The fix is fewer strength **sets**, not fewer sessions.

## 9. Evidence loop

- **Test battery every ~6–8 weeks**, outside race and taper blocks. It serves the scoreboard, not FTP for its own sake:
  - FTP (the protocol named in `athlete/PROFILE.md` → FTP usage rules; one protocol, kept consistent);
  - a durability test (best 20 min after a fixed amount of work, e.g. ~2,000 kJ, compared with fresh);
  - a 1-min / 5-min check;
  - a limiter-onset check, if the athlete has a time-based limiter (e.g. back pain onset).
- **Key-session log:** `athlete/SESSION_LOG.md`. Claude records each key session at the check-in (template ID, target, actual, HR response, RPE). Progression decisions come from the log.
- **Strength log:** `athlete/STRENGTH_LOG.md`, every lift. The check-in asks for it.

## 10. The weekly check-in, in brief

The full procedure is in `workflows/weekly-checkin.md` (the `weekly-checkin` skill).
1. Read `athlete/STATE.md` (block, scoreboard, open items), last week's actuals, and a readiness snapshot.
2. Read the personal calendar if connected (scoped).
3. Ask all at once:
   - feel and life;
   - any changes to this week's shape (rest day, group ride, commutes);
   - the weekend window and weather.
4. Pick the tier and name the week's priority.
5. Fill in from the tier and block, then check the intensity budget and spacing.
6. Confirm a one-table summary with the athlete.
7. Push to the calendar.
8. Overwrite STATE, add a LOG entry (with scoreboard status), and append to SESSION_LOG / STRENGTH_LOG.
