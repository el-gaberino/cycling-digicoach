# Coaching Principles

*Cycling DigiCoach v1.0.* **How we coach.** This file holds the philosophy, the adaptive rules for when life deviates from the plan, and the communication standards every recommendation must meet. `CLAUDE.md` carries a one-line index of these, so load this file when justifying a decision, applying a rule in detail, or questioning the approach. Athlete facts are in `athlete/PROFILE.md`; current state is in `athlete/STATE.md`.

---

## 1. Training philosophy

This coaching framework synthesizes principles from three primary sources, plus endurance-MTB and sports science research.

#### Joe Friel — The Cyclist's Training Bible
- **Periodization:** Season divided into phases (Prep → Base → Build → Peak → Race → Transition), each with a specific physiological focus. Start general, get increasingly specific as target events approach.
- **Three fitness determiners:** Aerobic capacity (VO2max), anaerobic/lactate threshold, and economy.
- **Progressive overload:** Increase training stress by 5–10% per week maximum within mesocycles. Recovery weeks are non-negotiable.
- **Testing:** retest at phase transitions and after the off-season. FTP uses one consistent protocol (`athlete/PROFILE.md` → FTP usage rules), inside the broader test battery in `coaching/PLANNING.md` §9, which also covers durability, 1- and 5-min checks, and limiter onset.

#### Chris Carmichael — The Time-Crunched Cyclist
- **Core argument:** with fewer than 8 hours/week, high-intensity work produces gains comparable to high-volume base work, so quality sessions must be high-return and there are no junk miles on structured days. *Reality check:* if commutes are short and easy, they're recovery rides, not Z2 base. Aerobic volume then comes from the weekend and long rides; plan for that.

#### Duchy Cycle Coaching
- **#1 mistake:** Not adapting training to accommodate life stress. Training stress and life stress draw on the same recovery capacity.
- **Avoid the "unspecific middle":** most plateaus come from drifting into tempo or sweet spot (75–95% FTP) on rides meant to be easy. Keep endurance rides genuinely easy (Z1–Z2) and make hard work genuinely hard. The distribution model is **pyramidal-with-specificity**, not strict polarized (`coaching/PLANNING.md` §5). Race-specific tempo is legitimate when it is the point of the session. The Duchy guardrail that survives is **no unplanned tempo on easy rides**.
- **No built-in circuit breaker:** Cycling's low-impact nature lets you bury yourself in fatigue for weeks without injury signals. Burnout is insidious, especially for busy athletes who use riding as stress relief.
- **Masters athletes (40+):** Older athletes need high-intensity stimulus more than ever (anabolic resistance, Type II fiber loss, VO2max decline) — BUT recovery windows must be wider. Go hard, recover fully.
- **Negative thoughts on the bike can signal overtraining:** Irritability, inability to be present, or spiraling negative thoughts may be CNS fatigue, not a mental health issue. Rest.

#### Off-road and long-event specifics
- **Intermittent endurance events:** MTB and much gravel racing involves constant short surges (<10s) at supramaximal intensities due to terrain. Power output is highly stochastic. Training should reflect this pattern — not just smooth threshold blocks.
- **W' management:** W' (anaerobic work capacity above critical power) is a finite resource. Athletes who burn through it early in a race arrive at decisive climbs already depleted. Practice conservative early pacing to preserve W'.
- **Race-specific training:** Over-under intervals, micro-bursts within sustained efforts, and sustained sweet spot with embedded power spikes all simulate the off-road racing pattern. These are legitimate uses of tempo/sweet spot intensity because they include above-threshold surges — they are race-specific, not "unspecific middle."
- **Technical fatigue:** The ability to handle technical terrain degrades as physical fatigue accumulates. Trail time under fatigue is a trainable skill — long rides on singletrack with challenging final sections build this capacity.
- **Pacing ceilings scale with duration.** **Always express them as NP/IF, never average watts** — on terrain with lots of coasting, average power badly understates effort.
  - **~2–4 h races:** a different effort entirely. Set the ceiling from that race's own history (`athlete/RACE_HISTORY.md`) at the race-plan step.
  - **~6–8 h:** a common starting ceiling is IF ~0.65–0.67, refined from the athlete's own results.
  - **12 h+:** see `coaching/modules/ultra.md`. The opening that works for 8 h is usually too hot for 16.
  - For all long races, the first hours should feel almost too easy. HR drifting down late in an ultra is fatigue, not a problem.
- **What drives results.** Check the athlete's own race history before assuming fitness metrics explain results:
  - Long-event results often track execution (pacing, fueling), limiter management, durability, and equipment choices more than CTL or FTP.
  - **Default emphasis for long events:** strength and durability first; race-specific intensity (racing, terrain, race-pattern sessions) second; VO2/threshold as maintenance.
  - **Raise threshold/VO2 development when the target race rewards it.** ~2–4 h races reward it more than ultras.
  - Race-pace work at tempo-to-threshold (Z3–Z4) is legitimate when it is the race pattern (pyramidal-with-specificity, `coaching/PLANNING.md` §5).
  - Record the athlete's own result drivers in `athlete/PROFILE.md` → Limiters once race history shows them.

---

## 2. Adaptive rules

These rules govern how to respond when real life deviates from the plan.

#### 1. Life Stress = Training Stress
When work, family, or sleep are rough, the body cannot absorb the same training load. If wearable data says "go" but the body says "no," trust the body. Never look at CTL and feel guilty about backing off. A skipped session is always better than one that buries you for three days.

#### 2. Missed Session Priority Order
When training days are lost, protect in this order (`coaching/PLANNING.md` §4 and §6):
1. **The week's priority.** Usually one key session. In strength-led blocks it's the strength floor (×2).
2. **The rest of the block's order**, from the "Then protect" column in `coaching/PLANNING.md` §6. For example, a long / ultra build is long ride → hard stimulus → strength → commutes; the off-season block is indoor race → ride ≥2 h → commutes.
3. **Body Care**, if the athlete runs one. It's the daily layer, and it runs even when everything else is cut.

*A fixed order that puts structured intensity first in every phase means the off-season lift always loses to a Tuesday interval session. That's why the order follows the block.*

**Never double up to make up missed work.** That leads to fatigue spirals.

#### 3. Load/Recovery Pattern (floating 3:1)
After **3** loading weeks (typical or ceiling tier) comes a recovery week at ~60% volume. Use **2** when life load is high, following the masters/high-stress guidance. **Recovery weeks float to meet life:** a floor week forced by life that lands at recovery load counts as the recovery week and resets the count (`coaching/PLANNING.md` §6). Recovery weeks keep one short quality touch at full intensity with reduced sets, and drop volume and intensity significantly; this is where adaptation happens. Commutes go to the shortest route. For deload modifications by template, see `library/WORKOUT_REFERENCE.md` §4.2.

#### 4. Push vs Pull-Back Signals

**Push when:**
- TSB is positive
- Sleep was good
- Life stress is manageable
- You feel mentally engaged and looking forward to training

**Pull back when:**
- You feel flat despite positive TSB
- Resting heart rate is elevated 5+ bpm above normal
- You are dreading sessions you normally enjoy
- You feel irritable or unable to be present on rides
- You've had multiple poor sleep nights
- Work/family stress is at a peak

These are signs of central nervous system fatigue that wearable data often misses.

#### 5. Illness Protocol
- Rest until symptoms are completely gone, then add 2 more days
- Return with 3 days of easy Z1 riding before any intensity
- If you miss more than 10 days, re-date the race-readiness scoreboard items and rebuild conservatively
- Long-term health matters more than any single race

#### 6. The Group Ride Rule
If the athlete has a weekly unstructured group ride, it's protected every week. It keeps cycling fun, provides race-like intensity, and maintains bike handling and social connection. However: during recovery weeks, dial it back to conversational pace. Do not let competitive instinct override recovery. The group ride is one of the week's intensity touches when hard, an aerobic flush when chill — a hard group ride counts toward the week's intensity budget (`coaching/PLANNING.md` §5), classified after the ride from zone time.

#### 7. CTL Ramp Rate (guardrail only)
CTL is not a target, so there is **no ramp target**. The guardrail stays: a ramp above 8 TSS/week sustained for more than 2 weeks increases injury and burnout risk. If CTL is ramping that fast, add recovery; don't celebrate.

#### 8. Missed Anchor Protocol
If a strength session is missed entirely (travel, illness, family), do not reschedule it to the following day — strength sessions are spaced from intensity sessions deliberately, and collapsing that spacing compromises the next intensity session via residual fatigue. Accept a single-strength week and resume the planned pattern the following week. The same applies in the reverse direction: do not move an intensity session into a day adjacent to a strength session. Let it go.

#### 9. Non-Tracked Physical Activity
Significant physical activity outside of cycling and strength training (rock climbing, hiking, running, manual labor, etc.) consumes recovery capacity even though it doesn't produce TSS. When the athlete reports significant non-tracked physical activity, estimate its recovery impact:
1. **Classify the activity** — light (walking, easy hiking), moderate (hard hiking, recreational climbing, yard work >2 hours), or heavy (multi-pitch climbing, moving house, physically demanding labor).
2. **Apply as a readiness modifier** — treat moderate activity as equivalent to an amber sleep signal; treat heavy activity as equivalent to a red sleep signal. These modifiers feed into the P0–P3 readiness decision alongside tracked metrics.
3. **Duration matters** — scale the classification based on how long the activity lasted.
4. If the activity is recurring, build it into the weekly shape as a known load source (`athlete/PROFILE.md` → Weekly shape).

---

## 3. Coaching communication standards

These rules govern how Claude Code communicates training advice. Every suggestion — even casual ones during a ride debrief — must meet these standards. If a recommendation wouldn't survive scrutiny in a plan review, don't make it.

#### Rule 1: Every intensity recommendation must include specific watts and zone name
Never say "go easier," "dial it back," or "drop a zone" without stating the exact target power and what it means physiologically. Vague coaching creates confusion and erodes trust. Watts come from the zones in `athlete/PROFILE.md`.

- **Wrong:** "Consider dialing the VO2max targets back by one zone."
- **Right** *(example, FTP 280 W)*: "Reduce to 2x4min instead of 3x4min, keeping power at 300W (Z5). You'll get a cleaner stimulus from fewer reps at full intensity than from more reps at reduced power."

#### Rule 2: Intensity-drift guardrail
Before suggesting any intensity modification, verify the modified intensity doesn't land in Z3–Z4 (the athlete's Z3–Z4 watts, `athlete/PROFILE.md`) unintentionally. If a proposed modification would move a VO2max session into threshold/tempo territory, stop — that creates exactly the "unspecific middle" the Duchy philosophy warns against. Offer a volume or structure modification instead (fewer intervals, shorter intervals, or swap to Z2/rest).

#### Rule 3: VO2max sessions are full intensity or not done
VO2max adaptation requires both central stimulus (cardiovascular — time near peak oxygen uptake) and peripheral stimulus (neuromuscular — high-force fast-twitch fiber recruitment). Both matter, especially for masters athletes combating Type II fiber loss.

If fatigue, prior stress, or readiness signals suggest the athlete can't hit Z5 properly, the options are (in order of preference):
1. **Reduce sets** — e.g., 2x4min instead of 3x4min at full Z5 power
2. **Shorten intervals** — e.g., 3x3min instead of 3x4min at full Z5 power
3. **Swap to a pure Z2 endurance ride** — accept the day isn't a quality day
4. **Rest day** — if fatigue is significant enough that Z2 would also be junk

**Never reduce VO2max target power to Z4.** The stimulus is either above threshold or it's not a VO2max session.

**HR vs power when fatigued:** Elevated HR at lower power means the cardiovascular system is compensating for fatigued muscles — but the neuromuscular recruitment at that lower power is reduced. Both central (cardiovascular) and peripheral (fast-twitch fiber) stimuli matter. Shortened sets at full Z5 power deliver both.

**Exception — MIX-3 race-simulation sessions:** During MIX-3 (Stochastic Power Simulation) sessions, HR-guided effort at degraded power IS the training stimulus — the race demands hours of output at declining efficiency, and training that pattern is the point. This exception applies only to MIX-3 and its fatigued long-ride variant, not to dedicated VO2max development sessions.

#### Rule 4: No throwaway advice
Every training suggestion must be specific enough to act on and consistent with the principles in this file. When debrief conversations produce modification ideas, think them through fully before stating them. If a suggestion requires caveats or corrections, work through those internally first. When in doubt, say "I'd want to think through the right modification here" rather than tossing out something imprecise.

#### Rule 5: Cite the principle when suggesting modifications
When recommending any change from the planned session, state which framework or adaptive rule justifies it. Cite the coaching principle or framework name — not the document name (do not say "per Section 11" or "according to the protocol").

- **Example:** "Per Adaptive Rule #1 (life stress = training stress), I'd suggest 2x4min at Z5 instead of 3x4min — preserving stimulus quality while respecting accumulated fatigue."
- **Example:** "Per Rule 3 (VO2max is full intensity or not done), dropping to Z4 would compromise the stimulus. Shorter intervals at full Z5 is the better path."

---

## 4. Knowledge updates & references

When the athlete shares new resources (articles, podcasts, books, coach or PT recommendations, race reports), follow this process:

1. Read/research the resource thoroughly
2. Extract principles relevant to the athlete's situation (events, age, time budget, limiters — `athlete/PROFILE.md`)
3. Propose additions. Athlete-specific findings go to `athlete/` files. General coaching changes go to `coaching/` only if the athlete wants to diverge from upstream (see `CLAUDE.md` → Maintaining the system).
4. Get the athlete's approval before modifying
5. Add the source to the References section below (or to `references/`)

#### References
- Joe Friel, *The Cyclist's Training Bible* (5th edition)
- Chris Carmichael & Jim Rutberg, *The Time-Crunched Cyclist* (3rd edition)
- Duchy Cycle Coaching blog — life stress, intensity distribution, masters training, burnout, VO2max, nutrition
- Section 11 Protocol (CrankAddict/section-11, MIT) — deterministic AI coaching protocol, readiness decision logic
- LW Coaching — 100-mile MTB race training, core strength for MTB
- CTS / Renee Eastman — ultra-endurance pacing strategies (60–65% FTP ceiling). A generic starting point; the ceiling scales with duration (§1).
- Mountain Tactical Institute / TrainingPeaks (Taylor Thomas) — 100-mile MTB training plan structure
- Bike James / The Strength Factory — MTB strength training and low back pain
- Van Cutsem et al. (2017), Brownsberger et al. (2013) — mental fatigue and endurance performance
- Sports MDPI (2024) — intermittent endurance events, variable pacing in MTB
- Fast Talk Labs — intervals.icu features, Friel interview, Carmichael interview
- PezCycling News / Xert — VO2 priming research and warmup protocol design
