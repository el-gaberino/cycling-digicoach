# Athlete Profile — <Name>

**Stable facts.** This file holds zones, physiology, limiters, constraints, and history. It changes a few times a year: after FTP tests, PT visits, and equipment changes. It is the **single source for zones**. On an FTP/LTHR/Max HR change, follow `workflows/ftp-change.md`. For what's happening *now*, see `athlete/STATE.md`.

*Created <YYYY-MM-DD> by `/onboard`. Anything marked TBD is unknown; fill it in when it's learned.*

---

## Identity & setup

- **<Name>**, <city, region/country> (location sets climate and seasonal notes). Age <N> (masters guidance applies at 40+: <yes/no>).
- **Riding:** <disciplines, years riding, racing background in one line>.
- **Power meters:** <indoor trainer / outdoor bike(s) / none>. *(No outdoor power: outdoor targets use HR zones; see FTP usage rules.)*
- **Wellness data synced to intervals.icu:** <device: HRV / RHR / sleep — or none>.
- **Personal calendar connector for check-ins:** <Google Calendar / other / none (ask at check-in)>.
- **Protected priorities outside training:** <family, work, anything the plan must work around>.

## Active modules

`<none | ultra, singlespeed, body-care>`

*`ultra`: any A/B race of ~8 h+. `singlespeed`: races or trains singlespeed. `body-care`: has PT/mobility prescriptions or wants a daily mobility card. Modules live in `coaching/modules/`.*

## Physiology (current)

| Metric | Value | Source / date |
|---|---|---|
| FTP (outdoor) | **TBD W** | Governs zone tables and all outdoor targets |
| FTP (indoor) | TBD W | Trainer sessions (if different) |
| LTHR | **TBD bpm** | |
| Max HR | **TBD bpm** | |
| Weight | TBD kg | For W/kg and g/kg math; also in `athlete/FUELING.md` |
| Last FTP test | TBD | <protocol, result> |
| Wellness baseline | HRV TBD ms, RHR TBD bpm | Rolling 28 days, as of <date> |

### FTP usage rules
- **Outdoor FTP** governs the zone tables below and all outdoor session targets.
- **Indoor FTP** is used for trainer sessions. If indoor and outdoor diverge by more than 5 W, structured indoor workouts use the indoor value.
- **Test protocol:** <the one protocol this athlete uses, e.g. a 20-min test, a ramp test, a long threshold test>. Retest with the same protocol.
- If it's unclear which FTP applies, ask the athlete.
- **Staleness:** if FTP hasn't been reviewed in more than 60 days, flag it. Don't train to stale zones.

## Zones (single source; all other files reference zone names)

### Power zones (FTP TBD W)
*Standard percentages: Z1 <55%, Z2 56–75%, Z3 76–90%, Sweet Spot 84–97%, Z4 91–105%, Z5 106–120%, Z6 121–150%, Z7 >150%.*

| Zone | Name | Power (W) |
|------|------|-----------|
| Z1 | Active Recovery | TBD |
| Z2 | Endurance | TBD |
| Z3 | Tempo | TBD |
| SS | Sweet Spot | TBD |
| Z4 | Threshold | TBD |
| Z5 | VO2 Max | TBD |
| Z6 | Anaerobic | TBD |
| Z7 | Neuromuscular | TBD |

### Heart rate zones (LTHR TBD, Max TBD)
*From intervals.icu sport settings.*

| Zone | Name | HR (bpm) |
|------|------|----------|
| Z1 | Recovery | TBD |
| Z2 | Aerobic | TBD |
| Z3 | Tempo | TBD |
| Z4 | SubThreshold | TBD |
| Z5 | SuperThreshold | TBD |
| Z6 | Aerobic Capacity | TBD |
| Z7 | Anaerobic | TBD |

## Power profile

| Duration | 12-month best | Last 42 days |
|---|---|---|
| 5 s | TBD | TBD |
| 1 min | TBD | TBD |
| 5 min | TBD | TBD |
| 20 min | TBD | TBD |
| 60 min | TBD | TBD |

*Historical; doesn't change with FTP. Pulled <date>.*

## Limiters

### Performance limiters (what caps results)
| Limiter | Matters most for | Evidence | Lever |
|---|---|---|---|
| TBD | | | |

### Managed conditions (injuries, recurring pain; keep the daily layer, watch for regression)
*For each: pattern, management (incl. any PT prescriptions → `athlete/Daily Body Care.md`), and the regression signal. On-bike or event-stop resets go here too.*

- None reported.

## Indoor thermal profile
<Does the athlete run hot indoors? Does HR climb near max on hard trainer sessions despite cooling? Cooling setup.> *If yes, indoor HR is not a compliance or fatigue signal.*

## Time budget
- **Weekly ride hours:** about **TBD h typical**, a designed **TBD h floor**, and a **TBD h ceiling**. *(Last 12 weeks averaged TBD h/week; build from what actually happens.)*
- **Strength:** typically TBD×/week, ~TBD min per session.

## Weekly shape
*The default. The athlete reshapes it week to week; Claude never proposes trading the rest day for load.*
- **Rest day:** TBD (protected).
- **Group ride:** <day, what it is, typical intensity — or none>.
- **Commutes:** <routes, durations, intent (recovery vs Z2) — or none>.
- **Volume slot:** <when long or extra rides happen, e.g. early mornings, weekends>.
- **Fixed constraints:** <days with no riding, family schedule, recurring non-tracked activity (Adaptive Rule #9)>.

## Ride-type IF
*Calibrated values win over `coaching/PLANNING.md` §7. Run `get_ride_type_calibration` once ~8 weeks of data exist, then quarterly.*

*Paste `get_ride_type_calibration` rows as-is (category × duration bucket). For planning, map a ride to the closest row; intent-based types not covered here fall back to PLANNING §7.*

| Category | Duration | Median IF | p25–p75 | n | As of |
|---|---|---|---|---|---|
| *(not yet calibrated — use PLANNING §7 defaults)* | | | | | |

## Equipment
- **Bikes:** <race bike(s), training bike(s), trainer and app>.
- **Home gym:** <bar/rack/plates, dumbbells (heaviest), kettlebells, bands, suspension trainer, bench — or gym membership>.
- **Space limits:** <ceiling height (box work, overhead press possible?), floor space>.

## Training history
- **Last 12 months:** TBD ride h / TBD ride TSS. CTL now TBD (peak TBD on <date>).
- **Key events:** <prior races and results>.
- Race recaps and the projection table: `athlete/RACE_HISTORY.md`.
