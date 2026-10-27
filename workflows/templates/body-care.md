# Body Care Card Templates

*Only used when `athlete/PROFILE.md` → Active modules lists `body-care` (`coaching/modules/body-care.md`).*

**Assembly rules and calendar-safe formatting for the daily Body Care card (intervals.icu, type `Yoga`).** The card *content* — the athlete's daily layer, post-ride block, and non-ride block — lives pre-rendered in `athlete/BODY_CARE_CARDS.md`. Paste those blocks as they are. Don't re-derive them from the modules at each push.

**Source of truth:** the athlete's prescriptions in `athlete/Daily Body Care.md` (daily layer, e.g. from a PT) and the routine table in `coaching/STRENGTH_MOBILITY.md` → Mobility Structure (post-ride and non-ride blocks). When either source changes, regenerate `athlete/BODY_CARE_CARDS.md` first (note the date at its top), then push.

---

## Calendar-safe form
- `*` bullets, never `-` or `•`.
- **Durations spelled out in words** ("about one minute per side"). A bare "60s" gets parsed as a workout step.
- A blank line after each header.

## Assembly
- **Card = [optional context line] + Daily layer + (Post-ride block OR Non-ride block).** Add a closing line only if one applies.
- **Title:** `Body Care — Ride Day`, `Body Care — Non-Ride Day`, `Body Care — Rest Day`, or `Body Care — Travel Day`. Add a short parenthetical for context when useful, e.g. `(race week)` or `(travel day)`.
- **Duration:** ride days `1080` s (18 min); all other days `600` s (10 min), unless `athlete/BODY_CARE_CARDS.md` sets others.
- **Travel days** with a ride: use the post-ride block. Without a ride: the non-ride block, if there's floor space, plus the travel line.

## Block shapes (filled in `athlete/BODY_CARE_CARDS.md`)

```
Daily layer:

* <movement> — <dose in words>
```

```
Post-ride — before you shower — you're warm, you're in kit:

* <movement> — <dose in words>
```

```
Non-ride routine:

* <movement> — <dose in words>
```

## Optional lines
- **Rest day (top):** `Protected rest. Card still runs — especially today.`
- **Travel day (top):** `Travel day: <the athlete's travel reset> at every stop.`
- **Race week (top):** `Race week. Nothing loaded after Tuesday — a movement snack is fine if you want to feel normal.`
- **Sleep (bottom, the 3–4 nights before a race):** `Sleep banking: tonight counts.`
