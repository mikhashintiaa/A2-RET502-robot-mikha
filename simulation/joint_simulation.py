"""Single-joint robot manipulator position simulation."""

import csv
from pathlib import Path

from firmware.pid_controller import PIDController


def simulate(anti_windup=False):
    # Simulation parameters
    target = 90.0
    position = 0.0
    velocity = 0.0

    inertia = 1.0
    damping = 2.0

    dt = 0.01
    duration = 20.0

    # PID parameters
    pid = PIDController(
        kp=4.0,
        ki=0.4,
        kd=2.0,
        output_min=-100.0,
        output_max=100.0,
        anti_windup=anti_windup
    )

    records = []

    # Simulation loop
    for step in range(int(duration / dt)):

        output = pid.update(
            setpoint=target,
            measurement=position,
            dt=dt
        )

        # Simplified joint dynamics
        acceleration = (
            output - damping * velocity
        ) / inertia

        velocity += acceleration * dt
        position += velocity * dt

        records.append({
            "time": (step + 1) * dt,
            "target": target,
            "position": position,
            "velocity": velocity,
            "output": output,
            "error": target - position,
            "integral": pid.integral
        })

    return records


def main():
    records = simulate()

    target = records[-1]["target"]
    final_position = records[-1]["position"]
    peak_position = max(r["position"] for r in records)
    final_error = target - final_position

    overshoot = max(
        0.0,
        (peak_position - target) / target * 100.0
    )

    # Save simulation data
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)

    output_file = results_dir / "joint_response_baseline.csv"

    with output_file.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )
        writer.writeheader()
        writer.writerows(records)

    print("=" * 60)
    print("RET502 - JOINT POSITION CONTROL SYSTEM")
    print("SINGLE JOINT MANIPULATOR SIMULATION")
    print("=" * 60)

    print("Initial position : 0.0 deg")
    print(f"Target position  : {target:.2f} deg")
    print("Kp               : 4.0")
    print("Ki               : 0.4")
    print("Kd               : 2.0")
    print("Duration         : 20.0 seconds")
    print("Time step        : 0.01 seconds")
    print("Anti-windup      : Disabled")

    print()
    print("===== SIMULATION RESULTS =====")

    print(f"Final position   : {final_position:.4f} deg")
    print(f"Peak position    : {peak_position:.4f} deg")
    print(f"Final error      : {final_error:.4f} deg")
    print(f"Overshoot        : {overshoot:.2f} %")
    print(f"Total samples    : {len(records)}")

    print()
    print(f"Data saved to: {output_file}")

    print("=" * 60)
    print("SIMULATION COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
