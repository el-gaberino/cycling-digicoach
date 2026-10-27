"""Check that the intervals.icu MCP server's credentials work, without printing them.

Run from the coaching folder with the MCP server's environment:
    uv run --directory <path-to-intervals-icu-mcp> python <path-to-this-file>

Reads .env in the MCP server folder (INTERVALS_ICU_API_KEY, INTERVALS_ICU_ATHLETE_ID)
and fetches the athlete record. Prints the athlete's name or what's wrong.
"""

import sys

import httpx

from intervals_icu_mcp.auth import load_config, validate_credentials


def main() -> int:
    config = load_config()
    if not validate_credentials(config):
        print("NOT SET: .env is missing, or still has the placeholder API key or athlete ID.")
        return 1

    athlete_id = config.intervals_icu_athlete_id.strip()
    if not athlete_id.startswith("i"):
        print(f"CHECK ID: athlete IDs look like i123456; got '{athlete_id}'.")

    try:
        response = httpx.get(
            f"https://intervals.icu/api/v1/athlete/{athlete_id}",
            auth=("API_KEY", config.intervals_icu_api_key.strip()),
            timeout=20,
        )
    except httpx.HTTPError as error:
        print(f"NO CONNECTION: couldn't reach intervals.icu ({type(error).__name__}).")
        return 1

    if response.status_code == 401:
        print("WRONG KEY: intervals.icu rejected the API key. Copy it again from Settings > Developer.")
        return 1
    if response.status_code in (403, 404):
        print(f"WRONG ID: the key works, but athlete '{athlete_id}' isn't reachable with it.")
        return 1
    if response.status_code != 200:
        print(f"ERROR: intervals.icu returned HTTP {response.status_code}.")
        return 1

    name = response.json().get("name") or "(no name set)"
    print(f"OK: connected to intervals.icu as {name} ({athlete_id}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
