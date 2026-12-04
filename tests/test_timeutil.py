"""ISO-8601 offsets must not be silently normalized by datetime.fromisoformat."""

import unittest

from app.timeutil import parse_utc


class OffsetValidationTests(unittest.TestCase):
    def test_invalid_offset_minutes_are_rejected(self):
        for value in (
            "2026-12-04T10:00:00+01:75",
            "2026-12-04T10:00:00+00:60",
            "2026-12-04T10:00:00-01:99",
            "2026-12-04T10:00:00+0175",
            "2026-12-04T10:00:00+0060",
            "2026-12-04T10:00:00+01:75:00.000",
        ):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_utc(value)

    def test_invalid_offset_hours_are_rejected(self):
        with self.assertRaises(ValueError):
            parse_utc("2026-12-04T10:00:00+24:00")

    def test_valid_offsets_still_convert_to_utc(self):
        self.assertEqual(
            parse_utc("2026-12-04T10:00:00+01:00").isoformat(),
            "2026-12-04T09:00:00+00:00",
        )
        self.assertEqual(
            parse_utc("2026-12-04T10:00:00Z").isoformat(),
            "2026-12-04T10:00:00+00:00",
        )

    def test_plain_dates_are_not_read_as_offsets(self):
        for value in ("2027-01-23", "2027-01-24", "2027-01-31"):
            with self.subTest(value=value):
                self.assertEqual(parse_utc(value).isoformat(), value + "T00:00:00+00:00")
