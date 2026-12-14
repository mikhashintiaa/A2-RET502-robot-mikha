"""Unit tests for the joint position PID controller."""

import unittest

from firmware.pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional_control(self):
        pid = PIDController(
            kp=2.0,
            ki=0.0,
            kd=0.0
        )

        output = pid.update(10.0, 5.0, 0.1)

        self.assertAlmostEqual(output, 10.0)

    def test_integral_control(self):
        pid = PIDController(
            kp=0.0,
            ki=1.0,
            kd=0.0
        )

        first = pid.update(10.0, 0.0, 0.1)
        second = pid.update(10.0, 0.0, 0.1)

        self.assertAlmostEqual(first, 1.0)
        self.assertAlmostEqual(second, 2.0)

    def test_derivative_control(self):
        pid = PIDController(
            kp=0.0,
            ki=0.0,
            kd=1.0
        )

        first = pid.update(10.0, 0.0, 1.0)
        second = pid.update(10.0, 4.0, 1.0)

        self.assertAlmostEqual(first, 10.0)
        self.assertAlmostEqual(second, -4.0)

    def test_positive_saturation(self):
        pid = PIDController(
            kp=2.0,
            ki=0.0,
            kd=0.0
        )

        output = pid.update(100.0, 0.0, 0.1)

        self.assertEqual(output, 100.0)

    def test_negative_saturation(self):
        pid = PIDController(
            kp=2.0,
            ki=0.0,
            kd=0.0
        )

        output = pid.update(-100.0, 0.0, 0.1)

        self.assertEqual(output, -100.0)

    def test_invalid_time_step(self):
        pid = PIDController(1.0, 0.0, 0.0)

        with self.assertRaises(ValueError):
            pid.update(10.0, 0.0, 0.0)

        with self.assertRaises(ValueError):
            pid.update(10.0, 0.0, -0.1)

    def test_invalid_output_limits(self):
        with self.assertRaises(ValueError):
            PIDController(
                kp=1.0,
                ki=0.0,
                kd=0.0,
                output_min=100.0,
                output_max=-100.0
            )

    def test_reset_controller(self):
        pid = PIDController(1.0, 1.0, 1.0)

        pid.update(10.0, 0.0, 0.1)

        pid.reset()

        self.assertEqual(pid.integral, 0.0)
        self.assertEqual(pid.previous_error, 0.0)


if __name__ == "__main__":
    unittest.main()
