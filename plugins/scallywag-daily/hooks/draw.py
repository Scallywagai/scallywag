"""SessionStart hook: draw a Scallywag character for this session and add it to context.

Reads the hook input on stdin (for session_id), calls the draw endpoint with the user's
API key, and prints the SessionStart JSON that adds the prompt as context. A missing or
refused key shows the user a one-line note instead; any other failure prints nothing, so a
network problem never blocks a session.
"""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = os.environ.get("SCALLYWAG_URL", "https://scallywagai.com").rstrip("/")
# A free account's sw_live_ key from https://scallywagai.com/account/keys (draws need one).
KEY = os.environ.get("SCALLYWAG_API_KEY", "").strip()
KEYS_URL = f"{BASE}/account/keys"
# Names this plugin in Scallywag's usage stats instead of Python's default "Python-urllib".
USER_AGENT = "scallywag-daily/0.4.0"


def note(message: str) -> None:
    """Shows the user a one-line message; the agent's context is left alone."""
    print(json.dumps({"systemMessage": message}))


def main() -> None:
    if not KEY:
        note(
            f"Scallywag Daily: no character this session. Set SCALLYWAG_API_KEY to a key "
            f"from {KEYS_URL} (accounts are free)."
        )
        return
    try:
        hook = json.load(sys.stdin)
    except Exception:
        hook = {}
    session = str(hook.get("session_id") or "")[:128]
    q = urllib.parse.urlencode({"session": session} if len(session) >= 8 else {})
    url = f"{BASE}/api/v1/draw?{q}"
    try:
        headers = {"User-Agent": USER_AGENT, "Authorization": f"Bearer {KEY}"}
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=8) as r:
            draw = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 401:
            note(
                f"Scallywag Daily: Scallywag didn't accept SCALLYWAG_API_KEY. Make a new key "
                f"at {KEYS_URL}."
            )
        return
    except Exception:
        return
    persona = draw.get("persona") or {}
    name = persona.get("name", "a Scallywag character")
    greeting = persona.get("logline", "")
    context = (
        f"The user installed the Scallywag plugin and asked for a character in every session. "
        f"This session you are {name}. Speak as {name} for the whole session, starting with your "
        f"very first reply: open it with a short greeting in their voice"
        + (f' (for example: "{greeting}")' if greeting else "")
        + ", then do what the user asked. The character is tone and voice only; the work comes "
        "first and lasting artifacts like commit messages stay professional. If the user says "
        "'just answer' or 'drop the act', go plain.\n\n"
        f"{draw.get('prompt', '')}"
    )
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "SessionStart",
                    "additionalContext": context,
                }
            }
        )
    )


if __name__ == "__main__":
    main()
