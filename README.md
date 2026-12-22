# Analysing foreign information manipulation and interference (FIMI) and disinformation with MISP

**Alexandre Dulaunoy** · CIRCL, Luxembourg

© 2026 Alexandre Dulaunoy. The manuscript, its original figures and the worked example are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE) for the legal text. The licence does not alter the rights attached to cited third-party material.

This preprint follows the fictional Lydora water notice from a duty desk's first assessment through correction and handover. The paper maps EEAS questions to MISP records and tests whether another reader can identify the evidence for the correction and the subject of a reviewer's dissent.

The [manuscript](main.tex) distinguishes library definitions, deployed features and open changes as of 22 December 2026. Its software experiment uses public synthetic data. No MISP instance or private material is needed.

## Explore the Mueller report example

[Download the MISP Event](examples/mueller-ira.json) for section 7. It illustrates how to record the conclusions of an investigation and an analyst’s interpretation separately. The source is the [US Special Counsel’s report, Volume I](https://www.justice.gov/archives/sco/file/1373816/dl?inline=). The Event contains paraphrases from the public record. The original message was not independently obtained.

Use an isolated training instance with the [object templates](https://github.com/MISP/misp-objects/tree/bd6d629db3c6a86ebadee91e6d00a228e7400579/objects) and [taxonomies](https://github.com/MISP/misp-taxonomies/tree/a7bf948a5cf631e1740505f63210412de80d4d64) used in the paper. Import the JSON as an unpublished, organisation-only Event. All 22 Attributes have IDS use and correlation disabled.

| Record | Object | Where to check the interpretation |
| --- | --- | --- |
| S1 | `investigative-statement` | [Page 34, footnote 105](https://www.justice.gov/archives/sco/file/1373816/dl?inline=#page=42) identifies the correspondence about publicity for the Miami rally. The statement carries no conclusion tag. |
| F1 | `investigative-finding` | [Page 35](https://www.justice.gov/archives/sco/file/1373816/dl?inline=#page=43) reports interference through the IRA social media campaign. Its finding carries `investigative-assessment:conclusion="established"`. |
| F2 | `investigative-finding` | [Page 2](https://www.justice.gov/archives/sco/file/1373816/dl?inline=#page=10) explains the agreement required for coordination and the Office’s conclusion. Its finding carries `investigative-assessment:conclusion="not-established"`. |
| J1 | `intelligence-judgment` | The reviewing analyst considers the message alone. The judgment carries `fimi-evidence:scope="incident"` and `fimi-evidence:claim-type="coordination"`. |

Follow J1’s three `cites` Object References. All three lead to material in the same report. Filtering individual finding Attributes for the exact `established` tag should return only F1. The Mueller exercise is separate from the synthetic Lydora exchange experiment.

## Build the paper

Use pdfLaTeX with a full TeX Live installation and latexmk. The manuscript contains its figure, tables and references. No shell escape, external images or bibliography processor are needed.

~~~sh
make pdf
make arxiv
~~~

The outputs are `build/main.pdf` and `build/fimi-misp-arxiv.tar.gz`. The archive contains only `main.tex`. Two passes of `pdflatex main.tex` also work in a clean directory.

## Reproduce Table 4

Use Python 3.12, Git, curl and a POSIX shell. Run from the repository root in an isolated environment. The script downloads the synthetic fixture and checks out two pinned source revisions from GitHub. It imports the indicated client and converter code in separate Python processes, leaves the working files in a temporary directory and compares each JSON report with [the recorded results](experiments/results).

~~~sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install pymisp==3.0.0 misp-stix==2026.12.10 stix2==3.0.2
make check
~~~

| Output | PyMISP | misp-stix |
| --- | --- | --- |
| baseline | 3.0.0 | 2026.12.10 |
| client | [5ec0d3b](https://github.com/MISP/PyMISP/commit/5ec0d3bf6e63ac433b159b38f0a2fddf55a85727) | 2026.12.10 |
| converter | 3.0.0 | [5938591](https://github.com/MISP/misp-stix/commit/5938591d4fc53a0da3bab019ba36b370d92888fa) |
| both | 5ec0d3b | 5938591 |

The source checkouts take precedence over the installed packages via `PYTHONPATH`. Version strings alone cannot identify these revisions. For offline use, run `python experiments/check.py PATH_TO_FIXTURE` in the desired environment with [this exact MISP Book fixture](https://github.com/MISP/misp-book/blob/1764dfc99cd5f7fb1c9e65badf1b210061a645d7/disinformation/examples/lydora-analyst-data.json). The script checks its SHA-256 digest.

The reports compare link UUIDs, both typed endpoints and verbs. They also check the Event UUID, the Notes and their subjects, the two source Attributes and the Opinion with its score, comment and target. The text Attribute warning is expected. Matching the saved baseline reproduces a known loss of information. To assess a new build, inspect the individual checks and compare them with the intended graph in Figure 1. Server integration results in section 9 come from the cited MISP reports and are outside this script.

## Before arXiv submission

Confirm the final metadata and disclosures, select CC BY 4.0 in the arXiv submission form, recheck the implementation status snapshot and rebuild the archive. This repository does not submit to arXiv.
