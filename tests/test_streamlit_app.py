import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class AppointmentDemoTests(unittest.TestCase):
    def test_booking_capacity_cancellation_and_reset(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "streamlit_app.py")).run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual((app.metric[0].value, app.metric[1].value), ("0", "2"))
        app.button[1].click().run()
        self.assertFalse(app.exception)
        self.assertEqual((app.metric[0].value, app.metric[1].value), ("1", "1"))
        app.button[1].click().run()
        self.assertFalse(app.exception)
        self.assertEqual((app.metric[0].value, app.metric[1].value), ("2", "0"))
        app.button[1].click().run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.error), 1)
        self.assertEqual(app.metric[0].value, "2")
        app.button[2].click().run()
        self.assertEqual((app.metric[0].value, app.metric[1].value), ("1", "1"))
        app.button[0].click().run()
        self.assertFalse(app.exception)
        self.assertEqual((app.metric[0].value, app.metric[1].value), ("0", "2"))


if __name__ == "__main__":
    unittest.main()
