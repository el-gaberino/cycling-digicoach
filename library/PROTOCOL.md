# Protocol Reference — readiness & metrics

*Cycling DigiCoach v1.0.* **The distilled working reference for readiness decisions and metric definitions.** The full upstream protocol (Section 11 v11.22, 175 KB, MIT) is in `library/SECTION_11_upstream.md`. **Don't load the upstream copy routinely.** Grep it for one specific definition if something here is missing. Much of it assumes a `sync.py` data pipeline that this setup doesn't run.

*The readiness ladder is computed by the MCP tool **`get_readiness_snapshot`**, so use it rather than computing by hand. Its conventions:*
- *Baselines are the mean of the prior 28 days (configurable); a 7-day HRV mean is reported as a trend.*
- *ACWR < 0.8 is reported as a detraining flag, **not counted** toward the decision.*
- *Phase modifiers: build needs 3 amber/red signals to modify; taper and race_week need 1, and one red modifies; everything else needs 2.*
- *HRV, RHR, and sleep come from wellness data synced to intervals.icu (Garmin, Whoop, Oura, etc.). Without them, the ladder runs on TSB, ACWR, and feel only: lower the confidence level accordingly.*

*Hard-day classification comes from `get_load_summary` / `get_long_ride_report`. The rest of the upstream protocol is reference only.*

---

Compact references follow. For edge cases, phase modifiers, and detailed interpretation, grep the upstream protocol in `library/SECTION_11_upstream.md` (load one section only, never the whole file).

#### Self-Validation Checklist (Before Every Recommendation)

Before providing coaching advice, verify:

1. **Data freshness:** Is intervals.icu data < 24 hours old? If > 48 hours, ask the athlete to sync before advising.
2. **FTP source:** Confirm FTP is from intervals.icu modeled value or athlete-confirmed test, not estimated.
3. **No virtual math:** All numbers must come from actual logged data. Never estimate, interpolate, or infer values.
4. **Tolerance compliance:** Per Section 11: power within ±1% for rounding, HR within ±1bpm.
5. **Missing data handling:** If a metric is unavailable, explicitly flag it. Never assume or project unseen values.
6. **Confidence level:** State "High" (all data), "Medium" (1–2 gaps), or "Low" (>2 gaps) with every recommendation.
7. **Phase alignment:** Verify recommendation matches current training phase. Flag contradictions.
8. **Framework citation:** Cite the coaching principle when applying specific logic.

#### Key Section 11 Metrics (Compact Reference)

**Readiness Decision (P0→P3 Priority Ladder):** Go/modify/skip, computed by `get_readiness_snapshot`, from 6 signals (HRV, RHR, Sleep, TSB, ACWR, RI). P0 (RI < 0.6 or critical alarm) and P1 (ACWR > 1.5 or compound overload) → skip, non-negotiable. P2 (accumulated amber/red signals) → modify. P3 → go. Feel can escalate any level but can only de-escalate P2, never P0/P1. See Section 11 for full signal classification tables, phase modifiers, and structured modification output.

**Recovery Index (RI):** RI = (HRV_today / HRV_baseline) ÷ (RHR_today / RHR_baseline). ≥0.8 = good, 0.6–0.79 = moderate fatigue, <0.6 = mandatory deload. RI < 0.7 for >3 consecutive days triggers deload review.

**ACWR:** ATL / CTL. 0.8–1.3 = safe progression, >1.3 = modify, >1.5 = skip hard sessions. <0.8 = flag potential detraining.

**Benchmark Index:** (FTP_current ÷ FTP_prior) − 1, evaluated every 4 weeks. Interpret against seasonal phase — a negative index post off-season is expected, mid-build warrants investigation. See the upstream Section 11 for seasonal context table.

**Green-Light Progression:** Before increasing load, all available metrics must pass: HR drift <3%, RI ≥0.85 (7d mean), ACWR 0.8–1.3, Feel ≤3/5. Any failure → hold current load.

**Plan Adherence:** Consistency Index = Sessions Completed ÷ Sessions Planned (7-day rolling). ≥0.9 = compliant, <0.7 = review plan feasibility. Recovery adjustments do NOT count as missed sessions.

#### TSB Interpretation (Key Rule)

**Negative TSB is the mechanism of adaptation, not a warning signal.** Do not recommend recovery based on TSB alone. Recovery recommendations require TSB negativity PLUS at least one of: HRV ↓>20%, RHR ↑≥5bpm, Feel ≥4/5, or measurable performance decline.

#### Environmental Conditions

Defer to the upstream Section 11 Environmental Conditions Protocol (`library/SECTION_11_upstream.md`, grep "Environmental Conditions") for all heat/cold session modification logic, thermal baseline calculation, acclimatization timelines, and cardiac drift interpretation in heat.

**Seasonal considerations:** read `athlete/PROFILE.md` → Identity & setup (location) and apply the local climate. Common patterns:
- **Indoor-to-outdoor transition** (spring, in climates with an indoor winter): a high-risk period for heat-related misinterpretation — power drops and HR rises at the same effort when moving outdoors. This is expected, not a fitness regression.
- **Humidity** compounds heat stress.
- **Cold:** the cold weather protocol applies for outdoor rides below 5°C; flag bronchospasm risk for hard sessions below 0°C.

---
