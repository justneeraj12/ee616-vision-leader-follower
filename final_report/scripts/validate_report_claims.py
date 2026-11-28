#!/usr/bin/env python3
"""Check that central numerical claims still match accepted JSON evidence."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "work" / "ros2_ws" / "results"
TEX = (ROOT / "final_report" / "main.tex").read_text(encoding="utf-8")


def load(relative: str) -> dict:
    with (RESULTS / relative).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def require(text: str, reason: str) -> None:
    if text not in TEX:
        raise AssertionError(f"Missing report token {text!r}: {reason}")


yolo = load("yolo_measurement_gate_v3/summary.json")
require(f"{yolo['range_rmse_m']:.4f}", "YOLO range RMSE")
require(f"{yolo['bearing_mae_deg']:.4f}", "YOLO bearing MAE")
require(f"{yolo['inference_latency_p95_ms']:.2f}", "YOLO p95 inference")
require(f"{yolo['all_sample_count']:,}", "YOLO total images")

pair = load("pair_gate/summary.json")
require(f"{pair['profiles']['straight']['spacing_rmse_m_worst']:.4f}", "pair straight worst RMSE")
require(f"{pair['profiles']['turn']['spacing_rmse_m_worst']:.4f}", "pair turn worst RMSE")

disturbance = load("disturbance_gate/summary.json")
for follower in ("1", "2", "3"):
    value = disturbance["groups"]["3_combined"]["followers"][follower]["spacing_rmse_m_mean"]
    require(f"{value:.4f}", f"combined disturbance mean RMSE F{follower}")

timing = load("timing_gate/summary.json")
require(f"{timing['real_time_factor_min']:.4f}", "minimum real-time factor")
require(f"{timing['resources']['peak_gpu_memory_mib']:.0f}", "peak visible GPU memory")

recovery = load("search_recovery_evidence/aggregate_summary.json")
if recovery["total_route_completed_run_count"] != 10:
    raise AssertionError("Expected ten completed recovery routes")
if recovery["strict_evaluator_pass_count"] != 4:
    raise AssertionError("Expected four strict mapped passes")
require("completed all ten routes", "recovery completion claim")
require("five runs missed the 90\\%", "strict-pass limitation")
require("83.15", "minimum TRACK fraction limitation")

print("Report claim checks passed.")
