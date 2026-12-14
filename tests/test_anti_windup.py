"""Unit tests for conditional integration anti-windup."""

import unittest

from firmware.pid_controller import PIDController


class TestAntiWindup(unittest.TestCase):

    def test_positive_windup_prevention(self):
        pid = PIDController(
            kp=4.0,
            ki=0.4,
            kd=2.0,
            anti_windup=True
        )

        for _ in range(10):
            output = pid.update(90.0, 0.0, 0.1)
            self.assertEqual(output, 100.0)

        self.assertAlmostEqual(pid.integral, 0.0)

    def test_negative_windup_prevention(self):
        pid = PIDController(
            kp=4.0,
            ki=0.4,
            kd=2.0,
            anti_windup=True
        )

        for _ in range(10):
            output = pid.update(-90.0, 0.0, 0.1)
            self.assertEqual(output, -100.0)

        self.assertAlmostEqual(pid.integral, 0.0)

    def test_normal_integration(self):
        pid = PIDController(
            kp=1.0,
            ki=1.0,
            kd=0.0,
            anti_windup=True
        )

        pid.update(5.0, 0.0, 0.1)
        pid.update(5.0, 0.0, 0.1)

        self.assertAlmostEqual(pid.integral, 1.0)

    def test_disabled_anti_windup(self):
        pid = PIDController(
            kp=4.0,
            ki=0.4,
            kd=2.0,
            anti_windup=False
        )

        for _ in range(10):
            pid.update(90.0, 0.0, 0.1)

        self.assertAlmostEqual(pid.integral, 90.0)

    def test_positive_saturation_recovery(self):
        pid = PIDController(
            kp=0.0,
            ki=1.0,
            kd=0.0,
            output_min=-10.0,
            output_max=10.0,
            anti_windup=True
        )

        # Simulate previously accumulated integral
        pid.integral = 20.0

        output = pid.update(-2.0, 0.0, 1.0)

        self.assertAlmostEqual(pid.integral, 18.0)
        self.assertEqual(output, 10.0)

    def test_negative_saturation_recovery(self):
        pid = PIDController(
            kp=0.0,
            ki=1.0,
            kd=0.0,
            output_min=-10.0,
            output_max=10.0,
            anti_windup=True
        )

        # Simulate previously accumulated integral
        pid.integral = -20.0

        output = pid.update(2.0, 0.0, 1.0)

        self.assertAlmostEqual(pid.integral, -18.0)
        self.assertEqual(output, -10.0)


if __name__ == "__main__":
    unittest.main()
