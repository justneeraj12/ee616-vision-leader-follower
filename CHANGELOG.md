# Changelog

This file records reviewable project milestones. Detailed evidence and current limitations remain in [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md).

## 0.3.0 - 2026-11-28

### Changed

- Repository navigation now includes the six-page IEEE report, 15-minute final
  presentation, preparation guide, project-package map, and release/archive
  checklist
- Citation metadata now describes the completed ROS 2 and Gazebo simulation
  evidence rather than the earlier camera-geometry-only stage
- Repository navigation now presents the implementation, tests, evidence, and
  demonstrations without a separate review package
- Live demonstration commands use neutral `gazebo-demo` names

### Removed

- Generated report, handbook, review-packet, and report-builder artifacts

### Added

- Editable final-report and final-presentation sources with dated, checksum-
  verified review PDFs
- Final-project artifact index and retained RAPS poster history
- Bounded zero-forward follower `SEARCH`, confirmed `REACQUIRE`, hard timeout,
  target-consistency gate, and convoy hold during recovery
- Ten-run post-freeze recovery matrix with accepted and failed-development
  evidence, component resources, and SHA-256 manifests
- Redesigned experiment console with explicit run outcomes, GPU diagnostics,
  and current/peak resource telemetry
- Industrial visual robot shell and refreshed 1080p mapped-mission recording
  and screenshots
- Local browser experiment console with bounded follower, route, layout, and
  command-dropout selections plus estimator, governor, and resource telemetry
- Convoy-aware leader command governor using follower health without Gazebo
  truth, two deterministic mapped layouts, four-face visual targets, and a
  120-degree mapped-mission camera
- Repeated post-freeze nominal-pair, command-dropout, chain-containment, and
  component-resource evidence with retained failed development attempts
- Mapped three-row warehouse with separate receiving and dispatch docks
- Leader-only Nav2 AMCL, LiDAR, Smac Hybrid-A*, and Regulated Pure Pursuit
- Pair-first mapped-mission repeatability runner, result plot, checksums, and
  retained failed target-association development evidence
- One-command mapped warehouse GUI and recording mode
- VS Code Dev Container configuration for the canonical ROS 2 image
- Integrated build, test, Gazebo GUI, ROS inspection, and stop tasks
- Interactive six-shelf warehouse playground for development
- Developer workflow, project learning maps, and metrics guide
- Canonical Docker environment based on ROS 2 Jazzy and Ubuntu Noble
- ROS 2 workspace with environment and namespace smoke-test nodes
- Minimal headless Gazebo camera world and ROS-Gazebo bridge configuration
- CPU/software-rendering and optional NVIDIA GPU container profiles
- System architecture and reproducible environment documentation
- Deterministic YAML scenario generator and five controlled warehouse conditions
- Pinned AWS no-roof warehouse subset with source provenance and license
- Repeatable scenario transport and AWS laptop-resource benchmarks

### Verified

- Ten of ten recovery-matrix routes completed with zero sampled collisions;
  all three pair repetitions strictly passed
- The controlled blackout exercised bounded zero-forward `SEARCH` and
  confirmed `REACQUIRE`
- All 180 observed three-follower leader-dropout samples commanded zero leader
  output; five chain runs retained unchanged `TRACK`-fraction metric limits
- Six ROS packages build and 151 tests pass; seven toy tests, static checks,
  Compose validation, and accepted/development evidence hashes pass
- Live console telemetry identifies the RTX 3050 Ti and reports GPU utilization,
  memory, diagnostics, and run peaks
- Three governed sparse/wide nominal pair runs passed with 0.0860 m mean
  spacing RMSE and zero collision samples
- Three bounded command-dropout pair runs passed; all 180 fault samples had
  zero leader output and collision samples were zero
- The original three governed chain-containment failures remain retained as
  development evidence rather than being overwritten
- One mapped pair run and three full mapped warehouse runs passed with zero
  robot or mapped-obstacle collision samples
- Mapped full-chain mean spacing RMSE was 0.1313 m, 0.1392 m, and 0.1331 m;
  minimum real-time factor was 0.9810
- ROS 2 Jazzy workspace builds two packages and passes six package tests
- Isolated `/leader` and `/follower_1` namespace probes pass
- Gazebo Sim 8.15.0 bridges 15 timestamped 640×480 RGB camera samples
- NVIDIA container passthrough exposes the RTX 3050 Ti and 4096 MiB VRAM
- GPU-accelerated Gazebo rendering remains unbenchmarked
- All five controlled scenarios deliver timestamped 640×480 RGB frames
- AWS no-roof benchmark passes at 0.9999 median real-time factor with 364.7 MiB peak container memory

### Decisions

- Use Hybrid-A* rather than RRT-Connect for the known 2-D warehouse map and
  differential-drive leader; keep all route planning off the followers
- The frozen baseline leader retains its deterministic waypoint route; the
  post-freeze mapped mission adds leader-only Nav2, LiDAR, and odometry
- Followers retain forward RGB camera and local wheel odometry as formation inputs
- Controlled scenarios are primary Gate 2 environments; the AWS world is an optional visual and resource stress test

### Evidence boundary

The environment and scenario smoke tests do not constitute camera-accuracy, detector, follower-control, physical-robot, or safety evidence.

## 0.1.1 2026-09-18

### Added

- Production-style repository README with architecture, verified evidence, quickstart, validation roadmap, and safety boundary
- GitHub Actions testing on Python 3.11 and 3.12
- Contribution guidance and citation metadata

### Changed

- Repository presentation now follows the structure used in Neeraj Kumar Kanchani's recent research and systems repositories
- Reproduction commands consistently use `python3` for the local Ubuntu environment

## 0.1.0 2026-09-18

### Added

- Deterministic single-pair toy simulation with 32 recorded trials
- Multi-follower warehouse maze with one leader and three followers
- Seven automated tests
- Machine-readable summaries, trial metrics, and time series
- Technical explanation, application rationale, figures, and videos
- Project status, decision log, approval log, and standing operating brief
- Private GitHub repository with curated source, evidence, and review deliverables

### Evidence boundary

The 0.1.x results are two-dimensional kinematic evidence. They are not ROS 2, Gazebo, physical-robot, production-readiness, or industrial-safety results.
