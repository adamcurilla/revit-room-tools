# -*- coding: utf-8 -*-
"""Skontroluje miestnosti a vyexportuje ich výkaz do CSV.

The model is only read, never changed.
"""
from __future__ import unicode_literals

from System.IO import File
from System.Text import UTF8Encoding

from pyrevit import DB, forms, revit, script

import room_core

__title__ = "Room\nCheck"


def read_room(room):
    name = room.get_Parameter(DB.BuiltInParameter.ROOM_NAME)
    return {
        "id": room.Id,
        "number": room.Number or "",
        "name": (name.AsString() if name else "") or "",
        "level": room.Level.Name if room.Level else "",
        "area": room.Area * room_core.SQFT_TO_M2,
        "placed": room.Location is not None,
    }


def main():
    collector = (DB.FilteredElementCollector(revit.doc)
                 .OfCategory(DB.BuiltInCategory.OST_Rooms)
                 .WhereElementIsNotElementType())
    rooms = [read_room(r) for r in collector]
    if not rooms:
        forms.alert("V modeli nie sú žiadne miestnosti.", exitscript=True)

    output = script.get_output()
    problems = room_core.check_rooms(rooms)
    if problems:
        output.print_md("## Nájdené problémy: {0}".format(len(problems)))
        output.print_table(
            [[output.linkify(r["id"]), r["number"], r["name"], r["level"], text]
             for r, text in problems],
            columns=["ID", "Číslo", "Názov", "Podlažie", "Problém"])
    else:
        output.print_md("## Miestnosti sú v poriadku")

    path = forms.save_file(file_ext="csv", default_name="vykaz_miestnosti")
    if path:
        # UTF-8 with BOM, so Excel shows Slovak characters correctly
        File.WriteAllText(path, room_core.rooms_to_csv(rooms), UTF8Encoding(True))
        output.print_md("Výkaz uložený.")


main()
