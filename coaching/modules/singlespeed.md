# Module — Singlespeed

*Cycling DigiCoach v1.0.* Active when `athlete/PROFILE.md` → Active modules lists `singlespeed`. The athlete's gear library, race gear log, and gear-by-ride notes live in `athlete/SINGLESPEED.md`.

---

## 1. Gear choice is a training and race lever
- **Gear Inches = (Chainring ÷ Cog) × Wheel Diameter (including tire).** Compare options by ratio or gear inches, never by tooth count alone.
- **Choose the gear for the hardest sustained climbs late in the day, not for the fresh first hour.** A gear that's right at the start is often a grind by the back half of a long race.
- **Every gear verdict needs context:** course, distance, effort, HR drift, and how the body felt late (`athlete/SINGLESPEED.md` → Training ride decision framework). One ride on a gear is a data point, not a verdict.
- **Confirm the race gear on race-like terrain late in a long day** (the `Gear` scoreboard item, `coaching/PLANNING.md` §2).
- Gearing interacts with limiters. If a back, knee, or upper-body limiter worsens on grinding climbs, a lighter gear is a limiter-management tool, not just a speed choice.

## 2. Pacing and analysis
- **A singlespeed coasts ~25–60% of the time**, so average power badly understates effort. Pace and review by **NP/IF only** (`coaching/PRINCIPLES.md` §1).
- Surges on short steep pitches inflate NP on short rides; on long rides the coasting share dominates. Read IF by hour (`get_long_ride_report`), not a whole-ride figure alone.
- **Torque minutes.** `get_long_ride_report` reports minutes below 60 rpm above 250 W and below 50 rpm above 300 W, plus % of pedaling time below 60 rpm. **The watt thresholds are fixed in the server, not FTP-relative.** For an athlete whose FTP is well under ~300 W, treat the % below 60 rpm as the primary grind signal and read the minutes with that caveat.

## 3. IF defaults (add to `coaching/PLANNING.md` §7)

| Ride type | Starting IF | Note |
|---|---|---|
| Singlespeed MTB, easy or flow intent | 0.60 | Surges inflate NP; coasting deflates average |
| Singlespeed MTB, technical or hard | 0.67 | |

Replace with the athlete's calibrated values (`get_ride_type_calibration`) in `athlete/PROFILE.md` → Ride-type IF.

## 4. Training
- **Low-cadence strength-endurance** (`library/WORKOUT_REFERENCE.md` §1F) is more relevant here than for geared riders: race climbs are done at whatever cadence the gear forces.
- **Strength work** that supports standing climbing (hinge, single-leg, upper-body pulling, trunk anti-rotation) carries more weight (`coaching/STRENGTH_MOBILITY.md`).
- **Record** singlespeed rides with gear, course, and limiter notes in `athlete/SINGLESPEED.md` (`workflows/ride-debrief.md` §4). Neutral facts in the observation columns; interpretation only in *Read*.
