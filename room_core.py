# -*- coding: utf-8 -*-
"""Room checks and CSV output. No Revit API here, so it can be tested anywhere.

A room is a dict with keys: id, number, name, level, area (m2), placed (bool).
Works in IronPython 2.7 (pyRevit) and Python 3.
"""
from __future__ import unicode_literals

import re

SQFT_TO_M2 = 0.09290304
DEFAULT_NAMES = ("", "room", "miestnosť", "místnost")


def natural_key(text):
    """Sort key that puts "2" before "10"."""
    return [(0, int(p), "") if p.isdigit() else (1, 0, p.lower())
            for p in re.findall(r"[0-9]+|[^0-9]+", text)]


def sort_rooms(rooms):
    return sorted(rooms, key=lambda r: (natural_key(r["number"]), r["level"]))


def check_rooms(rooms):
    """Return a list of (room, problem) tuples."""
    counts = {}
    for room in rooms:
        number = room["number"].strip()
        counts[number] = counts.get(number, 0) + 1

    problems = []
    for room in rooms:
        number = room["number"].strip()
        if not number:
            problems.append((room, "Chýba číslo / Missing number"))
        elif counts[number] > 1:
            problems.append((room, "Duplicitné číslo / Duplicate number"))
        if room["name"].strip().lower() in DEFAULT_NAMES:
            problems.append((room, "Chýba názov / Missing name"))
        if not room["placed"]:
            problems.append((room, "Neumiestnená / Not placed"))
        elif room["area"] <= 0:
            problems.append(
                (room, "Neuzavretá alebo nadbytočná / Not enclosed or redundant"))
    return problems


def format_area(area):
    """Two decimals with a decimal comma, as Slovak Excel expects."""
    return "{0:.2f}".format(area).replace(".", ",")


def _cell(value):
    if any(c in value for c in ';"\r\n'):
        return '"' + value.replace('"', '""') + '"'
    return value


def rooms_to_csv(rooms):
    """Semicolon-separated schedule of valid rooms with a total row."""
    valid = sort_rooms([r for r in rooms if r["placed"] and r["area"] > 0])
    rows = [["Číslo", "Názov", "Podlažie", "Plocha [m2]"]]
    for r in valid:
        rows.append([r["number"], r["name"], r["level"], format_area(r["area"])])
    rows.append(["", "Spolu", "", format_area(sum(r["area"] for r in valid))])
    return "\r\n".join(";".join(_cell(c) for c in row) for row in rows) + "\r\n"
