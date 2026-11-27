
import unittest
from event_registration import Event

class TestEvent(unittest.TestCase):

    def test_registration(self):
        e = Event()
        self.assertEqual(e.register(), "Registration Successful")

    def test_seats(self):
        e = Event()
        e.register()
        self.assertEqual(e.seats, 1)

if __name__ == "__main__":
    unittest.main()
