#!/usr/bin/env python3
"""How many messages does a sales goal need, and do the hours fit?"""
import argparse
import math

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--customers", type=int, required=True, help="paying customers wanted")
p.add_argument("--weeks", type=int, default=4)
p.add_argument("--reply", type=float, default=0.10, help="share who reply (0-1)")
p.add_argument("--call", type=float, default=0.40, help="share of replies who talk")
p.add_argument("--close", type=float, default=0.25, help="share of talks who buy")
p.add_argument("--minutes-per-message", type=float, default=8)
p.add_argument("--minutes-per-call", type=float, default=30)
p.add_argument("--hours", type=float, help="hours available per week")
a = p.parse_args()

if a.customers < 1 or a.weeks < 1 or not all(0 < r <= 1 for r in (a.reply, a.call, a.close)):
    p.error("customers and weeks must be at least 1; rates must be above 0 and at most 1")

messages = math.ceil(a.customers / (a.reply * a.call * a.close))
calls = math.ceil(a.customers / a.close)
hours = (messages * a.minutes_per_message + calls * a.minutes_per_call) / 60 / a.weeks

print(f"Messages: {messages} ({math.ceil(messages / a.weeks)} a week)")
print(f"Calls: {calls}")
print(f"Hours a week: {hours:.1f}")
if a.hours is not None:
    print("Fits your time." if hours <= a.hours else "Does not fit: lower the goal, add weeks, or start with warmer contacts.")
print("The default rates are guesses. Replace them with your own after two weeks.")
