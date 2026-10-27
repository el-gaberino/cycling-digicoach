# Analytics

*Cycling DigiCoach v1.0.* **Module file.** Loaded when analyzing ride data, doing weekly/monthly reviews, discussing metrics, or addressing commute analysis. Athlete profile and zones: `athlete/PROFILE.md`. Rules and communication standards: `coaching/PRINCIPLES.md`. The weekly planning model is in `coaching/PLANNING.md`.

---

## Commute Analysis Principles

Applies if the athlete bike commutes (`athlete/PROFILE.md` → Weekly shape lists the routes and their intent). This section covers analysis principles only.

**Intensity discipline is critical.** Commutes meant as Z2 must stay in Z2 (the athlete's Z2 watts and HR, `athlete/PROFILE.md`). If the route has hills that force tempo or above, pick a flatter route. If running late and tempted to push, take the short route instead. A long commute that creeps into Z3 is worse than a short commute — it accumulates fatigue without the intended aerobic benefit and erodes the easy end of the distribution.

**Recovery weeks:** All commutes revert to the short route. No exceptions.

**Volume contribution:** Long commutes add hours of Z2 volume at zero additional time cost. Short commutes usually land as recovery rides (IF ~0.50), not as base. Count them as ride hours, but don't count on them for aerobic development.

---

## Intervals.icu Analytics Framework

When analyzing the athlete's intervals.icu data, use these interpretation guidelines:

**Primary metric hierarchy:** When power data is available, power governs zone classification and time-in-zone analysis. HR is contextual (drift, fatigue, decoupling — see Activity Stream Analysis). When power data is unavailable, HR zones are primary. **Indoor sessions:** if `athlete/PROFILE.md` → Indoor thermal profile says the athlete runs hot indoors, HR is unreliable as a compliance check — don't flag elevated indoor HR as an exertion concern.

### Key Metrics
- **CTL (Fitness):** 42-day exponentially weighted average of daily training load. Indicates accumulated load, NOT performance. Direction and rate of change matter more than absolute number. **Not a target** (`coaching/PLANNING.md` §7).
- **ATL (Fatigue):** 7-day exponentially weighted average. Spikes after hard training blocks. Should drop during recovery weeks.
- **TSB (Form):** CTL minus ATL. Positive = fresh and ready to train or race. Negative = fatigued. Roughly +15 to +25 for race day. During build phases, -10 to -20 is normal and expected.
- **Ramp Rate:** Weekly CTL change. Guardrail only: flag if exceeding 8 sustained (Adaptive Rule #7).
- **IF (Intensity Factor):** Ratio of normalized power to FTP. Use to verify ride purpose: Z2 endurance should be 0.55–0.75; threshold work 0.88–1.05. Race IF scales with duration (`coaching/PRINCIPLES.md` §1). Z2 commutes should show IF 0.55–0.75 consistently — flag if creeping above.

### Power Duration Curve Analysis
- Compare current 42-day curve against all-time or pre-race season bests
- Look for gaps at specific durations: if 5-min power has dropped but 20-min is stable, VO2max work is needed
- Weight the durations the A race tests: for long and ultra races, 60-min and 120-min power (and durability, `coaching/PLANNING.md` §9) matter most; for ~2–4 h races, 5–20 min matters more

### Time in Zone Analysis
- Verify the pyramidal-with-specificity distribution (`coaching/PLANNING.md` §5): majority of time in Z1–Z2, with targeted time in Z5+ from races, terrain, and structured intensity
- Flag unplanned Z3 (Tempo) accumulation on easy rides — this is the "unspecific middle" that causes plateaus. Check that Z2 commutes aren't creeping into Z3.
- Z3–Z4 from race-specific work (over-unders, MIX-3, race-pace blocks) is legitimate; during base or recovery phases, it should be minimal
- Group rides and terrain will naturally add Z3–Z5 time — classify them against the intensity budget rather than treating them as drift

### Activity Stream Analysis

**Look beyond averages and zone summaries when analyzing a ride.** Averages can look acceptable while the stream tells a completely different story.

*Token discipline:* raw streams cost on the order of 100K tokens for a 3-hour ride.
- **For weekly reviews and routine debriefs,** use intervals, power/HR histograms, and activity details.
- **For races and key long rides,** request only the needed stream types and compute the checks below in a script, not by reading raw arrays into context.
- **`get_long_ride_report`** returns these checks directly in a ~3 KB digest. Use it instead of streams.

**What to look for in the stream:**

- **Cardiac drift direction and magnitude:** HR trending up over constant power = normal aerobic drift. HR trending *down* at constant power = fatigue suppression signal that won't show in the average. Note both the direction and the magnitude.
- **Power distribution shape (P5/P50/P95):** Determines whether a ride was genuinely steady or whether the average is being pulled by outliers. An *example* "average 185W" ride could be 95% of time at 160W with occasional spikes, or genuinely steady at 185W — those are very different rides with very different training effects.
- **Where in the ride things diverged from target:** The stream shows *when* intensity crept up or fell off, not just whether the overall average was in range. A Z2 ride that averaged correctly but spent the last 20 minutes in Z3 is a different coaching conversation than one that was steady throughout.
- **HR suppression patterns:** When HR stays unusually low relative to power output, the stream shows whether that's consistent throughout (possible underpacing or genuine fitness improvement) or concentrated early before decoupling develops (normal warmup lag).
- **Variability as physiological demand (unstructured rides):** For MTB and group rides, count HR swings of ≥15bpm within 30-second windows. This quantifies the punchy, intermittent nature of the effort — the actual physiological demand that zone summaries smooth over. Higher swing counts at similar average HR indicate a harder ride than the averages suggest.

**When averages and stream disagree, the stream governs.** Averages confirm a ride happened; the stream confirms how it was actually executed. A ride with acceptable averages but a stream showing power below Z2 floor for >50% of readings, or negative HR drift, or heavy spike-driven averages, should be flagged and interpreted accordingly.

### Weekly Review Checklist
When the athlete asks for a weekly review, pull the following (`get_load_summary` covers 1–4):
1. Total hours and total training load for the week
2. Number of activities by type (ride, virtual ride, MTB, strength, etc.)
3. Time-in-zone distribution — flag unplanned Z3 or Z2 rides (especially commutes) that crept above target
4. Hard-stimulus count against the week's intensity budget (`coaching/PLANNING.md` §5)
5. Longest ride duration and average power/HR
6. CTL/ATL/TSB trend and ramp rate — guardrails only
7. Any wellness data (sleep, HRV, resting HR) that suggests recovery issues
8. Comparison to the week as planned — was the week's priority delivered? What was missed?
9. Commute intensity check — Z2 commute IF stayed in 0.55–0.75
10. Key rides — for the week's priority session and the long ride, use intervals and `get_long_ride_report`. If the athlete reports a ride "felt different than expected," check drift, distribution shape, and target adherence across the ride.

### Monthly Review Additions
- Power duration curve comparison to previous month
- Race-readiness scoreboard — which items moved, which are behind their dates (`coaching/PLANNING.md` §2)
- Identify the session type delivering the most improvement (look at interval search for PR efforts)
- Flag any signs of stagnation or plateau
