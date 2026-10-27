# Workflow — Log a strength session / set the next loads

**Triggers:** the athlete reports a lift ("did strength A", sets and weights), or the check-in collects last week's lifts.

1. **Record** in `athlete/STRENGTH_LOG.md` → Sessions:
   - format `sets × reps @ load`; note **per hand vs total** for dumbbells;
   - record sets *completed*, and say why if a session was cut short.
   - Mark technique changes (e.g. a slower eccentric) so load drops aren't read as detraining.
2. **Update the "Current working loads" table.**
3. **Next target, using the progression rule** (`coaching/STRENGTH_MOBILITY.md`):
   - reps before weight;
   - top of the rep range on all sets with 2+ reps in reserve → add ~5 lb (upper) or ~10 lb (lower).
   - Apply any **block hold** from `athlete/STATE.md` (e.g. lower body held through a race build).
4. **Constraints:** equipment and space limits from `athlete/PROFILE.md` → Equipment, and any PT rules (e.g. a pull-to-press ratio) from `athlete/STRENGTH_LOG.md` → Program rules.
5. **Session content and movements** come from `athlete/STRENGTH_LOG.md` → Current program. Never estimate a load that isn't in the log. Ask for one.
