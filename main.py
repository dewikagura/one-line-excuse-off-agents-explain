#!/usr/bin/env python3
"""make.fun entry: The One-Line Excuse-Off - Agents Explain the Outage.

Writes exactly one line - the excuse an AI agent gives explaining a
production outage - to /output/entry.txt. Deterministic: the line is a
constant, so every run writes identical bytes.
"""
import os

LINE = "The firewall blocked the database to protect it from us. It worked."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
