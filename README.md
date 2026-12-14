# Robot Mikha
### PID-Based Robot Manipulator with Git & CI/CD Integration

---

## 📖 Deskripsi Proyek

**Pengembangan Sistem Kendali Posisi Joint Robot Manipulator Berbasis PID dengan Integrasi Git dan CI/CD**

Proyek ini mengimplementasikan sistem kendali posisi joint robot manipulator berbasis PID yang dilengkapi dengan simulasi numerik dan pengujian otomatis. Proyek ini juga menerapkan Git, Conventional Commits, serta integrasi CI/CD dalam pengembangan perangkat lunak robotika.

## Informasi Akademik

| Informasi | Keterangan |
|---|---|
| Nama | Mikha Shintia Sitorus |
| NIM | 4222401060 |
| Jurusan | Teknik Elektro |
| Program Studi | Teknik Rekayasa Robotika |
| Mata Kuliah | RET502 - Arsitektur Sistem Robot Cerdas |
| Dosen | Ryan Satria Wijaya, S.Tr.T., M.Tr.T. |
| Praktikum | Week 8 - Version Control and CI/CD |
| Semester | Gasal 2026/2027 |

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