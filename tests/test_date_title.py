import importlib.util
from datetime import datetime as RealDatetime, timezone
from pathlib import Path
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "skills/chat-date-title/scripts/date_title.py"
SPEC = importlib.util.spec_from_file_location("date_title", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class DateTitleTests(unittest.TestCase):
    def test_preserves_manual_topic_exactly(self):
        result = module.calculate_title("手改：A_B / 计划  ", timezone="UTC", on_date="2027-01-02")
        self.assertEqual(result["title"], "270102_手改：A_B / 计划  ")

    def test_replaces_only_leading_date(self):
        result = module.calculate_title("261231_主题_270101", timezone="UTC", on_date="2027-01-02")
        self.assertEqual(result["title"], "270102_主题_270101")

    def test_repeat_is_noop(self):
        first = module.calculate_title("主题", timezone="UTC", on_date="2027-01-02")
        second = module.calculate_title(first["title"], timezone="UTC", on_date="2027-01-02")
        self.assertFalse(second["changed"])
        self.assertEqual(first["title"], second["title"])

    def test_impossible_date_prefix_is_part_of_topic(self):
        for title in ("202612_预算", "999999_编号", "000000_编号"):
            with self.subTest(title=title):
                result = module.calculate_title(title, timezone="UTC", on_date="2027-01-02")
                self.assertEqual(result["title"], "270102_" + title)

    def test_leap_day_prefix_validation(self):
        valid = module.calculate_title("240229_主题", timezone="UTC", on_date="2027-01-02")
        invalid = module.calculate_title("260229_主题", timezone="UTC", on_date="2027-01-02")
        self.assertEqual(valid["title"], "270102_主题")
        self.assertEqual(invalid["title"], "270102_260229_主题")

    def test_untitled_needs_a_real_topic(self):
        for title in ("", "  ", "270101_"):
            with self.subTest(title=title):
                with self.assertRaises(ValueError):
                    module.calculate_title(title, timezone="UTC", on_date="2027-01-02")
        result = module.calculate_title("", timezone="UTC", on_date="2027-01-02", new_topic=" 新主题 ")
        self.assertEqual(result["title"], "270102_新主题")

    def test_unknown_title_is_not_new_chat(self):
        with self.assertRaises(ValueError):
            module.calculate_title(None, timezone="UTC", new_topic="Must not overwrite")

    def test_rejects_bad_timezone_and_date(self):
        for args in ({"timezone": "Not/A_Zone"}, {"timezone": "UTC", "on_date": "2027-02-29"}):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    module.calculate_title("Example", **args)

    def test_uses_user_timezone_at_midnight_boundary(self):
        class FixedDatetime:
            @staticmethod
            def now(zone):
                return RealDatetime(2027, 1, 1, 23, 30, tzinfo=timezone.utc).astimezone(zone)
        with patch.object(module, "datetime", FixedDatetime):
            utc = module.calculate_title("Example", timezone="UTC")
            tokyo = module.calculate_title("Example", timezone="Asia/Tokyo")
        self.assertEqual(utc["title"], "270101_Example")
        self.assertEqual(tokyo["title"], "270102_Example")


if __name__ == "__main__":
    unittest.main()
