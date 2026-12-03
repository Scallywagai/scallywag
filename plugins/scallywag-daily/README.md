# Scallywag Daily

A new [Scallywag](https://scallywagai.com) character at the start of every Claude Code session, whatever you're working on: a stern reviewer one day, a calm incident lead the next. The character sets your agent's tone and voice only; it never changes what the agent is allowed to do. Say "drop the act" and it answers plainly.

## What it runs

One `SessionStart` hook, [`hooks/draw.py`](hooks/draw.py), on session startup only. It uses Python's standard library and nothing else.

1. It sends one HTTPS request to `https://scallywagai.com/api/v1/draw`, passing your Claude Code session ID so the same session keeps the same character.
2. It adds the returned character prompt to the session's context.

If Scallywag can't be reached within a few seconds, it prints nothing and the session starts as normal. If `SCALLYWAG_API_KEY` isn't set, or Scallywag doesn't accept it, the session also starts as normal and Claude Code shows you a one-line note saying how to fix it.

## Settings

| Variable            | What it does                                                                                                                                 |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `SCALLYWAG_API_KEY` | Required. A key from [your account](https://scallywagai.com/account/keys) (accounts are free), sent as a bearer token. A read-only key is enough. |
| `SCALLYWAG_URL`     | Another Scallywag server to draw from. Defaults to `https://scallywagai.com`.                                                                 |

## What gets sent

The session ID, your API key, and a `scallywag-daily` user agent. Scallywag records which character was served, to see what people use. It never receives your code or conversation. See the [Privacy Policy](https://scallywagai.com/privacy).

## Support

Open an issue at [github.com/Scallywagai/scallywag](https://github.com/Scallywagai/scallywag/issues) or email support@scallywagai.com.
