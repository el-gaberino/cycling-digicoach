# Setup

This gets you from nothing to a working Cycling DigiCoach, an AI cycling coach that reads your intervals.icu data. **Claude does most of the work.** You install one app, make an empty folder, and paste one message. Claude then walks you through the rest and asks before running anything.

**Time:** ~30 minutes for setup, then ~20–30 minutes for onboarding.

## What you need first
- **A paid Claude plan** (Pro or Max) — Claude Code needs one.
- **An intervals.icu account** with your rides syncing into it (from Garmin, Wahoo, Strava, Zwift, etc.). Free is fine. A few months of history makes the coaching much better.
- **A GitHub account**, and Gabe's invite to the `cycling-digicoach` repository accepted (check your email, or github.com/notifications).
- A Mac or a Windows PC.

---

## Part 1 — Get the app and the folder (you do this)

1. **Install the Claude desktop app** from claude.ai/download and sign in.
2. **Make an empty folder** for your coach, for example:
   - Mac: a folder named `Cycling-DigiCoach` in your home folder
   - Windows: `C:\Users\<you>\Cycling-DigiCoach`

   Your training files will live here. If you use a synced folder (iCloud, OneDrive, Dropbox), it doubles as a backup.
3. In the Claude app, open the **Code** tab and start a new session **in that folder**.
4. **Paste this message** and send it:

   > I'm setting up Cycling DigiCoach from https://github.com/el-gaberino/cycling-digicoach. This folder is empty. First ask me whether I'm on Mac or Windows. Then help me install Git and the GitHub CLI if I don't have them, sign in to GitHub with `gh auth login --web` and run `gh auth setup-git`, and clone that repo into this folder with `gh repo clone el-gaberino/cycling-digicoach .`. When it's cloned, read `workflows/setup.md` in it and follow it with me step by step.

Claude will ask before each command. Some steps need you: clicking **Install** on a Git installer, typing a one-time code into a GitHub web page, or approving a password prompt. Claude will say exactly what to expect.

## Part 2 — Connect intervals.icu (Claude walks you through it)

After the clone, Claude follows `workflows/setup.md`. In short:
1. Installs **uv** (the tool that runs the intervals.icu connector).
2. Downloads the **intervals.icu connector** (an MCP server) into your home folder.
3. Opens a small text file for **you** to paste your intervals.icu **API key** and **athlete ID** into. Find them at intervals.icu → Settings → Developer Settings. **You never paste the key into the chat.**
4. Checks the connection and tells you the name it found. Make sure it's yours.
5. Points this folder at the connector (`.mcp.json`).
6. Asks you to **start a new session** in the folder so the connector loads. Allow the `intervals-icu` server if the app asks.

If you stop halfway, open a session in the folder later and type `/setup`. It picks up where things are.

## Part 3 — Onboard

In a new session in the folder, type **`/onboard`**. Claude pulls your data, asks one batch of questions (races, hours per week, injuries, strength, fueling), writes your profile, and shows you a summary to correct. Then run **`/block-plan`** to plan up to your first race, and **`/weekly-checkin`** each week after that.

---

## Troubleshooting

| What you see | What to do |
|---|---|
| Claude says the intervals-icu tools aren't available | Start a **new** session in the folder (the connector loads at session start). Still missing? Type `/setup`. |
| The check says `WRONG KEY` | Copy the API key again from intervals.icu → Settings → Developer Settings. The whole thing, no spaces. |
| The check says `WRONG ID` | The athlete ID starts with `i`, e.g. `i123456`. It's in the address bar on your intervals.icu profile page. |
| `uv: command not found` | Close and reopen the app, or use the full path Claude found (`~/.local/bin/uv` on Mac, `C:\Users\<you>\.local\bin\uv.exe` on Windows). |
| `Repository not found` when cloning | Accept Gabe's GitHub invite first, then run `gh auth login --web` again. |
| Windows blocks the uv install script | Run it in PowerShell exactly as Claude gives it (it includes `-ExecutionPolicy ByPass` for that one command). |
| Something else | Copy the exact error into the chat and ask Claude. Still stuck: send Gabe the error and what step you were on. |

## What's on your computer afterward
- `Cycling-DigiCoach/`: this folder. **`athlete/`** holds your data; everything else is the shared coaching engine.
- `intervals-icu-mcp/` in your home folder: the connector. Your API key is in its `.env` file, which is never committed or shared.
- Nothing is sent anywhere except to intervals.icu (your data) and Claude (your conversations).
