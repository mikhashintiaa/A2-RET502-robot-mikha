"""Visualization of single-joint PID simulation results."""

import csv
from pathlib import Path

import matplotlib.pyplot as plt


def main():
    csv_file = Path("results/joint_response_baseline.csv")

    if not csv_file.exists():
        raise FileNotFoundError(
            "Run simulation.joint_simulation first"
        )

    with csv_file.open() as file:
        records = list(csv.DictReader(file))

    time = [float(r["time"]) for r in records]
    target = [float(r["target"]) for r in records]
    position = [float(r["position"]) for r in records]
    error = [float(r["error"]) for r in records]
    output = [float(r["output"]) for r in records]
    integral = [float(r["integral"]) for r in records]

    fig, axes = plt.subplots(2, 2, figsize=(14, 9))

    fig.suptitle(
        "RET502 - Joint Position Control System\n"
        "Baseline PID Without Anti-Windup",
        fontsize=16,
        fontweight="bold"
    )

    # Graph 1: Joint position response
    ax = axes[0, 0]
    ax.plot(time, position,
            color="#2563eb", linewidth=2,
            label="Actual position")
    ax.plot(time, target,
            color="#dc2626", linestyle="--",
            label="Target position (90 deg)")
    ax.axhspan(88.2, 91.8,
               color="green", alpha=0.10,
               label="2% tolerance")
    ax.set_title("Joint Position Response")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Position (deg)")
    ax.legend()
    ax.grid(alpha=0.3)

    # Graph 2: Position error
    ax = axes[0, 1]
    ax.plot(time, error,
            color="#9333ea", linewidth=2)
    ax.axhline(0, color="black", linestyle="--")
    ax.set_title("Position Error")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Error (deg)")
    ax.grid(alpha=0.3)

    # Graph 3: Control output
    ax = axes[1, 0]
    ax.plot(time, output,
            color="#059669", linewidth=2,
            label="PID output")
    ax.axhline(100,
               color="#dc2626", linestyle="--",
               label="Saturation limit")
    ax.axhline(-100,
               color="#dc2626", linestyle="--")
    ax.set_title("Control Output")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Control unit")
    ax.legend()
    ax.grid(alpha=0.3)

    # Graph 4: Integral accumulation
    ax = axes[1, 1]
    ax.plot(time, integral,
            color="#ea580c", linewidth=2)
    ax.set_title("Integral Accumulation")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Integral error (deg.s)")
    ax.grid(alpha=0.3)

    fig.tight_layout(rect=[0, 0, 1, 0.94])

    output_file = Path(
        "results/pid_baseline_response.png"
    )

    fig.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    print("=" * 60)
    print("RET502 - PID RESPONSE VISUALIZATION")
    print("=" * 60)
    print(f"Total samples : {len(records)}")
    print(f"Graph saved   : {output_file}")
    print("Status        : SUCCESS")

    plt.show()


if __name__ == "__main__":
    main()
