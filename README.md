# Vision-Based Leader-Follower Warehouse Convoy

[![CI](https://github.com/justneeraj12/ee616-vision-leader-follower/actions/workflows/ci.yml/badge.svg)](https://github.com/justneeraj12/ee616-vision-leader-follower/actions/workflows/ci.yml)
[![ROS 2](https://img.shields.io/badge/ROS%202-Jazzy-22314E.svg)](https://docs.ros.org/en/jazzy/)
[![Gazebo](https://img.shields.io/badge/Gazebo-Harmonic-F58113.svg)](https://gazebosim.org/docs/harmonic/getstarted/)
[![License](https://img.shields.io/badge/license-AGPL--3.0-blue.svg)](LICENSE)

An EE 616 graduate project by **Neeraj Kumar Kanchani** investigating
camera-based predecessor following for flexible warehouse material transport.

The leader owns the route. Each independently driven follower uses a forward
RGB camera and local wheel odometry to track only the robot immediately ahead.
The complete system is implemented in ROS 2 Jazzy and Gazebo Harmonic and was
evaluated on a laptop with 16 GB RAM and an RTX 3050 Ti Laptop GPU.

> **Project status:** All seven planned simulation gates are complete. The
> repository contains the implementation, automated tests, experiment
> configurations, machine-readable results, report, presentation, and recorded
> demonstrations. Physical robots and production safety were not evaluated.

[![Warehouse convoy in Gazebo with all three followers in TRACK](deliverables/warehouse_mission_screenshots/02_loaded_convoy.png)](deliverables/Neeraj_Kanchani_EE616_Warehouse_Mission_Demo.mp4)

▶ **[Watch the full Gazebo warehouse mission](deliverables/Neeraj_Kanchani_EE616_Warehouse_Mission_Demo.mp4)** — sequential loading, convoy transport, and drop-off with three predecessor-following robots.

## System architecture

```mermaid
flowchart LR
    M["Warehouse mission"] --> G["Convoy governor"]
    G --> L["Leader<br/>AMCL + LiDAR + Hybrid-A* + Pure Pursuit"]
    L --> F1["Follower 1<br/>tracks leader"]
    F1 --> F2["Follower 2<br/>tracks Follower 1"]
    F2 --> F3["Follower 3<br/>tracks Follower 2"]

    subgraph FP["Repeated follower pipeline in an isolated ROS 2 namespace"]
        C["Forward RGB camera"] --> Y["YOLOv8n detection"]
        Y --> RB["Relative range and bearing"]
        O["Local wheel odometry"] --> E["Relative-state EKF"]
        RB --> E
        E --> S["Recovery supervisor"]
        S --> B["Bounded controller"]
        B --> V["Velocity command"]
    end

    T["Gazebo ground truth"] -. "evaluation only" .-> Q["Logger and evaluator"]
    E -.-> Q
    S -.-> Q
    V -.-> Q
```

The leader uses map-based navigation. Followers do not receive the map, LiDAR,
leader pose, or Gazebo truth. Ground truth is restricted to evaluation.

### Visual-loss behavior

```mermaid
stateDiagram-v2
    [*] --> TRACK
    TRACK --> PREDICT: measurement lost
    PREDICT --> TRACK: measurement returns
    PREDICT --> SAFE_STOP: prediction timeout
    SAFE_STOP --> SEARCH: robot stopped
    SEARCH --> REACQUIRE: 3 consistent detections
    SEARCH --> SAFE_STOP: 18 s timeout
    REACQUIRE --> TRACK: 0.5 s confirmation hold
```

Search commands zero forward speed and limits yaw to 0.20 rad/s inside a
bounded scan. This is deterministic recovery logic, not safety-rated behavior.

## Main results

| Experiment | Recorded result |
|---|---|
| YOLOv8n v3 sealed measurement gate | 100% valid; 0.0323 m range RMSE; 0.1569° bearing MAE; 9.02 ms inference p95 |
| Nominal leader-follower pair | 6/6 runs passed; worst spacing RMSE was 0.1005 m during turns |
| Incremental nominal chain | 12/12 staged runs passed; worst F1–F3 RMSE was 0.1004, 0.0739, and 0.0523 m |
| Controlled disturbances | 18/18 pair-first runs passed; combined-chain worst F1–F3 RMSE was 0.1007, 0.1242, and 0.1403 m |
| Mapped warehouse mission | Pair passed before three full-chain runs; zero sampled robot or mapped-obstacle collisions |
| Bounded-search recovery matrix | 10/10 routes completed; five chain runs retained the declared TRACK-fraction limits |
| Target-laptop timing | 23.09 ms camera-to-measurement p95; 48.35 ms measurement-to-control p95; 0.9996 minimum real-time factor |
| Automated verification | 6 ROS 2 packages; 151 ROS tests and 7 toy-simulation tests passed |

RMSE and MAE are error measures, so lower values are better. Zero sampled
collisions apply only to the defined simulator evaluator and do not establish
physical safety. The full claim-to-file mapping is in the
[Final Evidence Index](docs/FINAL_EVIDENCE_INDEX.md).

## Run the project

The canonical environment is the supplied Ubuntu Noble container with ROS 2
Jazzy and Gazebo Harmonic.

```bash
make container-config
make container-build
make environment-check
```

Start the configurable experiment console:

```bash
./launchers/experiment_console.sh
```

Run a demonstration:

```bash
./launchers/warehouse_nav_mission.sh
./launchers/pair_turn.sh
./launchers/chain_straight.sh
./launchers/recovery.sh
```

See [Environment Setup](docs/ENVIRONMENT_SETUP.md) and the
[Gazebo Demonstration Guide](docs/GAZEBO_DEMO_GUIDE.md) for first-run display,
Docker, and GPU instructions.

## Project package

| Item | Link |
|---|---|
| Six-page IEEE report | [PDF](deliverables/Neeraj_Kanchani_EE616_Final_Report_Revision_2026-11-28.pdf) · [LaTeX source](final_report/main.tex) |
| Fifteen-minute presentation | [PDF](deliverables/Neeraj_Kanchani_EE616_Final_Presentation_2026-11-28.pdf) · [LaTeX source](final_presentation/main.tex) |
| Presentation preparation guide | [PDF](deliverables/Neeraj_Kanchani_EE616_Presentation_Prep_2026-11-28.pdf) |
| Mapped warehouse video | [MP4](deliverables/Neeraj_Kanchani_EE616_Hybrid_AStar_Warehouse_Demo.mp4) |
| Demonstration collection | [Artifact index](deliverables/README.md) |
| Complete code and evidence map | [Project package](docs/PROJECT_PACKAGE.md) |

## Repository layout

```text
├── final_report/          IEEE paper source, bibliography, figures, validation
├── final_presentation/    Beamer slides and preparation guide
├── deliverables/          PDFs, videos, screenshots, posters, checksums
├── launchers/             One-command simulation launchers
├── docs/                  Architecture, setup, metrics, and evidence guides
├── infrastructure/        Docker, development, and benchmark scripts
└── work/
    ├── ros2_ws/           ROS 2 packages, experiments, and recorded results
    └── toy_simulation/    Preliminary deterministic Python baseline
```

Key technical references:

- [System architecture](docs/SYSTEM_ARCHITECTURE.md)
- [Metrics guide](docs/METRICS_GUIDE.md)
- [Experiment console](docs/EXPERIMENT_CONSOLE.md)
- [YOLOv8n validation protocol](docs/YOLOV8N_GATE.md)
- [Current evidence and limitations](docs/PROJECT_STATUS.md)

## Scope and limitations

- The detector uses a known-size visual target in controlled simulated lighting.
- At most three followers were evaluated.
- Occlusion was introduced as a synthetic RGB blackout.
- The actuator disturbance was a bounded yaw-command bias, not physical wheel slip.
- No physical robot, person-traffic, industrial-throughput, or safety-certification test was performed.
- Followers would still require an independent safety-rated obstacle and emergency-stop layer for deployment.

## Citation and license

Citation metadata is provided in [CITATION.cff](CITATION.cff). Original project
software and documentation are released under
[GNU AGPL-3.0-only](LICENSE). Third-party components retain their original
terms as listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
