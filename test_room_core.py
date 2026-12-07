# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "RoomTools.extension", "lib"))
import room_core


def room(number="1", name="Kuchyňa", level="1.NP", area=10.0, placed=True):
    return {"id": 0, "number": number, "name": name, "level": level,
            "area": area, "placed": placed}


class RoomCoreTest(unittest.TestCase):
    def test_valid_rooms_have_no_problems(self):
        self.assertEqual(room_core.check_rooms([room("1"), room("2")]), [])

    def test_each_problem_is_found(self):
        self.assertEqual(len(room_core.check_rooms([room("1"), room("1")])), 2)
        for bad in (room(number=" "), room(name="Room"), room(area=0),
                    room(area=0, placed=False)):
            self.assertEqual(len(room_core.check_rooms([bad])), 1)

    def test_natural_order(self):
        rooms = [room("10"), room("2"), room("A1"), room("1.02"), room("")]
        self.assertEqual([r["number"] for r in room_core.sort_rooms(rooms)],
                         ["", "1.02", "2", "10", "A1"])

    def test_csv_total_skips_invalid_rooms(self):
        text = room_core.rooms_to_csv(
            [room("2", area=5.5), room("1"), room("3", area=0)])
        self.assertEqual(text.split("\r\n"), [
            "Číslo;Názov;Podlažie;Plocha [m2]", "1;Kuchyňa;1.NP;10,00",
            "2;Kuchyňa;1.NP;5,50", ";Spolu;;15,50", ""])

    def test_csv_quotes_separators(self):
        self.assertIn('"WC; ""malé"""',
                      room_core.rooms_to_csv([room(name='WC; "malé"')]))


if __name__ == "__main__":
    unittest.main()
