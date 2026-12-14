class PIDController:
    """PID controller for robot manipulator joint position."""

    def __init__(
        self,
        kp,
        ki,
        kd,
        output_min=-100.0,
        output_max=100.0,
        anti_windup=False
    ):
        if output_min >= output_max:
            raise ValueError(
                "output_min must be less than output_max"
            )

        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.output_min = output_min
        self.output_max = output_max
        self.anti_windup = anti_windup

        self.integral = 0.0
        self.previous_error = 0.0

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = setpoint - measurement

        proportional = self.kp * error

        derivative = self.kd * (
            (error - self.previous_error) / dt
        )

        # Calculate candidate integral
        candidate_integral = self.integral + error * dt

        integral_change = self.ki * (
            candidate_integral - self.integral
        )

        candidate_output = (
            proportional
            + self.ki * candidate_integral
            + derivative
        )

        # Conditional integration anti-windup
        if self.anti_windup:
            positive_windup = (
                candidate_output > self.output_max
                and integral_change > 0
            )

            negative_windup = (
                candidate_output < self.output_min
                and integral_change < 0
            )

            if not (positive_windup or negative_windup):
                self.integral = candidate_integral

        else:
            self.integral = candidate_integral

        integral = self.ki * self.integral

        output = proportional + integral + derivative

        # Output saturation
        output = max(
            self.output_min,
            min(self.output_max, output)
        )

        self.previous_error = error

        return output

    def reset(self):
        self.integral = 0.0
        self.previous_error = 0.0
