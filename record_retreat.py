#!/usr/bin/env python3
"""
Script to create daily journal entries for the nature retreat.
This script generates markdown files for each day from 1 to 8.
"""

import os

def create_daily_entry(day):
    filename = f"day{day}.md"
    content = f"""# Day {day} of Nature Retreat

## Date
[Insert date here]

## Weather
[Describe the weather]

## Activities
- [Activity 1]
- [Activity 2]
- [Activity 3]

## Reflections
[Your thoughts and reflections for the day]

## Photos/Memories
[Notes about photos or special memories]

## Goals for Tomorrow
[What you plan to do next day]
"""
    with open(filename, 'w') as f:
        f.write(content)
    print(f"Created {filename}")

def main():
    for day in range(1, 9):
        create_daily_entry(day)
    print("All daily entries created!")

if __name__ == "__main__":
    main()