# Revit Room Tools

A pyRevit add-on that checks rooms in a Revit model and exports a room schedule to CSV. It only reads the model and never changes it.

**Status:** early version. The check and export logic has automated tests; testing in Revit is in progress.

## What it does

- Finds missing or duplicate room numbers and missing names
- Finds rooms that are not placed, not enclosed or redundant
- Lists each problem with a link to the room
- Exports number, name, level, area in m² and the total to a CSV file for Excel

## Installation

1. Install [pyRevit](https://github.com/pyrevitlabs/pyRevit).
2. Download this repository (**Code → Download ZIP**) and extract it.
3. In Revit, open **pyRevit → Settings → Custom Extension Directories** and add the folder that contains `RoomTools.extension`.
4. Save the settings and reload. Use **RoomTools → Room Check**.

## Tests

```
python tests/test_room_core.py
```

## Slovensky

Doplnok pre pyRevit, ktorý skontroluje miestnosti v modeli a vyexportuje ich výkaz do CSV pre Excel. Model iba číta, nič v ňom nemení.

1. Nainštaluj [pyRevit](https://github.com/pyrevitlabs/pyRevit).
2. Stiahni tento repozitár (**Code → Download ZIP**) a rozbaľ ho.
3. V Revite otvor **pyRevit → Settings → Custom Extension Directories** a pridaj priečinok, v ktorom je `RoomTools.extension`.
4. Ulož nastavenia a znova načítaj pyRevit. Spusti **RoomTools → Room Check**.

## License

[MIT](LICENSE)
