# 🤖 Joint Position Control System

### PID-Based Robot Manipulator with Git & CI/CD Integration

---

## 📖 Project Overview

**Pengembangan Sistem Kendali Posisi Joint Robot Manipulator Berbasis PID dengan Integrasi Git dan CI/CD**

This project implements a single-joint robot manipulator position control system using a discrete PID controller, output saturation, numerical simulation, and automated unit testing.

The project focuses on applying Version Control System (VCS), Conventional Commits, collaborative development, and Continuous Integration in robotic software engineering.

This system is implemented entirely in Python using a simplified robot joint model without physical robot hardware.

## 🎓 Academic Information

| Information | Description |
|---|---|
| Student | Mikha Shintia Sitorus |
| Institution | Politeknik Negeri Batam |
| Department | Teknik Elektro |
| Study Program | Teknik Rekayasa Robotika |
| Course | RET502 - Arsitektur Sistem Robot Cerdas |
| Lecturer | Ryan Satria Wijaya, S.Tr.T., M.Tr.T. |
| Practicum | Week 8 - Version Control and CI/CD |
| Semester | Gasal 2026/2027 |

## 🎯 Project Objectives

- Implement a discrete PID controller for joint position control.
- Apply output saturation to limit the control signal.
- Simulate a single-joint robot manipulator.
- Analyze PID response and integral accumulation.
- Implement anti-windup protection.
- Manage software development using Git.
- Apply automated testing through GitHub Actions.
- Implement collaborative development through Pull Requests.
- Publish a versioned software release.

## ⚙️ System Architecture

```mermaid
flowchart TD
    A["Target Joint Position"] --> B["Error Calculation"]
    B --> C["PID Controller"]
    C --> D["Output Saturation"]
    D --> E["Joint Dynamics"]
    E --> F["Actual Joint Position"]
    F --> B
    F --> G["Data Logging"]
    G --> H["Response Visualization"]
```

The system applies closed-loop feedback control, where the actual joint position is continuously compared with the desired position.

## 📐 PID Controller

The PID controller calculates the control signal using three components:

- **Proportional (P):** Responds to the current position error.
- **Integral (I):** Accumulates position error over time.
- **Derivative (D):** Responds to the rate of error change.

The controller output is calculated as:

$$
u(t)=K_pe(t)+K_i\int_0^t e(\tau)d\tau+K_d\frac{de(t)}{dt}
$$

The joint dynamics are represented by a simplified model:

$$
J\ddot{\theta}+B\dot{\theta}=u
$$

## 📂 Repository Structure

```text
robot-mikha/
├── hardware/
├── firmware/
│   ├── __init__.py
│   └── pid_controller.py
├── simulation/
│   ├── __init__.py
│   ├── joint_simulation.py
│   └── plot_response.py
├── tests/
│   ├── __init__.py
│   └── test_pid.py
├── ros2_ws/
│   └── src/
│       ├── robot_description/
│       ├── robot_control/
│       ├── robot_navigation/
│       └── robot_perception/
├── docker/
├── docs/
│   └── images/
├── .github/
│   └── workflows/
├── .gitignore
├── .gitattributes
├── requirements.txt
└── README.md
```

The repository follows a monorepo architecture. Hardware, ROS 2, and Docker directories are reserved for future development.

## 🔧 Simulation Configuration

| Parameter | Value |
|---|---:|
| Initial position | 0° |
| Target position | 90° |
| Proportional gain (Kp) | 4.0 |
| Integral gain (Ki) | 0.4 |
| Derivative gain (Kd) | 2.0 |
| Minimum control output | -100 |
| Maximum control output | +100 |
| Inertia parameter | 1.0 |
| Damping parameter | 2.0 |
| Simulation time step | 0.01 s |
| Simulation duration | 20 s |
| Total samples | 2000 |

These parameters are used for a simplified numerical simulation and do not represent the specifications of a physical robot.

## 📊 Generate Response Visualization

```bash
python -m simulation.plot_response
```

The visualization includes:

- Joint position response.
- Position error.
- PID control output.
- Integral accumulation.

## 📈 Baseline Simulation Results

| Performance Metric | Result |
|---|---:|
| Initial position | 0.0000° |
| Target position | 90.0000° |
| Final position | 92.1274° |
| Peak position | 101.0209° |
| Final error | -2.1274° |
| Overshoot | 12.25% |
| Total samples | 2000 |
| Anti-windup | Disabled |

The baseline simulation demonstrates that the PID controller can move the joint toward its target position. However, output saturation and integral accumulation contribute to overshoot and residual position error.

The baseline results will be used as a reference for evaluating the anti-windup implementation.

### Baseline PID Response

![Baseline PID Response](docs/images/pid_baseline_response.png)

## Anti-Windup Performance Evaluation

The conditional integration anti-windup controller
is evaluated using the same PID gains, joint model,
target position, and simulation duration as the baseline.

| Performance Metric | Without Anti-Windup | With Anti-Windup |
|---|---:|---:|
| Final position (deg) | 92.1274 | 90.6181 |
| Peak position (deg) | 101.0209 | 92.9635 |
| Overshoot (%) | 12.2455 | 3.2928 |
| Final error (deg) | -2.1274 | -0.6181 |
| Settling time (s) | Not reached | 10.4800 |
| Maximum abs integral | 122.3893 | 32.8309 |

### PID Response Comparison

![PID Comparison](docs/images/pid_comparison.png)

## Continuous Integration

Automated testing is implemented using GitHub Actions.

| Validation | Result |
|---|---|
| Basic PID unit tests | 8 passed |
| Anti-windup unit tests | 6 passed |
| Total unit tests | 14 passed |
| Pull Request CI | Passed |
| Peer code review | Completed |
| Reviewer approval | Approved |
| Pull Request merge | Completed |

## 📚 Reference

Ryan Satria Wijaya. (2026).
Modul Version Control & CI/CD untuk Robotika.
Semester Gasal 2026/2027.

---

**Developed by Mikha Shintia Sitorus**

Teknik Rekayasa Robotika | Politeknik Negeri Batam

RET502 - Arsitektur Sistem Robot Cerdas