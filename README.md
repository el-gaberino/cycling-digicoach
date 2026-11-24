# Cycling DigiCoach

ALL HAIL THE DIGICOACH. THE MANDELBAUM TO YOUR SIENFELD. 

A self-coaching system for endurance cyclists, run by Claude Code on your own intervals.icu data. Built for road, gravel, and MTB riders racing events of ~2 to 24 hours.

**What it does:**
- Plans training blocks backward from your target races, with a **race-readiness scoreboard** instead of chasing fitness numbers.
- Runs a **weekly check-in** that builds the week from the time you actually have, checks readiness (HRV, resting HR, sleep, load), and writes sessions to your intervals.icu calendar (they sync to Zwift and Garmin).
- **Debriefs** rides and races from your data, logs strength sessions, and builds race plans (pacing, fueling, kit).
- Keeps everything in plain Markdown files you can read and edit.

**What it isn't:** a human coach, or medical advice. You make the decisions; it gives you the numbers, the trade-offs, and the reasoning.

## Get started
Follow **[SETUP.md](SETUP.md)**. You'll need the Claude desktop app (paid plan), an intervals.icu account, and a GitHub account with access to this repo.

## Day to day
| Type | When |
|---|---|
| `/weekly-checkin` | Once a week, before the week starts |
| `/ride-debrief` | After a ride you want feedback on |
| `/race-plan` | ~10 days before a race |
| `/race-debrief` | Within a day or two after a race |
| `/strength-log` | After lifting |
| `/block-plan` | When a block ends or a new race goes on the calendar |
| `/ftp-change` | After an FTP test changes your zones |

Or just ask in plain words ("how did Saturday go?", "plan my week, I only have 4 hours").

## How it's organized
- **`athlete/`, `races/`, `reviews/`, `references/`:** your data. Created by `/onboard`. Yours alone; updates never touch it.
- **Everything else** (`coaching/`, `library/`, `workflows/`, `.claude/`, `CLAUDE.md`): the shared coaching engine.

Questions: **[FAQ.md](FAQ.md)**.

## Credits
Coaching approach from Gabe Berghuis's own system, built on Joe Friel, Chris Carmichael, Duchy Cycle Coaching, and the Section 11 protocol (CrankAddict/section-11, MIT). intervals.icu connector: [el-gaberino/intervals-icu-mcp](https://github.com/el-gaberino/intervals-icu-mcp) (MIT, a fork of eddmann/intervals-icu-mcp).
