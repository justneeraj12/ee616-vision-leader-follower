# Source and Claim Matrix

| Report claim | Primary repository evidence | Interpretation limit |
|---|---|---|
| YOLOv8n v3: 0.0323 m range RMSE, 0.1569 deg bearing MAE, 9.02 ms p95 inference, 100% valid full-visible detections | `work/ros2_ws/results/yolo_measurement_gate_v3/summary.json` | Two sealed Gazebo scenes; not real-camera accuracy |
| Pair: six nominal runs passed; worst spacing RMSE 0.0558 m straight and 0.1005 m turn | `work/ros2_ws/results/pair_gate/summary.json` | Nominal simulated pair only |
| Incremental chain: 12 runs passed and nominal rearward amplification was not observed | `work/ros2_ws/results/chain_gate/summary.json` | Straight and gradual-turn nominal matrix only |
| Combined disturbances: mean spacing RMSE rose from 0.0990 to 0.1068 to 0.1247 m | `work/ros2_ws/results/disturbance_gate/summary.json` | Synthetic disturbances; not physical slip or hardware faults |
| Timing: worst p95 camera-to-measurement 23.09 ms and measurement-to-command 48.35 ms | `work/ros2_ws/results/timing_gate/summary.json` | Observer-side laptop simulation timing; no network or actuator delay |
| Mapped mission: one pair plus three three-follower runs passed; zero sampled robot and mapped-obstacle collisions | `work/ros2_ws/results/warehouse_nav_evidence/summary.json` | Scripted cargo and fixed map; no throughput or manipulation result |
| Search recovery: 10/10 routes completed, but only 4/9 mapped runs passed every strict evaluator check | `work/ros2_ws/results/search_recovery_evidence/aggregate_summary.json` | Local bounded scan; not global relocalization or certified safety |
| Search bounds and fault containment | `work/ros2_ws/results/search_recovery_evidence/aggregate_summary.json` and per-run CSV files | Zero forward search and bounded yaw were checked only in recorded simulation samples |
| Target-laptop resources | `work/ros2_ws/results/timing_gate/resources.json` and `summary.json` | Container-level sampling; not component energy use |

Every number retained in the final manuscript must include its experiment,
units, number of runs or samples, calculation, and limitation.
