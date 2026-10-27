# Setup

This gets you from nothing to a working Cycling DigiCoach, an AI cycling coach that reads your intervals.icu data. **Claude does most of the work.** You install an app or two, make a folder, and paste one message. Claude then walks you through the rest and asks before running anything.

**Time:** ~30 minutes for setup, then ~20–30 minutes for onboarding.

## A few words you'll see
- **Session:** one conversation with Claude in the app's **Code** tab, tied to a folder on your computer.
- **Terminal panel:** a box in the app where commands run. Claude uses it; sometimes it asks you to type or click something there.
- **Repository (repo) / clone:** the coach's files live in a repository on GitHub. Cloning downloads them to your computer, in a way that can pull updates later.
- **Connector (MCP server):** a small program on your computer that lets Claude read your intervals.icu data.

## What you need first
- **A paid Claude plan** (Pro or Max). Claude Code needs one.
- **An intervals.icu account** with your rides syncing into it (from Garmin, Wahoo, Strava, Zwift, etc.). Free is fine. A few months of history makes the coaching much better.
- **A GitHub account** (free at github.com/signup). Send Gabe your GitHub username, then accept his invite to the `cycling-digicoach` repository (check your email, or github.com/notifications).
- A Mac or a Windows PC. **Windows only:** install **Git for Windows** first (git-scm.com/download/win; the default options are fine). Claude Code on Windows needs it to run commands.

---

## Part 1 — Get the app and the folder (you do this)

1. **Install the Claude desktop app** from claude.ai/download and sign in.
2. **Make a folder** for your coach, for example:
   - Mac: a folder named `Cycling-DigiCoach` in your home folder
   - Windows: `C:\Users\<you>\Cycling-DigiCoach`

   Your training files will live here. Keep it out of OneDrive or Dropbox sync folders; those can trip up git. Back it up another way (see the FAQ).
3. In the Claude app, open the **Code** tab, start a new session, and pick **that folder** as the session's folder.
4. **Paste this message** and send it:

   > I'm setting up Cycling DigiCoach from https://github.com/el-gaberino/cycling-digicoach. First ask me whether I'm on Mac or Windows. Then help me install the GitHub CLI (and Git, if I'm on a Mac and don't have it), check `gh auth status` and, only if I'm not signed in, sign me in with `gh auth login --web`, then run `gh auth setup-git`. Then download the repo into this folder: `git init -b main`, `git remote add upstream https://github.com/el-gaberino/cycling-digicoach.git`, `git pull upstream main`. When the files are here, read `workflows/setup.md` and follow it with me step by step.

Claude will ask before each command. Some steps need you: clicking **Install** on an installer, typing a one-time code into a GitHub web page, or approving a password prompt. Claude will say exactly what to expect. If the app asks whether to **trust this folder**, say yes.

## Part 2 — Connect intervals.icu (Claude walks you through it)

Once the files are downloaded, Claude follows `workflows/setup.md`. In short:
1. Installs **uv** (the tool that runs the connector).
2. Downloads the **intervals.icu connector** into your home folder.
3. Opens a small text file for **you** to paste your intervals.icu **API key** and **athlete ID** into. Find them at intervals.icu → Settings → Developer Settings. **You never paste the key into the chat.**
4. Checks the connection and tells you the name it found. Make sure it's yours.
5. Points this folder at the connector (a file called `.mcp.json`; Claude writes it).
6. Asks you to **start a new session** in the folder so the connector loads. Allow the `intervals-icu` server if the app asks.

If you stop halfway, open a session in the folder later and type `/setup`. It picks up where things are.

## Part 3 — Onboard

In a new session in the folder, type **`/onboard`**. Claude pulls your data, shows you everything it's going to ask, then goes one topic at a time with a few short questions each. Short answers and "don't know" are fine. At the end it writes your profile and shows you a summary to correct.

**What it asks** (handy to have in mind beforehand):
- **The essentials:** you (location, age, background) · your races (dates, distances, priority, goals) · your week (hours, rest day, group rides, commutes) · your body (injuries, aches, PT work) · strength (what you do, equipment) · how your FTP and heart-rate numbers were set.
- **Optional, skippable as a whole:** fueling on long rides · setup (trainer, wellness device, calendar, bikes).

Then run **`/block-plan`** to plan up to your first race, and **`/weekly-checkin`** each week after that.

---

## Troubleshooting

| What you see | What to do |
|---|---|
| Claude says the intervals-icu tools aren't available | Start a **new** session in the folder (the connector loads at session start). Still missing? Type `/setup`. |
| The check says `WRONG KEY` | Copy the API key again from intervals.icu → Settings → Developer Settings. The whole thing, no spaces. |
| The check says `WRONG ID` | The athlete ID starts with `i`, e.g. `i123456`. It's in the address bar on your intervals.icu profile page. |
| `command not found` right after installing something (git, gh, uv) | Quit and reopen the Claude app, then start a new session in the folder. Or ask Claude to use the full path. |
| `Repository not found` when downloading | Accept Gabe's GitHub invite first. Signed in to more than one GitHub account? `gh auth status` shows which is active; `gh auth switch` picks the one Gabe invited. Then try again. |
| Windows: Claude can't run any commands | Install Git for Windows (git-scm.com/download/win), quit and reopen the app. |
| Windows blocks the uv install script | Use the command exactly as Claude gives it (it includes `-ExecutionPolicy ByPass` for that one command). |
| Something else | Copy the exact error into the chat and ask Claude. Still stuck: send Gabe the error and what step you were on. |

## What's on your computer afterward
- `Cycling-DigiCoach/`: this folder. **`athlete/`** holds your data; everything else is the shared coaching engine.
- `intervals-icu-mcp/` in your home folder: the connector. Your API key is in its `.env` file, which is never committed or shared.
- What leaves your computer: your conversations go to Claude, the connector talks to intervals.icu, and GitHub is used to download the coach and its updates. Your `athlete/` files are never uploaded anywhere unless you set that up yourself.
