import unittest

from hospital_system import Doctor, General_Doctor, Patient, Specialist


class HospitalPracticeTests(unittest.TestCase):
    def setUp(self):
        self.doctor = General_Doctor("Demo GP", 4, 4.5, "SAMPLE-LIC", 1)
        self.patient = Patient("Demo patient", 25, "SAMPLE-ID")

    def test_fees_are_polymorphic(self):
        specialist = Specialist("Demo specialist", 10, 4.5, "SAMPLE-LIC2", "Cardiology")
        self.assertEqual(self.doctor.calculate_fee(), 500)
        self.assertEqual(specialist.calculate_fee(), 2500)
        self.assertIn("500", self.patient.pay_bill(self.doctor))
        self.assertEqual(Doctor.compare(self.doctor, specialist), "Both doctors have the same rating")

    def test_booking_reserves_and_cancel_releases_capacity(self):
        self.patient.book(self.doctor, "2027-01-01")
        self.assertFalse(self.doctor.is_available())
        with self.assertRaises(ValueError):
            self.patient.book(self.doctor, "2027-01-02")
        self.assertEqual(len(self.patient.appointments), 1)
        appointment = self.patient.appointments[0]
        self.patient.cancel(appointment)
        self.assertTrue(self.doctor.is_available())
        self.assertEqual(appointment.status, "Cancelled")
        with self.assertRaises(ValueError):
            self.patient.cancel(appointment)
        self.assertEqual(self.doctor.booked_today, 0)

    def test_other_patient_cannot_cancel(self):
        self.patient.book(self.doctor, "2027-01-01")
        other = Patient("Other demo patient", 30, "SAMPLE-ID2")
        with self.assertRaises(ValueError):
            other.cancel(self.patient.appointments[0])
        self.assertFalse(self.doctor.is_available())

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            Patient("Demo", -1, "SAMPLE")
        with self.assertRaises(ValueError):
            self.patient.age = 121
        self.assertEqual(self.patient.age, 25)

    def test_confirm_is_not_repeatable(self):
        self.patient.book(self.doctor, "2027-01-01")
        with self.assertRaises(ValueError):
            self.patient.appointments[0].confirm()
        self.assertEqual(self.doctor.booked_today, 1)


if __name__ == "__main__":
    unittest.main()
