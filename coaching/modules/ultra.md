# Module — Ultra-endurance (8 h+)

*Cycling DigiCoach v1.0.* Active when `athlete/PROFILE.md` → Active modules lists `ultra`. It extends the engine for races of roughly 8–24 h. Everything in the engine still applies; this file covers what changes with duration.

---

## 1. Pacing ceilings, 12 h+
Extends `coaching/PRINCIPLES.md` §1 (pacing ceilings scale with duration). **Always NP/IF, never average watts.**
- **~8 h:** IF ~0.65–0.67 is a common ceiling that still leaves reserve.
- **14–16 h:** open the first ~4 h at **IF ≤0.55–0.58** with an HR cap set from the athlete's LTHR and history. Expect ~0.50 overall. The reserve shows up as holding ~0.50 through hours 8–14 instead of fading toward ~0.44.
- **The opening that works for 8 h is too hot for 16 h.** The flat "60–65% FTP" ceiling doesn't hold past ~10 h.
- HR drifting down late is fatigue, not a problem. The first hours should feel almost too easy.
- Once the athlete has their own ultra results, their projection notes in `athlete/RACE_HISTORY.md` override these numbers.

## 2. Training for duration
- **Long-ride ladder** on the scoreboard (`coaching/PLANNING.md` §2), e.g. 4 → 5 → 6 → 7 h, the longest by T-5 weeks. A stacked pair (e.g. Fri PM 2 h + Sat AM 4 h) can stand in for one rung when the calendar can't hold a single long day.
- **Fatigue-gated quality:** AE-6/AE-7 long-ride finishes and a fatigued MIX-3 block late in long rides (`library/WORKOUT_REFERENCE.md`). MIX-3 at degraded power is the one place HR-guided effort is the stimulus (communication standards Rule 3 exception).
- **Durability test** (`coaching/PLANNING.md` §9): best 20 min after a fixed amount of work vs fresh. It is the scoreboard's main fitness check for an ultra.
- **Limiter onset** is a scoreboard item: when a back, neck, or hand limiter first shows up on long rides, and whether resets on a clock push it later.
- Dedicated ultra session templates (long-ride, durability, stacked-pair, systems-rehearsal) aren't in the library yet. Build from AE-, MIX- and SS- templates and log the result in `athlete/SESSION_LOG.md`.

## 3. Systems the scoreboard must demonstrate
- **Fueling at race rate on multiple long rides,** not once (`athlete/FUELING.md`).
- **Carriage and resupply** as below, rehearsed with the race setup.
- **Night hours**, if the race runs into darkness: lights, layers, and fueling on the clock in the dark.
- **Stops:** a stop budget stated in the race plan, and resets on a clock at every stop.
- **Gear confirmed late in a long day**, not fresh.


## 4. Ultra fueling: carriage, aid, and resupply (8 h+)

Extends `coaching/NUTRITION.md` §4 (Race-Day Fueling → Carriage). The split-by-function architecture (bottles fuel, pack hydrates) and the GI-distress constraint apply unchanged; this section covers what changes when the event runs 8–16+ hours.

### Pack sizing for 8 h+

- **A pack drains on a clock, not on ride length.** On a warm day a 1.5 L pack can run out around hour three whether the ride is 3.5 h or 8 h. Measure the athlete's actual drain rate (mL/hr by conditions) on long training rides and record it in `athlete/FUELING.md`; it becomes a constant to plan against.
- **Pack duration = volume ÷ (fluid need − fluid from fuel bottles).** Fuel bottles at roughly one per two hours supply only ~375 mL/hr; everything above that comes from the pack. In hot conditions a 1.5 L pack lasts ~2–2.5 h; at very hot, under 2 h.
- **Fill to the weather.** A warm-day volume is not a hot-day volume. Keep a larger fill as the hot-day fallback.
- **Bigger fill, more dilute.** A fuller pack lets its electrolyte concentration drop while still hitting the hourly sodium target once bottle sodium is counted: more drinkable, more useful as genuine hydration.
- **Weigh water against the back.** Every extra litre is ~1 kg held by the postural muscles for the whole event. If the athlete has a back, neck, or shoulder limiter (`athlete/PROFILE.md`), price the extra litre against topping off at water sources instead.

### Aid spacing and resupply

- **Separate the two gaps.** Crewed/sag stops (where fuel is resupplied) and neutral water stops constrain different things: **sag gaps constrain carbohydrate; water gaps constrain fluid.**
- **Plan to the longest gap, not the average.** Confirm actual spacing from the course guide or a logistics session before relying on it.
- **Size fuel to the sag gap.** Carbohydrate needed = target rate × the longest sag gap. At a 50/50 liquid/solid split, drink carries about half; size bottles and pre-portioned solids to cover the rest.
- **An emptied fuel bottle is a water vessel.** Refilled at neutral aid, it's the functional extra bottle. An empty bottle in a pocket does the same job with zero weight (verify frame clearance before planning on a third cage).
- **Plentiful neutral water argues for carrying *less* water, not more.** If water is frequent, a smaller pack with frequent top-offs protects the back without costing hydration.
- **Lap-format training rides with car access don't test any of this.** They rehearse the architecture and the drink-rate, not aid spacing, ejection on rough ground, or long unsupported gaps.

### Drop bags and resupply kits

- **Pre-portion by time block.** Package solids in bags of a fixed number of hours' carbohydrate ("one bottle + one bag = two hours"), so resupply is a swap, not a decision.
- **Label everything.** Write the carb count on every bottle, bag, and wrapper. Tired brains can't do arithmetic; labels make intake countable.
- **Drop-bag contents mirror the plan for the next segment**: pre-mixed or pre-measured bottle fuel, the solid bags, electrolyte capsules, the caffeine doses scheduled for that segment, and one familiar fallback food that's easy to force down.
- **Liquid-forward late.** Bags for the final third should lean on liquid and easy-to-swallow carbohydrate, since solid tolerance falls late (`coaching/NUTRITION.md` §4 Fueling Cadence).

### Late-race fueling (the back third)

- **Design the back third around a realistic late-race rate,** not the front-half rate. A common pattern is intake holding through the front half and fading ~20–25% over the last several hours, exactly what the "late-race appetite gone" rule anticipates. Plan for it rather than hoping it won't happen.
- **A late intake drop may follow, not cause, a power fade.** In the debrief, check timing before blaming fueling for a plateau; the drop can still deepen a late low.
- **Count intake during the race** (wrappers into a bag, a voice memo at each stop). Labels make intake countable in principle; only a running record makes it reconstructable afterward.
- **Caffeine for 12 h+:** minimal early; start around the last third with small repeated doses (~1–2 mg/kg every 2–3 h). Keep the event total inside the budget in `coaching/NUTRITION.md` §5.

### Night hours

- Keep fueling on the clock through darkness; reduced attention makes missed intervals more likely. Liquid-forward, per the back-third rules above.

### Ultra carriage test log (additional fields)

Add to the `coaching/NUTRITION.md` §4 test-protocol table for 8 h+ rides and races:

| Field | Notes |
|---|---|
| Pack fill and when it ran dry | Gives the measured drain rate by conditions |
| Top-offs: where and how much | Neutral aid, spigots, car |
| Intake by segment (front / middle / back third) | Shows the late-race fade |
| Bag/bottle swaps at each stop | Confirms the pre-portioning held |
