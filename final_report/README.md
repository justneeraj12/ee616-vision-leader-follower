# EE 616 Final Report Package

This folder contains the complete editable report history: the report-stage
material approved on November 15, 2026, the simpler-language and figure
revision prepared on November 22, 2026, and the faculty-requested authorship,
reference, and reproducibility revision prepared on November 28, 2026.
It is intentionally separate from the older `work/ieee_simple_report/` draft.
The older draft and every unrelated uncommitted file remain unchanged.

## Main files

- `main.tex` - current six-page IEEE conference-paper source.
- `references.bib` - literature and software citations used by the draft.
- `figures/` - generated publication figures and full-width live Gazebo frames.
- `scripts/generate_figures.py` - reproducible figure generator that reads the
  repository's accepted JSON evidence.
- `SOURCE_AND_CLAIM_MATRIX.md` - traceability for important claims and numbers.
- `ARXIV_READINESS.md` - technical and approval checks for a later upload.
- `../deliverables/Neeraj_Kanchani_EE616_Final_Report_Revision_2026-11-28.pdf`
  - current dated review PDF.

## Build

From the repository root with TeX Live and `latexmk` available:

```bash
python3 final_report/scripts/generate_figures.py
python3 final_report/scripts/validate_report_claims.py
latexmk -pdf -bibtex -interaction=nonstopmode -halt-on-error \
  -cd -outdir=build final_report/main.tex
```

The compiled PDF is `build/main.pdf`. The verified November 28 revision is six
IEEE conference pages.

## Authorship rule

Neeraj must retain only statements, equations, figures, and numerical values he
can explain. Professor Imtiaz should review the post-presentation manuscript
before any arXiv upload. The current dated PDF remains preserved even when a
later revision is prepared.

Superseded PDF exports and personal drafting/review worksheets are retained in
the local workspace but are not required by the public technical package.

## Evidence boundary

The report presents ROS 2 and Gazebo simulation evidence. It does not claim a
physical-robot demonstration, measured warehouse or airport throughput,
person-safety validation, industrial certification, or production readiness.
