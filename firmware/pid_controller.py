class PIDController:
    """PID controller for robot manipulator joint position."""

    def __init__(
        self,
        kp,
        ki,
        kd,
        output_min=-100.0,
        output_max=100.0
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

        self.integral = 0.0
        self.previous_error = 0.0

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = setpoint - measurement

        proportional = self.kp * error

        self.integral += error * dt
        integral = self.ki * self.integral

        derivative = self.kd * (
            (error - self.previous_error) / dt
        )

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
