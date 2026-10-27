---
name: ride-debrief
description: Debrief one of the athlete's rides, sessions, or training weeks (not races) from intervals.icu data, with token-disciplined analysis.
---
If `athlete/PROFILE.md` doesn't exist yet, stop and tell the athlete to run `/onboard` first.

Read and follow `${CLAUDE_SKILL_DIR}/../../../workflows/ride-debrief.md`. Never read raw activity streams into the conversation; use `get_long_ride_report`, or a subagent as the doc says.
