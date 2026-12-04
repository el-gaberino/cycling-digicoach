# FAQ

## Using it

**Do I have to use the slash commands?**
No. They're shortcuts. "Check in", "plan my week", or "how did yesterday's ride go?" work too.

**Will it change my intervals.icu calendar without asking?**
No. The check-in shows you the week as a table and waits for your OK before writing anything. Read-only data access is pre-approved; every calendar write asks.

**It told me to do something I can't or won't do. Now what?**
Say so, and say why ("I only have 45 minutes", "my knee's sore", "I'd rather ride with friends Saturday"). It's built to re-plan around your life and to price the trade-off, not to argue. The weekly shape (rest day, group ride, commutes) is yours to move.

**I don't have a power meter / a wellness device.**
It still works. Without outdoor power, outdoor targets use heart-rate zones. Without HRV, resting HR, or sleep data, readiness runs on training load and how you feel, and Claude says its confidence is lower.

**How do I tell it about an injury, a new race, or an FTP test?**
Just tell it. Injuries and limiters go in your profile. A new race: ask for `/block-plan`. A new FTP: update it in intervals.icu, then `/ftp-change`.

**Can I read or edit my files directly?**
Yes. Everything about you is in `athlete/`, as plain Markdown. `PROFILE.md` (zones, budget, limiters) and `STATE.md` (where you are right now) are the two that matter most. Edit them freely; Claude reads them fresh every time.

**It's using up a lot of my Claude usage.**
Check-ins and debriefs are designed to be light (the connector does the heavy math on its own side). The expensive things are big season reviews and asking for raw second-by-second ride data. Start a new session for each check-in rather than one endless conversation.

## Your data

**Where's my data, and who can see it?**
On your computer, in this folder. Your training data stays in intervals.icu; Claude reads it through the connector when you ask. Gabe can't see any of it. Nothing goes back to his repository.

**How do I back it up?**
Your `athlete/` folder exists only on your computer. Avoid putting the coaching folder inside OneDrive or Dropbox (sync services can corrupt git's files). Pick one:
- Time Machine (Mac) or File History (Windows).
- Your own **private** GitHub repo (the best option, since it also keeps history; needs a free GitHub account): ask Claude to "create a private GitHub repo for my coaching data and push to it as `origin`". It will keep Gabe's repo as `upstream` for updates. **Make it private**: your `athlete/` files hold your health and training data, and Gabe's repo is public.

**Is my API key safe?**
It's in `.env` inside the `intervals-icu-mcp` folder, which git ignores and Claude never prints. If it ever leaks (you pasted it somewhere, say), create a new key in intervals.icu → Settings → Developer Settings and update `.env`.

## Updates

**How do I get Gabe's improvements?**
Ask Claude to "pull the latest coaching updates". It runs `git pull upstream main`. Updates only change engine files, never `athlete/`, so your data is safe. Claude should tell you what changed.

**Can I change how it coaches?**
Yes, but there's a trade-off. Changes to *your* numbers and preferences go in `athlete/` and never conflict with updates. Changes to the engine (`coaching/`, `workflows/`, `library/`) are fine too, but a later update may conflict with them; Claude can help merge, or you can keep your version. When in doubt, ask Claude whether a change belongs in `athlete/` or the engine.

**Something in the engine seems wrong.**
Tell Gabe. If it's a real fix, it'll come to you (and everyone else) as an update.

## Troubleshooting
See **SETUP.md → Troubleshooting**, or type `/setup` in a new session to re-check the connection.
