# EE 616 Final Project Package

This page is the compact review map for the completed simulation project.
Detailed protocols, raw rows, retained failures, and limitations remain in the
linked files.

## Project identification

- **Student:** Neeraj Kumar Kanchani
- **Faculty reviewer and coauthor:** Masudul Imtiaz
- **Course:** EE 616-57, section 9189, four credits
- **Project:** Vision-only leader-follower coordination for flexible warehouse
  material transport
- **Implementation:** ROS 2 Jazzy, Gazebo Harmonic, Python, Nav2, and YOLOv8n
- **Target computer:** MSI Katana GF66 12UD, Intel Core i5-12450H, 16 GB RAM,
  and NVIDIA RTX 3050 Ti Laptop GPU with 4 GB VRAM

## Review order

1. Read the [six-page report](../deliverables/Neeraj_Kanchani_EE616_Final_Report_Revision_2026-11-28.pdf).
2. Review the [15-minute presentation](../deliverables/Neeraj_Kanchani_EE616_Final_Presentation_2026-11-28.pdf).
3. Watch the [mapped warehouse demonstration](../deliverables/Neeraj_Kanchani_EE616_Hybrid_AStar_Warehouse_Demo.mp4).
4. Inspect the [system architecture](SYSTEM_ARCHITECTURE.md) and
   [final evidence index](FINAL_EVIDENCE_INDEX.md).
5. Use the [Gazebo demonstration guide](GAZEBO_DEMO_GUIDE.md) or the
   one-command launchers when a live run is required.

## Technical scope

The leader owns the route. In the mapped warehouse mission it uses a static
map, AMCL, leader-only LiDAR, Nav2 Smac Hybrid-A*, and Regulated Pure Pursuit.
Each follower remains independently driven and observes only its immediate
predecessor using a forward RGB camera and local wheel odometry.

The repeated follower pipeline contains:

1. YOLOv8n predecessor detection;
2. monocular relative range and bearing calculation;
3. relative-state EKF estimation;
4. bounded spacing and bearing control;
5. `TRACK`, `PREDICT`, `SAFE STOP`, bounded `SEARCH`, and confirmed
   `REACQUIRE` supervision; and
6. synchronized logging with Gazebo truth restricted to evaluation.

## Main verified results

| Stage | Recorded result |
|---|---|
| Sealed YOLOv8n v3 measurement gate | 100% valid full-visible measurements, 0.0323 m range RMSE, 0.1569 degree bearing MAE, and 9.02 ms inference p95 |
| Nominal pair | Six of six runs passed; worst spacing RMSE was 0.1005 m during turns |
| Incremental nominal chain | Twelve of twelve staged runs passed; worst F1--F3 spacing RMSE was 0.1004, 0.0739, and 0.0523 m |
| Controlled disturbances | All 18 pair-first runs passed; the combined chain showed rearward error growth to 0.1403 m worst RMSE at F3 |
| Mapped warehouse mission | The pair passed before three accepted full-chain runs; zero robot or mapped-obstacle collision samples were recorded |
| Bounded-search recovery matrix | All ten routes completed with zero sampled collisions; three pair runs strictly passed, while five chain runs retained `TRACK`-fraction metric limits |
| Target-laptop timing | 23.09 ms camera-to-measurement p95, 48.35 ms measurement-to-control p95, and 0.9996 minimum real-time factor |
| Regression verification | Six ROS 2 packages built and 151 tests passed; seven toy-simulation tests also passed |

These are simulation results under the declared evaluator. Zero sampled
collisions do not prove physical-robot safety.

## Repository map

| Location | Contents |
|---|---|
| [`final_report/`](../final_report/README.md) | IEEE report source, bibliography, generated figures, claim validator, and dated revisions |
| [`final_presentation/`](../final_presentation/README.md) | Beamer presentation source, preparation guide, and integrity hashes |
| [`deliverables/`](../deliverables/README.md) | Review PDFs, videos, screenshots, posters, and checksums |
| [`work/ros2_ws/src/`](../work/ros2_ws/src) | ROS 2 simulation, perception, control, evaluation, dashboard, and vendor packages |
| [`work/ros2_ws/experiments/`](../work/ros2_ws/experiments) | Versioned experiment configurations |
| [`work/ros2_ws/results/`](../work/ros2_ws/results) | Machine-readable accepted and retained failed evidence |
| [`work/toy_simulation/`](../work/toy_simulation) | Preliminary deterministic Python baseline |
| [`launchers/`](../launchers) | One-command live simulation wrappers |
| [`infrastructure/`](../infrastructure) | Container, environment, development, and benchmark scripts |
| [`docs/`](.) | Architecture, setup, metrics, protocols, decisions, and evidence maps |

## Fast commands

```bash
# Browser experiment console
./launchers/experiment_console.sh

# Mapped warehouse demonstration
./launchers/warehouse_nav_mission.sh

# Pair, chain, and recovery demonstrations
./launchers/pair_turn.sh
./launchers/chain_straight.sh
./launchers/recovery.sh
```

See [Environment Setup](ENVIRONMENT_SETUP.md) before the first run and
[Gazebo Demonstration Guide](GAZEBO_DEMO_GUIDE.md) for display and GPU details.

## Evidence and publication status

- The seven planned simulation gates are frozen and checksum indexed.
- Post-freeze mapped navigation, governance, and bounded search are recorded
  separately from those frozen gates.
- The November 28 report revision is six IEEE conference pages.
- The December 2 presentation is prepared as a 15-minute talk followed by
  questions. No live demonstration is required by the current plan; videos are
  retained as backup.
- The manuscript has not yet been uploaded to arXiv.
- Physical robots, measured industrial throughput, person safety,
  certification, and production readiness remain outside the demonstrated
  evidence.
