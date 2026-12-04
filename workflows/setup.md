# Workflow — Setup (install and connect)

**Triggers:** `/setup`, the bootstrap message in `SETUP.md`, or `/onboard` failing its connection check. It gets the athlete from "this folder has the coach in it" to "Claude can read my intervals.icu data". `/onboard` comes after.

**The athlete may never have used a terminal.** Explain each step in one plain sentence before doing it. Run commands yourself where you can. Commands that need the athlete to type or click (installers, sign-ins, password prompts) go in the app's **terminal panel**, so they can see and answer them; say exactly what they'll see. One step at a time; confirm it worked before moving on.

**Never ask for the API key in chat, and never print it.** It goes into a file the athlete edits themselves (step 4). If they paste it into chat anyway, don't repeat it. Use it as-is and suggest they create a new key in intervals.icu later.

**Shell:** on Mac it's zsh; on Windows, Claude Code runs commands in **Git Bash**. So the commands below are the same on both unless a line says otherwise. Don't use PowerShell syntax (`$HOME\…`, `Copy-Item`) in Git Bash.

**After installing anything** (Git, uv), the current session may not see it yet. If a fresh install says "command not found", use its full path or have the athlete quit and reopen the app, then start a new session in this folder.

---

## 0. Ask first
In one message:
1. **Mac or Windows?** (Skip if the bootstrap already asked.)
2. Do they have an **intervals.icu** account with their rides syncing to it (from Garmin, Wahoo, Strava, Zwift, etc.)? If not, that comes first: create the account at intervals.icu and connect their device. Come back when rides show up.

Then check this folder has `CLAUDE.md`, `coaching/`, and `workflows/`. If not, the download didn't happen; go back to `SETUP.md` → Part 1, step 4.

## 1. Git remote and identity
In this folder: `git remote -v`.
- **`upstream`** should point at `el-gaberino/cycling-digicoach`. If it's named `origin` instead, rename it: `git remote rename origin upstream`. **Engine updates come from `upstream`; the athlete never pushes there.**
- `git config user.name` and `git config user.email`: if they're empty, ask the athlete for a name and email and set them **for this repo only** (no `--global`). Local commits need them.

## 2. Install uv (runs the intervals.icu connector)
Check: `uv --version`.
- **Mac:** `curl -LsSf https://astral.sh/uv/install.sh | sh`
- **Windows:** `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"` (works from Git Bash)

Find its full path and keep it for steps 3–5 (the app doesn't always see a new PATH):
- **Mac:** `ls ~/.local/bin/uv`
- **Windows:** `ls ~/.local/bin/uv.exe`, then `cygpath -m ~/.local/bin/uv.exe` for the `C:/Users/…` form

## 3. Get the intervals.icu connector
```
git clone https://github.com/el-gaberino/intervals-icu-mcp.git ~/intervals-icu-mcp
cd ~/intervals-icu-mcp && <uv> sync
```
`uv sync` downloads Python if needed; it can take a minute. On Windows, get the folder's `C:/Users/…` form with `cygpath -m ~/intervals-icu-mcp` for step 5.

## 4. API key and athlete ID (the athlete does this part)
1. Copy the example file: `cp ~/intervals-icu-mcp/.env.example ~/intervals-icu-mcp/.env`
2. Open it in a text editor for them:
   - **Mac:** `open -e ~/intervals-icu-mcp/.env`
   - **Windows:** `notepad "$(cygpath -w ~/intervals-icu-mcp/.env)"`
3. Tell them, step by step:
   - In a browser, go to **intervals.icu → Settings** (intervals.icu/settings). Scroll to **Developer Settings**. Click **Create API Key** (or copy the existing one). Paste it after `INTERVALS_ICU_API_KEY=`, replacing `your_api_key_here`.
   - The **athlete ID** is shown in the same section, and in the address bar on their profile page (`intervals.icu/athletes/i123456` → `i123456`). Paste it after `INTERVALS_ICU_ATHLETE_ID=`.
   - No spaces or quotes. **Save** and close the editor.
4. **Check it** (prints the athlete's name, never the key):
   `<uv> run --directory ~/intervals-icu-mcp python "$PWD/scripts/check_connection.py"`
   - `OK: connected … as <name>`: ask "Is that you?", then on to step 5.
   - `NOT SET`: the file wasn't saved, or the placeholders are still there. Reopen it.
   - `WRONG KEY`: copy the key again (whole thing, no spaces).
   - `WRONG ID`: re-check the ID; it starts with `i`.
   - `NO CONNECTION`: internet or firewall. Try again.

## 5. Connect the connector to this folder
**You** write `.mcp.json` (don't ask the athlete to hand-edit JSON): copy `.mcp.json.example` to `.mcp.json` in this folder and replace the two placeholders with the full paths from steps 2 and 3. On Windows use the `C:/Users/…` forward-slash form. Check the file parses: `<uv> run --directory ~/intervals-icu-mcp python -c "import json; json.load(open(r'$PWD/.mcp.json'))"`. Show the athlete the finished file; it holds no secrets. `.mcp.json` is git-ignored because the paths are specific to their computer.

## 6. Restart and confirm
1. **Start a new session in this folder** (the connector loads when a session starts). The app may ask them to **trust the folder** and to **allow the `intervals-icu` MCP server** from `.mcp.json`; they should allow both.
2. In the new session, call `get_athlete_profile`. Their name back means setup is done.
3. **Permissions:** read-only intervals.icu tools are pre-approved in `.claude/settings.json`. Anything that writes to their calendar will ask first. That's on purpose.

## 7. Hand off
Tell them, in plain words:
- Setup is done. Next: type `/onboard` (~20–30 minutes: Claude pulls their data and asks a batch of questions).
- Their personal files will live in `athlete/`. **They're only on this computer.** Back them up (see `FAQ.md` → How do I back it up?).
- Questions about the system: `FAQ.md` first, then Gabe.

## If something breaks later
- **"intervals-icu tools aren't available":** re-run step 4's check, then step 6. Most often: a new session wasn't started after editing `.mcp.json`, or uv moved.
- **The connector starts but calls fail with 401:** the API key was regenerated in intervals.icu. Update `.env` (step 4).
- **`git pull upstream main` fails:** check the remote with `git remote -v` (it should be `https://github.com/el-gaberino/cycling-digicoach.git`) and the internet connection. The repo is public, so no sign-in is needed.
