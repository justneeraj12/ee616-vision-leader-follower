# Warehouse Figure Frames

These full-width Gazebo frames were captured from the presentation-only run:

`work/ros2_ws/results/demo_runs/20261122T212604Z_warehouse_nav_mission/`

The route completed with the correct loading and unloading order and zero
recorded robot or mapped-obstacle collision samples. The run is not used for
report metrics. Window movement and screenshot capture increased the sampled
control-period p95 to 150 ms, and Follower 3 recorded an 89.46% `TRACK`
fraction. The evaluator therefore marked the run `fail` under the unchanged
strict checks.

The report's numerical results and plots continue to use the accepted
headless evidence directories named in `SOURCE_AND_CLAIM_MATRIX.md`.
