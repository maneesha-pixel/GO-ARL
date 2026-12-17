# GO-ARL manuscript: code and data used for the KBS revision

This package holds the code and data used to prepare the revised manuscript and figures
(December 2026). It does NOT contain the original GO-ARL experiment code.

## What is NOT here (must come from the first author)
- `go_arl_final_v3.py`: the simulator, Q-learning agents, baselines, graph analytics and
  statistical tests that produced every number in Tables 3-11.
- The 40-course Data Science catalogue, competency keyword lists and prerequisite edges.
- The raw CourseQuest/OpenAlex API responses (60 records).
These were not supplied with the manuscript and are not in the co-author's Google Drive.

## What is here
- `data/*.csv`: every result table from the manuscript, transcribed as reported
  (results only, not raw experimental data).
- `code/make_figures.py`: plots Figs. 1-7 from those reported values (Matplotlib).
  Run: `python make_figures.py` (writes PNGs to ./figs).
- `code/number_references.py`: converts [@key] citations to KBS numbered style and
  appends the reference list. Run: `python number_references.py manuscript.md out.md`.
- `code/make_word_styles.py`, `code/postprocess_docx.py`: build the Word file:
  `pandoc --print-default-data-file reference.docx > ref.docx`, then
  `python make_word_styles.py`, then
  `pandoc out.md -o out_raw.docx --reference-doc=ref.docx`, then
  `python postprocess_docx.py`.
- The Markdown source of the manuscript is kept private until publication; `number_references.py`
  and the Word-build scripts expect it as `manuscript.md`.

Requirements: Python 3.10+, matplotlib, python-docx, pandoc 3.x.

## Public datasets (Section 6.1; not used for any reported result)
- OULAD: https://analyse.kmi.open.ac.uk/open_dataset
- MOOCCubeX: https://github.com/THU-KEG/MOOCCubeX
- EdNet: https://github.com/riiid/ednet
- Junyi Academy (2019): https://www.kaggle.com/datasets/junyiacademy/learning-activity-public-dataset-by-junyi-academy
- ASSISTments: https://sites.google.com/site/assistmentsdata/
