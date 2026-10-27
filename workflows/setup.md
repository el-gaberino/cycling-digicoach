# Workflow — Setup (install and connect)

**Triggers:** `/setup`, the bootstrap prompt in `SETUP.md`, or `/onboard` failing its connection check. It gets the athlete from "this folder exists" to "Claude can read my intervals.icu data". `/onboard` comes after.

**The athlete may never have used a terminal.** Explain each step in one plain sentence before doing it. Run commands yourself where you can. Commands that need the athlete to type or click (installers, sign-ins, password prompts) go in the app's **terminal panel**, so they can see and answer them; say exactly what they'll see. One step at a time; confirm it worked before moving on.

**Never ask for the API key in chat, and never print it.** It goes into a file the athlete edits themselves (step 4). If they paste it into chat anyway, don't repeat it. Use it as-is and suggest they create a new key in intervals.icu later.

---

## 0. Ask first
In one message:
1. **Mac or Windows?** Every command below depends on it.
2. Do they have an **intervals.icu** account with their rides syncing to it (from Garmin, Wahoo, Strava, Zwift, etc.)? If not, that comes first: create the account at intervals.icu and connect their device. Come back when rides show up.
3. Is this folder the coaching folder, already cloned from GitHub (it has `CLAUDE.md`, `coaching/`, `workflows/`)? If not, do the clone first (`SETUP.md` → Part 1).

Record the OS for the rest of the session.

## 1. Git remote for updates
In this folder: `git remote -v`.
- If `origin` points at `el-gaberino/cycling-coach-template`, rename it: `git remote rename origin upstream`. **Engine updates come from `upstream`; the athlete never pushes there.**
- If `upstream` already exists, skip.
- `git config user.name` and `git config user.email`: if they're empty, ask the athlete for a name and email and set them **for this repo only** (no `--global`). Local commits need them.

## 2. Install uv (runs the intervals.icu server)
Check: `uv --version`.
- **Mac:** `curl -LsSf https://astral.sh/uv/install.sh | sh`
- **Windows (PowerShell):** `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

Then find its full path and keep it for step 5 (the desktop app doesn't always see a new PATH):
- **Mac:** `ls ~/.local/bin/uv` (else `which uv`)
- **Windows:** `where.exe uv` (usually `C:\Users\<you>\.local\bin\uv.exe`)

## 3. Get the intervals.icu server
Clone it into the athlete's home folder and install its dependencies:
- **Mac:** `git clone https://github.com/el-gaberino/intervals-icu-mcp.git ~/intervals-icu-mcp && cd ~/intervals-icu-mcp && <uv> sync`
- **Windows:** `git clone https://github.com/el-gaberino/intervals-icu-mcp.git $HOME\intervals-icu-mcp; cd $HOME\intervals-icu-mcp; <uv> sync`

`uv sync` downloads Python if needed; it can take a minute. Keep the folder's full path for step 5.

## 4. API key and athlete ID (the athlete does this part)
1. Copy the example file:
   - **Mac:** `cp ~/intervals-icu-mcp/.env.example ~/intervals-icu-mcp/.env`
   - **Windows:** `Copy-Item $HOME\intervals-icu-mcp\.env.example $HOME\intervals-icu-mcp\.env`
2. Open it in a text editor for them:
   - **Mac:** `open -e ~/intervals-icu-mcp/.env`
   - **Windows:** `notepad $HOME\intervals-icu-mcp\.env`
3. Tell them, step by step:
   - In a browser, go to **intervals.icu → Settings** (the gear, or intervals.icu/settings). Scroll to **Developer Settings**. Click **Create API Key** (or copy the existing one). Paste it after `INTERVALS_ICU_API_KEY=`, replacing `your_api_key_here`.
   - The **athlete ID** is on the same page next to the API key, or in the address bar on their profile page (`intervals.icu/athletes/i123456` → `i123456`). Paste it after `INTERVALS_ICU_ATHLETE_ID=`.
   - No spaces or quotes. **Save** and close the editor.
4. **Check it** (prints the athlete's name, never the key):
   `<uv> run --directory <intervals-icu-mcp path> python <this folder>/scripts/check_connection.py`
   - `OK: connected … as <name>`: ask "Is that you?", then on to step 5.
   - `NOT SET`: the file wasn't saved, or the placeholders are still there. Reopen it.
   - `WRONG KEY`: copy the key again (whole thing, no spaces).
   - `WRONG ID`: re-check the ID; it starts with `i`.
   - `NO CONNECTION`: internet or firewall. Try again.

## 5. Connect the server to this folder
Copy `.mcp.json.example` to `.mcp.json` in this folder, then replace the two placeholders with the full paths from steps 2 and 3. Use forward slashes on Windows too (`C:/Users/<you>/.local/bin/uv.exe`). Show the athlete the finished file; it holds no secrets. `.mcp.json` is git-ignored because the paths are specific to their computer.

## 6. Restart and confirm
1. **Start a new session in this folder** (the server loads when a session starts). If the app asks whether to allow the `intervals-icu` MCP server from this folder, they should allow it.
2. In the new session, ask Claude to call `get_athlete_profile`. Their name back means setup is done.
3. **Permissions:** read-only intervals.icu tools are pre-approved in `.claude/settings.json`. Anything that writes to their calendar will ask first. That's on purpose.

## 7. Hand off
Tell them, in plain words:
- Setup is done. Next: type `/onboard` (it takes ~20–30 minutes: Claude pulls their data and asks a batch of questions).
- Their personal files will live in `athlete/`. **They're only on this computer.** Back up the folder (Time Machine, OneDrive, iCloud, or their own private GitHub repo; see `FAQ.md`).
- Questions about the system: `FAQ.md` first, then Gabe.

## If something breaks later
- **"intervals-icu tools aren't available":** re-run step 4's check, then step 6. Most often: a new session wasn't started after editing `.mcp.json`, or uv moved.
- **The server starts but calls fail with 401:** the API key was regenerated in intervals.icu. Update `.env` (step 4).
- **`git pull upstream main` says not found or asks for a password:** the GitHub sign-in expired. `gh auth login --web`, then `gh auth setup-git`.
