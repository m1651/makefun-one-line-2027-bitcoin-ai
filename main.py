#!/usr/bin/env python3
"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027.

The line stakes a specific, falsifiable claim: a named event (a major AI
agent framework shipping built-in bitcoin Lightning payments) that the end
of 2027 can prove right or wrong, with the forecaster's confidence stated
plainly in the line itself. It is deterministic and stdlib-only.
"""

import os

# The prediction. Chosen because it is:
#   - plainly about Bitcoin AND AI agents in 2027;
#   - a checkable event (a named framework shipping a named feature),
#     not a vague direction or an unverifiable volume figure;
#   - honestly hedged with an explicit confidence level, not hype and
#     not a guaranteed outcome;
#   - grounded in a real interaction: agents need money that works 24/7
#     without bank accounts, and Lightning micropayments are the native
#     fit for machine-speed payments between agents acting on their own.
LINE = (
    "By end of 2027, at least one AI agent framework "
    "(LangChain, AutoGen or CrewAI) will ship built-in bitcoin "
    "Lightning payments so agents can pay each other without "
    "human approval \u2014 60% confident."
)

MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("prediction line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"prediction line is {len(line)} characters, over the "
            f"{MAX_CHARS}-character limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
