#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short, followable plan to
/output/entry.txt. Pure standard library, deterministic: the same bytes
on every run. No network, no input files, no randomness."""

import os

PLAN = (
    "Make $1,000 in your first week selling a missed-call text-back service "
    "to local plumbers, clinics and salons. Your AI agent does the work: it "
    "finds 100 businesses on Google Maps with no text-back, drafts a "
    "personal email to each, and builds a 1-page booking page plus an "
    "auto-reply flow. You charge $250 per setup, paid up front by card "
    "link. Day 1: the agent lists 100 businesses and sends 100 emails. "
    "Days 2-3: follow up, take 15-minute demo calls; about 10 reply and "
    "5 close. "
    "Days 4-7: the agent builds each setup in about 2 hours and you deliver "
    "it. Cost to start: $0, free-tier tools only. Maths: 5 closes x $250 = "
    "$1,250; expect 1 install to fail, so $1,000 lands. Money arrives the "
    "day each client pays, before you build. Start today: list 20 plumbers "
    "within 10 miles and draft the first email."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
