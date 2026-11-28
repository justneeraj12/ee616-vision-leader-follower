# Release and Archive Checklist

This checklist prevents the final project from being lost when the local
laptop copy is eventually removed. GitHub source history alone is not a full
backup of the current workspace.

## Current publication boundary

The public repository should contain the implementation, versioned
configuration, machine-readable accepted evidence, retained failed evidence,
report and presentation sources, review PDFs, demonstration media, and
documentation. Temporary renders, caches, personal meeting material, and local
authoring scratch files remain outside the public package.

The following scientifically relevant assets are intentionally ignored by the
normal Git repository and therefore require a separate release archive before
local deletion:

- `work/ros2_ws/datasets/` -- generated YOLO datasets;
- `work/ros2_ws/models/` -- starting and trained detector checkpoints;
- `work/ros2_ws/results/yolo_training/` -- training curves, logs, and retained
  weights; and
- any later final submission source bundle or signed submission receipt.

Generated LaTeX builds, ROS build/install/log trees, caches, `tmp/`, `output/`,
and `.chart-data-*` directories are reproducible scratch data. They do not need
to be published, but they must not be deleted until the final package has been
verified.

## Before the December 2 presentation

- [x] Preserve the frozen experiment directories and checksum manifests.
- [x] Retain the November 28 report and presentation as dated artifacts.
- [x] Keep source, figures, bibliography, scripts, and preparation material.
- [ ] Confirm the presentation room or meeting link and expected audience.
- [ ] Keep a recorded simulation video available as backup.

## After presentation feedback

- [ ] Record each requested correction without rewriting experiment history.
- [ ] Apply only evidence-supported report and slide corrections.
- [ ] Recompile the report and verify the six-page limit.
- [ ] Recompile the presentation if a corrected archival copy is needed.
- [ ] Run the report claim validator, link checks, checksums, frozen-evidence
  verifier, toy tests, and ROS regression tests.
- [ ] Review the complete Git diff before the final commit.

## GitHub final release

- [ ] Commit and push the post-presentation corrections.
- [ ] Create a versioned release tag only after faculty feedback is addressed.
- [ ] Build a checksum-verifiable archive containing ignored datasets, detector
  checkpoints, and training outputs.
- [ ] Upload that archive as a release asset or place it in another approved
  long-term store.
- [ ] Download the release archive once and verify every checksum.
- [ ] Clone the repository into a temporary directory and run the documented
  source, link, and report checks from the fresh clone.

## arXiv submission

- [ ] Obtain Professor Imtiaz's approval of the final manuscript.
- [ ] Confirm the title, author order, abstract, categories, comments, license,
  and repository URL.
- [ ] Compile the exact arXiv source bundle in a clean environment.
- [ ] Upload only after Neeraj explicitly approves the upload.
- [ ] Preserve the arXiv submission identifier, source archive, compiled PDF,
  and confirmation receipt.

## Safe local deletion gate

Do not delete the project workspace until all conditions below are true:

- [ ] GitHub contains the final commit and release tag.
- [ ] The ignored scientific assets exist in a verified remote archive.
- [ ] The final report exists on arXiv or another approved submission system.
- [ ] A fresh clone and downloaded archive reproduce the expected file
  manifests.
- [ ] A second independent backup exists outside the laptop.
- [ ] Neeraj explicitly approves deletion after reviewing the archive report.

When deletion is eventually approved, use a recoverable method where possible.
No project file should be removed merely because it is generated or ignored.
