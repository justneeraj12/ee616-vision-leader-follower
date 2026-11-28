# EE 616 Final Presentation

This folder contains the editable LaTeX sources for the 15-minute final
presentation and its technical preparation guide.

- `main.tex`: 4:3 Beamer presentation in the supplied EE 502 reference style.
  Slides 1--15 form the 15-minute talk and slide 16 opens the five-minute Q&A.
- `prep_guide.tex`: speaking notes, technical explanations, questions, and evidence map.

Both documents use the final report and retained repository evidence as their
claim boundary. Build artifacts belong under `build/` and dated delivery PDFs
belong under `deliverables/`.

The planned format is a 15-minute talk followed by approximately five minutes
of questions. No live simulation is required by the current plan. The recorded
Gazebo videos remain available as backup evidence.

Current dated deliverables:

- `deliverables/Neeraj_Kanchani_EE616_Final_Presentation_2026-11-28.pdf`
- `deliverables/Neeraj_Kanchani_EE616_Presentation_Prep_2026-11-28.pdf`

Their hashes are recorded in `SHA256SUMS`.

Build from the repository root with TeX Live and `latexmk` available:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  -cd -outdir=build/slides final_presentation/main.tex

latexmk -pdf -interaction=nonstopmode -halt-on-error \
  -cd -outdir=build/prep final_presentation/prep_guide.tex
```
