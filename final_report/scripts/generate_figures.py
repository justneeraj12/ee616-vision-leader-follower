#!/usr/bin/env python3
"""Generate reproducible report figures from accepted project evidence."""

from __future__ import annotations

import csv
import json
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image, ImageOps, ImageDraw, ImageEnhance, ImageFont


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "final_report" / "figures"
RESULTS = ROOT / "work" / "ros2_ws" / "results"

INK = "#202020"
MID = "#5E5E5E"
LIGHT = "#F2F2F2"
GRID = "#D7D7D7"


def load(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_vector(fig: plt.Figure, name: str) -> None:
    fig.savefig(
        OUT / name,
        bbox_inches="tight",
        facecolor="white",
        metadata={
            "Creator": "EE 616 project figure generator",
            "CreationDate": None,
            "ModDate": None,
        },
    )
    plt.close(fig)


def wrapped(text: str, width: int) -> str:
    """Wrap each explicit line without breaking technical tokens."""
    return "\n".join(
        textwrap.fill(
            line,
            width=width,
            break_long_words=False,
            break_on_hyphens=False,
        )
        for line in text.splitlines()
    )


def box(ax, x, y, w, h, text, subtitle=None, lw=1.0,
        title_size=8.2, subtitle_size=6.3, dashed=False):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.010,rounding_size=0.008",
        linewidth=lw,
        linestyle="--" if dashed else "-",
        edgecolor=INK,
        facecolor="white",
    )
    ax.add_patch(patch)
    title = ax.text(
        x + w / 2,
        y + h * (0.66 if subtitle else 0.50),
        text,
        ha="center",
        va="center",
        fontsize=title_size,
        fontweight="bold",
        color=INK,
    )
    title.set_clip_path(patch)
    if subtitle:
        max_chars = max(12, int(w * 122))
        subtitle_artist = ax.text(
            x + w / 2,
            y + h * 0.30,
            wrapped(subtitle, max_chars),
            ha="center",
            va="center",
            fontsize=subtitle_size,
            color=MID,
            linespacing=1.15,
        )
        subtitle_artist.set_clip_path(patch)
    return patch


def arrow(ax, start, end, color=INK, style="-|>", lw=1.0, dashed=False,
          rad=0.0):
    ax.add_patch(FancyArrowPatch(
        start, end, arrowstyle=style, mutation_scale=10, linewidth=lw,
        linestyle="--" if dashed else "-", color=color,
        connectionstyle=f"arc3,rad={rad}",
    ))


def architecture() -> None:
    fig, ax = plt.subplots(figsize=(7.1, 3.35))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.02, 0.965, "Robot roles", ha="left", va="top", fontsize=7.2,
            color=INK, fontweight="bold")
    box(ax, 0.02, 0.67, 0.18, 0.22, "Leader",
        "map + LiDAR + AMCL\nHybrid-A* path tracking")
    for i, x in enumerate((0.29, 0.55, 0.81), 1):
        box(ax, x, 0.67, 0.17, 0.22, f"Follower {i}",
            "RGB camera + odometry")
    for x0, x1 in ((0.20, 0.29), (0.46, 0.55), (0.72, 0.81)):
        arrow(ax, (x0, 0.78), (x1, 0.78), lw=1.2)
    ax.text(0.50, 0.935, "Each follower observes only the robot directly ahead",
            ha="center", fontsize=7.4, color=INK)

    stages = [
        ("YOLOv8n", "target box"),
        ("Geometry", "range + bearing"),
        ("EKF", "relative state"),
        ("Supervisor", "track / recover"),
        ("Controller", "bounded speed + yaw"),
    ]
    ax.text(0.02, 0.565, "Repeated follower pipeline", ha="left", va="top",
            fontsize=7.2, color=INK, fontweight="bold")
    xs = [0.025, 0.225, 0.425, 0.625, 0.825]
    for (title, sub), x in zip(stages, xs):
        box(ax, x, 0.30, 0.15, 0.18, title, sub,
            title_size=7.6, subtitle_size=6.2)
    for x0, x1 in zip(xs[:-1], xs[1:]):
        arrow(ax, (x0 + 0.15, 0.39), (x1, 0.39))

    box(ax, 0.34, 0.025, 0.32, 0.145, "Evaluation only",
        "Gazebo truth + synchronized metrics\nno connection to the control path",
        title_size=7.8, subtitle_size=6.2, dashed=True)
    arrow(ax, (0.50, 0.30), (0.50, 0.17), dashed=True)
    save_vector(fig, "system_architecture.pdf")


def supervisor() -> None:
    fig, ax = plt.subplots(figsize=(7.1, 2.85))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.text(0.02, 0.965, "Visual-loss supervisor", ha="left", va="top",
            fontsize=7.2, color=INK, fontweight="bold")
    states = [
        ("1. Track", 0.02, "recent valid detection"),
        ("2. Predict", 0.27, "short EKF-only bridge"),
        ("3. Safe stop", 0.52, "zero command\nwait for full stop"),
        ("4. Search", 0.79, "zero forward speed\nbounded yaw scan"),
    ]
    for name, x, subtitle in states:
        box(ax, x, 0.58, 0.19, 0.24, name, subtitle, lw=1.1,
            title_size=8.0, subtitle_size=6.3)
    box(ax, 0.385, 0.10, 0.23, 0.24, "5. Reacquire",
        "3 consistent detections\nreset EKF, then hold 0.50 s",
        lw=1.1, title_size=8.0, subtitle_size=6.2)

    arrow(ax, (0.21, 0.70), (0.27, 0.70))
    ax.text(0.24, 0.865, "detection lost", ha="center", fontsize=6.5, color=MID)
    arrow(ax, (0.46, 0.70), (0.52, 0.70))
    ax.text(0.49, 0.865, "prediction limit", ha="center", fontsize=6.5, color=MID)
    arrow(ax, (0.71, 0.70), (0.79, 0.70))
    ax.text(0.75, 0.865, "robot stopped", ha="center", fontsize=6.5, color=MID)

    arrow(ax, (0.885, 0.58), (0.615, 0.25), rad=0.12)
    ax.text(0.74, 0.39, "target found", ha="center", fontsize=6.5, color=MID)
    arrow(ax, (0.385, 0.22), (0.115, 0.58), rad=-0.12)
    ax.text(0.245, 0.39, "hold complete", ha="center", fontsize=6.5, color=MID)

    timeout = FancyBboxPatch(
        (0.735, 0.105), 0.245, 0.145,
        boxstyle="round,pad=0.010,rounding_size=0.008",
        linewidth=0.9,
        linestyle="--",
        edgecolor=INK,
        facecolor="white",
    )
    ax.add_patch(timeout)
    ax.text(0.8575, 0.178, "18 s search limit\nlatched zero command",
            ha="center", va="center", fontsize=6.4, color=INK,
            fontweight="bold", linespacing=1.15)
    save_vector(fig, "supervisor_state_machine.pdf")


def visual_loss_recovery() -> None:
    """Plot one accepted visual-blackout event from synchronized raw rows."""
    sample_path = (
        RESULTS
        / "search_recovery_evidence"
        / "pair_visual_blackout"
        / "disturbance_1_long_occlusion_run_01_samples.csv"
    )
    with sample_path.open(encoding="utf-8", newline="") as handle:
        rows = [
            row for row in csv.DictReader(handle)
            if int(row["follower_index"]) == 1
        ]

    blackout_rows = [row for row in rows if row["event"] == "LONG_OCCLUSION"]
    if not blackout_rows:
        raise RuntimeError(f"no LONG_OCCLUSION samples in {sample_path}")
    blackout_start = float(blackout_rows[0]["elapsed_s"])
    blackout_end = float(blackout_rows[-1]["elapsed_s"])
    start_s, end_s = blackout_start - 1.0, blackout_start + 4.0
    rows = [
        row for row in rows
        if start_s <= float(row["elapsed_s"]) <= end_s
    ]

    time_s = [float(row["elapsed_s"]) - blackout_start for row in rows]
    true_error_m = [float(row["spacing_error_m"]) for row in rows]
    estimated_error_m = [
        float(row["estimated_range_m"]) - 1.50 for row in rows
    ]
    linear_mps = [float(row["linear_cmd_mps"]) for row in rows]
    angular_rps = [float(row["angular_cmd_rps"]) for row in rows]

    transitions: list[tuple[float, str]] = []
    for time, row in zip(time_s, rows):
        state = row["control_state"]
        if not transitions or state != transitions[-1][1]:
            transitions.append((time, state))
    intervals = [
        (time, transitions[index + 1][0] if index + 1 < len(transitions) else time_s[-1], state)
        for index, (time, state) in enumerate(transitions)
    ]

    fig = plt.figure(figsize=(3.45, 3.00))
    grid = fig.add_gridspec(
        3, 1,
        height_ratios=[0.16, 1.0, 1.0],
        hspace=0.12,
    )
    ax_state = fig.add_subplot(grid[0])
    ax1 = fig.add_subplot(grid[1], sharex=ax_state)
    ax2 = fig.add_subplot(grid[2], sharex=ax_state)
    state_fill = {
        "TRACK": "#FAFAFA",
        "PREDICT": "#E8E8E8",
        "SAFE_STOP": "#D4D4D4",
        "SEARCH": "#EEEEEE",
        "REACQUIRE": "#C2C2C2",
    }
    for index, (left, right, state) in enumerate(intervals, start=1):
        ax_state.axvspan(
            left, right,
            color=state_fill.get(state, "white"),
            ec="#A8A8A8",
            lw=0.5,
        )
        ax_state.text(
            (left + right) / 2.0, 0.48, str(index),
            ha="center", va="center", fontsize=5.8,
            fontweight="bold", color=INK,
        )
        if index > 1:
            for ax in (ax1, ax2):
                ax.axvline(left, color="#C8C8C8", linestyle=":", linewidth=0.55)
    ax_state.set_ylim(0.0, 1.0)
    ax_state.set_yticks([])
    ax_state.tick_params(axis="x", which="both", bottom=False, labelbottom=False)
    for spine in ax_state.spines.values():
        spine.set_visible(False)

    blackout_left = 0.0
    blackout_right = blackout_end - blackout_start
    for ax in (ax_state, ax1, ax2):
        ax.axvline(blackout_left, color=MID, linestyle="--", linewidth=0.8)
        ax.axvline(blackout_right, color=MID, linestyle="--", linewidth=0.8)
    ax_state.text(
        (blackout_left + blackout_right) / 2.0, 1.12,
        "camera blackout", ha="center", va="bottom",
        fontsize=5.5, color=MID, clip_on=False,
    )

    ax1.plot(time_s, true_error_m, color=INK, linewidth=1.25,
             label=r"truth: $r-r_d$")
    ax1.plot(time_s, estimated_error_m, color=MID, linewidth=1.1,
             linestyle="--", label=r"EKF: $\hat r-r_d$")
    ax1.axhline(0.0, color="#9B9B9B", linewidth=0.6)
    ax1.set_ylabel("range error (m)")
    ax1.grid(axis="y", color=GRID, linewidth=0.5)
    ax1.legend(
        frameon=True, facecolor="white", edgecolor="none", framealpha=0.88,
        fontsize=5.8, loc="upper left", borderpad=0.2, handlelength=1.7,
    )
    ax2.plot(time_s, linear_mps, color=INK, linewidth=1.25,
             label=r"$v$ (m/s)")
    ax2.plot(time_s, angular_rps, color=MID, linewidth=1.1,
             linestyle="--", label=r"$\omega$ (rad/s)")
    ax2.axhline(0.0, color="#9B9B9B", linewidth=0.6)
    ax2.set_ylabel("command")
    ax2.set_xlabel("time from first blackout sample (s)")
    ax2.grid(axis="y", color=GRID, linewidth=0.5)
    ax2.legend(
        frameon=True, facecolor="white", edgecolor="none", framealpha=0.88,
        fontsize=5.8, loc="upper right", ncol=2,
        borderpad=0.2, handlelength=1.7, columnspacing=0.9,
    )
    for ax in (ax1, ax2):
        ax.set_xlim(time_s[0], time_s[-1])
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
        ax.tick_params(labelsize=6.3)
    fig.subplots_adjust(top=0.91, bottom=0.15, left=0.19, right=0.98)
    save_vector(fig, "visual_loss_recovery.pdf")


def formation() -> None:
    chain = load(RESULTS / "chain_gate" / "summary.json")
    disturb = load(RESULTS / "disturbance_gate" / "summary.json")
    recovery = load(RESULTS / "search_recovery_evidence" / "aggregate_summary.json")

    nominal = [chain["chains"]["3"]["followers"][str(i)]["spacing_rmse_m_mean"] for i in (1, 2, 3)]
    combined = [disturb["groups"]["3_combined"]["followers"][str(i)]["spacing_rmse_m_mean"] for i in (1, 2, 3)]
    recovered = [recovery["groups"]["sparse_wide_leader_dropout_3f"]["mean_spacing_rmse_m"][str(i)] for i in (1, 2, 3)]
    x = list(range(3))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.1, 2.75), gridspec_kw={"width_ratios": [1.55, 1]})
    ax1.plot(x, nominal, color="#111111", linestyle="-", marker="o",
             linewidth=1.5, markersize=4.5, label="Nominal chain")
    ax1.plot(x, combined, color="#555555", linestyle="--", marker="s",
             linewidth=1.5, markersize=4.2, label="Combined disturbance")
    ax1.plot(x, recovered, color="#888888", linestyle="-.", marker="^",
             linewidth=1.5, markersize=4.5, label="Leader-dropout recovery")
    ax1.set_xticks(x, ["Follower 1", "Follower 2", "Follower 3"])
    ax1.set_ylabel("Mean spacing RMSE (m)")
    ax1.set_ylim(0, 0.15)
    ax1.grid(axis="y", color=GRID, linewidth=0.6)
    ax1.legend(frameon=False, fontsize=6.8, loc="upper left", ncol=1)
    ax1.set_title("Error along the predecessor chain", fontsize=9,
                  fontweight="bold", color=INK)

    strict = recovery["strict_evaluator_pass_count"]
    total = recovery["run_count"]
    bars = ax2.bar(
        ["Routes\ncompleted", "Strict mapped\nchecks passed"],
        [1.0, strict / total],
        color=["#D0D0D0", "#888888"],
        edgecolor=INK,
        linewidth=0.9,
        width=0.58,
    )
    ax2.set_ylim(0, 1.08)
    ax2.set_ylabel("Fraction")
    ax2.grid(axis="y", color=GRID, linewidth=0.6)
    ax2.text(0, 1.01, "10/10", ha="center", fontsize=8.5,
             fontweight="bold", color=INK)
    ax2.text(1, strict / total + 0.035, f"{strict}/{total}", ha="center",
             fontsize=8.5, fontweight="bold", color=INK)
    ax2.set_title("Bounded-search outcome", fontsize=9,
                  fontweight="bold", color=INK)
    for ax in (ax1, ax2):
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    save_vector(fig, "formation_and_recovery.pdf")


def timing() -> None:
    data = load(RESULTS / "timing_gate" / "summary.json")
    latency_keys = [
        ("camera_to_measurement", "Camera to measurement"),
        ("detector_inference", "Detector inference"),
        ("measurement_to_controller_cmd", "Measurement to command"),
        ("controller_to_actual_cmd", "Controller to applied"),
        ("control_period", "Control period"),
    ]
    worst = []
    for key, _ in latency_keys:
        worst.append(max(data["followers"][str(i)]["latency"][key]["p95_ms_worst"] for i in (1, 2, 3)))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.1, 2.65), gridspec_kw={"width_ratios": [1.6, 1]})
    names = [name for _, name in latency_keys]
    timing_colors = ["#D8D8D8", "#D8D8D8", "#D8D8D8", "#D8D8D8", "#9B9B9B"]
    ax1.barh(names[::-1], worst[::-1], color=timing_colors[::-1],
             edgecolor=INK, linewidth=0.6)
    ax1.set_xlabel("Worst p95 latency (ms)")
    ax1.set_xlim(0, 55)
    ax1.grid(axis="x", color=GRID, linewidth=0.6)
    for y, value in enumerate(worst[::-1]):
        ax1.text(value+0.8, y, f"{value:.1f}", va="center", fontsize=7.1, color=INK)
    ax1.set_title("Three-follower timing gate", fontsize=9,
                  fontweight="bold", color=INK)

    res = data["resources"]
    mem_pct = 100 * res["peak_memory_mib"] / (16 * 1024)
    vram_pct = 100 * res["peak_gpu_memory_mib"] / 4096
    rtf_pct = 100 * data["real_time_factor_min"]
    vals = [mem_pct, vram_pct, rtf_pct]
    bars = ax2.bar(["RAM", "VRAM", "min RTF"], vals,
                   color=["#D8D8D8", "#B8B8B8", "#888888"], edgecolor=INK,
                   linewidth=0.7, width=0.55)
    ax2.set_ylim(0, 110)
    ax2.set_ylabel("Percent")
    ax2.grid(axis="y", color=GRID, linewidth=0.6)
    labels = [f"{res['peak_memory_mib']/1024:.2f} GiB", f"{res['peak_gpu_memory_mib']:.0f} MiB", f"{data['real_time_factor_min']:.4f}"]
    for bar, label in zip(bars, labels):
        ax2.text(bar.get_x()+bar.get_width()/2, bar.get_height()+2, label,
                 ha="center", fontsize=7.3, fontweight="bold", color=INK)
    ax2.set_title("Target-laptop resources", fontsize=9,
                  fontweight="bold", color=INK)
    for ax in (ax1, ax2):
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    fig.subplots_adjust(wspace=0.38)
    save_vector(fig, "timing_and_resources.pdf")


def warehouse_montage() -> None:
    paths = [
        OUT / "warehouse_frames" / "01_receiving_full.png",
        OUT / "warehouse_frames" / "02_aisle_full.png",
        OUT / "warehouse_frames" / "03_turn_full.png",
        OUT / "warehouse_frames" / "04_dispatch_full.png",
    ]
    labels = ["Receiving", "Aisle transport", "Hybrid-A* turn", "Dispatch"]
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
    label_font = ImageFont.truetype(font_path, 28)
    cells = []
    for path, label in zip(paths, labels):
        image = Image.open(path).convert("RGB")
        # The report needs the simulated world, not the desktop panel or the
        # Gazebo entity tree. Live frames are captured with Gazebo full-width.
        image = image.crop((0, 150, min(1500, image.width), min(1050, image.height)))
        image = ImageOps.fit(image, (960, 540), Image.Resampling.LANCZOS,
                             centering=(0.50, 0.42))
        image = ImageEnhance.Contrast(image).enhance(1.05)
        image = ImageEnhance.Color(image).enhance(1.08)
        canvas = Image.new("RGB", (960, 596), "white")
        canvas.paste(image, (0, 0))
        draw = ImageDraw.Draw(canvas)
        draw.rectangle((0, 532, 960, 596), fill="white", outline=INK, width=2)
        draw.text((24, 548), label, fill=INK, font=label_font, stroke_width=0)
        cells.append(canvas)
    sheet = Image.new("RGB", (1920, 1192), "white")
    sheet.paste(cells[0], (0, 0))
    sheet.paste(cells[1], (960, 0))
    sheet.paste(cells[2], (0, 596))
    sheet.paste(cells[3], (960, 596))
    sheet = ImageOps.expand(sheet, border=8, fill="white")
    sheet.save(OUT / "warehouse_mission_montage.png", optimize=True)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.family": "DejaVu Serif",
        "font.size": 8,
        "axes.labelcolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "axes.edgecolor": INK,
        "pdf.fonttype": 42,
    })
    architecture()
    supervisor()
    visual_loss_recovery()
    formation()
    timing()
    warehouse_montage()
    print(f"Generated figures in {OUT}")


if __name__ == "__main__":
    main()
