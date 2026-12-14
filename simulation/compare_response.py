"""Compare PID performance with and without anti-windup."""

import csv
from pathlib import Path

import matplotlib.pyplot as plt

from simulation.joint_simulation import simulate


def calculate_metrics(records):
    target = records[-1]["target"]
    final_position = records[-1]["position"]

    peak_position = max(
        r["position"] for r in records
    )

    overshoot = max(
        0.0,
        (peak_position - target) / abs(target) * 100
    )

    final_error = target - final_position

    tolerance = abs(target) * 0.02

    settling_time = None

    # Find the first sample after the last
    # position outside the 2% tolerance band.
    last_outside = -1

    for index, row in enumerate(records):
        if abs(row["error"]) > tolerance:
            last_outside = index

    next_index = last_outside + 1

    if next_index < len(records):
        settling_time = records[next_index]["time"]

    maximum_integral = max(
        abs(r["integral"]) for r in records
    )

    return {
        "final_position": final_position,
        "peak_position": peak_position,
        "overshoot": overshoot,
        "final_error": final_error,
        "settling_time": settling_time,
        "maximum_integral": maximum_integral
    }


def save_csv(records, filename):
    with filename.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )
        writer.writeheader()
        writer.writerows(records)


def format_value(value):
    if value is None:
        return "Not reached"

    return f"{value:.4f}"


def main():
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)

    baseline = simulate(anti_windup=False)
    protected = simulate(anti_windup=True)

    base_metrics = calculate_metrics(baseline)
    aw_metrics = calculate_metrics(protected)

    save_csv(
        baseline,
        results_dir / "joint_response_baseline.csv"
    )

    save_csv(
        protected,
        results_dir / "joint_response_anti_windup.csv"
    )

    print("=" * 75)
    print("RET502 - JOINT POSITION CONTROL SYSTEM")
    print("PID WITH AND WITHOUT ANTI-WINDUP COMPARISON")
    print("=" * 75)

    print("Target position : 90 degrees")
    print("Kp = 4.0 | Ki = 0.4 | Kd = 2.0")
    print("Simulation duration : 20 seconds")
    print("Settling tolerance  : +/- 2%")
    print()

    print(
        f"{'Performance Metric':<30}"
        f"{'Baseline':>18}"
        f"{'Anti-Windup':>18}"
    )

    print("-" * 75)

    metrics = [
        ("Final position (deg)", "final_position"),
        ("Peak position (deg)", "peak_position"),
        ("Overshoot (%)", "overshoot"),
        ("Final error (deg)", "final_error"),
        ("Settling time (s)", "settling_time"),
        ("Maximum abs integral", "maximum_integral")
    ]

    for label, key in metrics:
        print(
            f"{label:<30}"
            f"{format_value(base_metrics[key]):>18}"
            f"{format_value(aw_metrics[key]):>18}"
        )

    print("-" * 75)

        # Prevent division by zero based on peer code review
    if base_metrics["overshoot"] > 0:
        reduction = (
            (base_metrics["overshoot"]
             - aw_metrics["overshoot"])
            / base_metrics["overshoot"] * 100
        )

        print(f"Overshoot reduction: {reduction:.2f}%")

    else:
        print(
            "Overshoot reduction: N/A "
            "(baseline overshoot is zero)"
        )

    # Save performance metrics
    metrics_file = results_dir / "comparison_metrics.csv"

    with metrics_file.open("w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Metric",
            "Baseline",
            "Anti-Windup"
        ])

        for label, key in metrics:
            writer.writerow([
                label,
                format_value(base_metrics[key]),
                format_value(aw_metrics[key])
            ])

    # Visualization
    fig, axes = plt.subplots(
        2, 2,
        figsize=(15, 10)
    )

    fig.suptitle(
        "RET502 - Joint Position Control System\n"
        "PID Baseline vs Conditional Integration Anti-Windup",
        fontsize=16,
        fontweight="bold"
    )

    plots = [
        (
            axes[0, 0],
            "position",
            "Joint Position Response",
            "Position (deg)"
        ),
        (
            axes[0, 1],
            "error",
            "Position Error",
            "Error (deg)"
        ),
        (
            axes[1, 0],
            "output",
            "Control Output",
            "Control unit"
        ),
        (
            axes[1, 1],
            "integral",
            "Integral Accumulation",
            "Integral error (deg.s)"
        )
    ]

    for ax, key, title, ylabel in plots:

        ax.plot(
            [r["time"] for r in baseline],
            [r[key] for r in baseline],
            label="Without Anti-Windup",
            linewidth=2
        )

        ax.plot(
            [r["time"] for r in protected],
            [r[key] for r in protected],
            label="With Anti-Windup",
            linewidth=2
        )

        ax.set_title(title)
        ax.set_xlabel("Time (s)")
        ax.set_ylabel(ylabel)
        ax.grid(alpha=0.3)
        ax.legend()

    # Target and tolerance
    axes[0, 0].axhline(
        90,
        linestyle="--",
        label="Target (90 deg)"
    )

    axes[0, 0].axhspan(
        88.2, 91.8,
        alpha=0.12,
        label="2% tolerance"
    )

    axes[0, 0].legend()

    # Zero error reference
    axes[0, 1].axhline(
        0,
        linestyle="--",
        linewidth=1
    )

    # Saturation limits
    axes[1, 0].axhline(
        100,
        linestyle="--",
        linewidth=1
    )

    axes[1, 0].axhline(
        -100,
        linestyle="--",
        linewidth=1
    )

    fig.tight_layout(
        rect=[0, 0, 1, 0.94]
    )

    graph_file = results_dir / "pid_comparison.png"

    fig.savefig(
        graph_file,
        dpi=300,
        bbox_inches="tight"
    )

    print()
    print(f"Metrics saved : {metrics_file}")
    print(f"Graph saved   : {graph_file}")
    print("COMPARISON COMPLETED")

    plt.show()


if __name__ == "__main__":
    main()
