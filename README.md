# Analysing foreign information manipulation and interference (FIMI) and disinformation with MISP

**Alexandre Dulaunoy** · CIRCL, Luxembourg

© 2026 Alexandre Dulaunoy. The manuscript, its original figures and the worked examples are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE) for the legal text. The licence does not alter the rights attached to cited third-party material.

This preprint follows the fictional Lydora water notice from a duty desk's first assessment through correction and handover. The paper maps EEAS questions to MISP records and tests whether another reader can identify the evidence for the correction and the subject of a reviewer's dissent.

The [manuscript](main.tex) distinguishes library definitions, deployed features and open changes as of 22 December 2026. The Lydora exchange experiment uses synthetic data and runs without a MISP server. The Mueller and [Rokh Solis](#explore-rokh-solis) exercises use public report passages and can be imported into a private training instance.

## Explore the Mueller report examples

### Volume I and the distinction between interference and coordination

[Download the MISP Event](examples/mueller-ira.json) for section 7. It illustrates how to record the conclusions of an investigation and an analyst’s interpretation separately. The source is the [US Special Counsel’s report, Volume I](https://www.justice.gov/archives/sco/file/1373816/dl?inline=). The Event contains paraphrases from the public record. The original message was not independently obtained.

Use an isolated training instance with the [object templates](https://github.com/MISP/misp-objects/tree/bd6d629db3c6a86ebadee91e6d00a228e7400579/objects) and [taxonomies](https://github.com/MISP/misp-taxonomies/tree/a7bf948a5cf631e1740505f63210412de80d4d64) used in the paper. Import the JSON as an unpublished, organisation-only Event. All 22 Attributes have IDS use and correlation disabled.

| Record | Object | Where to check the interpretation |
| --- | --- | --- |
| S1 | `investigative-statement` | [Page 34, footnote 105](https://www.justice.gov/archives/sco/file/1373816/dl?inline=#page=42) identifies the correspondence about publicity for the Miami rally. The statement carries no conclusion tag. |
| F1 | `investigative-finding` | [Page 35](https://www.justice.gov/archives/sco/file/1373816/dl?inline=#page=43) reports interference through the IRA social media campaign. Its finding carries `investigative-assessment:conclusion="established"`. |
| F2 | `investigative-finding` | [Page 2](https://www.justice.gov/archives/sco/file/1373816/dl?inline=#page=10) explains the agreement required for coordination and the Office’s conclusion. Its finding carries `investigative-assessment:conclusion="not-established"`. |
| J1 | `intelligence-judgment` | The reviewing analyst considers the message alone. The judgment carries `fimi-evidence:scope="incident"` and `fimi-evidence:claim-type="coordination"`. |

Follow J1’s three `cites` Object References. All three lead to material in the same report. Filtering individual finding Attributes for the exact `established` tag should return only F1. The Mueller exercise is separate from the synthetic Lydora exchange experiment.

### Volume II and an undecided question

[Download the second training Event](examples/mueller-volume-ii.json). In [Volume II, pp. 1–2](https://www.justice.gov/archives/sco/file/1373816/dl?inline=#page=213), the Office explains why it declined to make a traditional prosecutorial judgment about the President’s conduct. The [conclusion on p. 182](https://www.justice.gov/archives/sco/file/1373816/dl?inline=#page=394) draws no ultimate conclusion and expressly declines to exonerate him. This Event records how the Office reported that decision in March 2019. It makes no independent legal finding.

1. Open the investigative finding (F3). Its `finding` Attribute carries `investigative-assessment:conclusion="no-determination"`. Compare F2 in the first Event, where the Office applied its agreement test and did not establish coordination.
2. Open the intelligence judgment (J2). It asks whether a summary can fairly describe the report as exoneration. Follow its `cites` reference to F3.
3. Inspect the two `evidence-use` Objects. Each `describes` J2 and `references` a passage recorded as a text Attribute. The introduction supplies context and the conclusion directly supports the reading. Both uses mark `shared-origin`. Counting two links as independent corroboration would double-count the report.

### Live results on 22 December 2026

[Open the screenshot walkthrough](screenshots/README.md) to see all four Objects in each exercise.

![The MISP Objects tab showing the three outgoing citations from the reviewing analyst’s judgment](screenshots/citations.png)

A site administrator imported the two files through `POST /events/add` on an isolated [MISP 3.0.1 development snapshot](https://github.com/MISP/MISP/tree/180fb7beb8811fe1b79a8db3b749197e2832c5c9) with PHP 8.4.29, MariaDB 11.4.14 and Redis 7.4.12. We loaded the object and taxonomy library revisions linked above. A separate Read Only account in the same organisation retrieved each Event through `GET /events/view/{uuid}` and `POST /events/restSearch` with JSON output and an Event ID filter. The checked fields matched both responses.

| Event | Objects | Attributes including Object fields | Directed Object References | Tags on Attributes |
| --- | ---: | ---: | ---: | ---: |
| Volume I | 4 | 22 | 3 | 4 |
| Volume II | 4 | 18 | 5 | 1 |

All 40 Attributes had IDS use and correlation disabled. Searches through `POST /attributes/restSearch`, scoped to each Event with the full conclusion tag, returned only F1 for `established`, F2 for `not-established` and F3 for `no-determination`. Neither Event returned a match for `refuted`. Searching the title or matching a substring of the conclusion would be a different test.

Two implementation details matter for reproduction.

- The source files use `object_uuid` for the originating Object. The server returned `source_uuid`. The checker requires either spelling to identify the enclosing Object and rejects inconsistent sources.
- The catalogue update on this build skipped the Attribute-only namespaces, although tags imported with the Events were visible and searchable. See [MISP #11441](https://github.com/MISP/MISP/pull/11441). The test covers local retrieval of imported records. It makes no claim about tag discovery on other builds or synchronisation across organisations.

### Check a local import

Import each Event once on a private training instance. As a read-only user in the same organisation, open each Event and export it separately in MISP JSON with Objects, Object References and Attribute tags included. Compare the downloaded files locally with Python 3.

~~~sh
python3 experiments/compare_event.py examples/mueller-ira.json /path/to/volume-i-export.json
python3 experiments/compare_event.py examples/mueller-volume-ii.json /path/to/volume-ii-export.json
~~~

The checker accepts a single Event from the JSON view or an Events REST search. It compares identifiers, Event title, date, distribution and publication, object templates, Attribute parents, relations, types, values, tags and IDS and correlation flags, and directed references. Local database IDs and row order may differ. It does not check every metadata field or other MISP formats.

## Explore Rokh Solis

[Download the training Event](examples/rokh-solis.json) for section 8 and Figure 4. The source is [VIGINUM’s June 2026 technical report](https://www.sgdsn.gouv.fr/files/files/viginum/SGDSN_VIGINUM_Technical-Report_Rokh-Solis.pdf). Page numbers below refer to the printed pages. The links account for the two front pages of the PDF. The Event date records the exercise date. The finding records the source month separately.

### Read the same count against two questions

1. Start with the [comment analysis on p. 9](https://www.sgdsn.gouv.fr/files/files/viginum/SGDSN_VIGINUM_Technical-Report_Rokh-Solis.pdf#page=11). The collection scope covers three Facebook pages, excluding the two targeting the Roubaix candidate. Of 138 accounts posting 338 comments, 48 commented on at least two pages and three of the 48 on all three. Check the partition by adding 90 accounts on exactly one page, 45 on exactly two and three on all three.
2. Find the text Attribute containing “338 comments”. Two `evidence-use` Objects reference that same UUID. Follow their `describes` links to the two judgments. Each use records `access=original` for the full published report. The reviewing analyst did not acquire the underlying posts. All four uses have `shared-origin`.
3. For J3, search for `fimi-evidence:claim-type="coordination"`. The overlap contributes `support` alongside the timing of comments. Nine of 18 visible comments on one video appeared in the same minute. The video has its own denominator. The report does not identify the intersection between those authors and the 48.
4. For J4, search for `fimi-evidence:claim-type="effect"`. The same overlap supplies `context`. [Page 28](https://www.sgdsn.gouv.fr/files/files/viginum/SGDSN_VIGINUM_Technical-Report_Rokh-Solis.pdf#page=30) reports very limited visibility. Neither passage tells us how anyone voted.
5. Follow J4’s `cites` link to F4. The `established` conclusion applies only to VIGINUM’s assessment of foreign digital interference. [Page 1](https://www.sgdsn.gouv.fr/files/files/viginum/SGDSN_VIGINUM_Technical-Report_Rokh-Solis.pdf#page=3) discusses leads and the outstanding questions about the operators.

The [proposed Rokh Solis cluster](https://github.com/MISP/misp-galaxy/pull/1377) in `fimi-ims` has UUID `84f84a89-c7a5-4905-8cee-f0b428d67441`. Where available, attach it to the Event to index the set. The mappings cover [organisation impersonation on pp. 7–8](https://www.sgdsn.gouv.fr/files/files/viginum/SGDSN_VIGINUM_Technical-Report_Rokh-Solis.pdf#page=9) and inauthentic commenting on p. 9. The example works without the cluster and omits account identifiers, campaign domains and personal allegations.

### Check the example offline

Use PyMISP 3.0.0 in the environment described below. From the repository root, run the following without a server or API key.

~~~sh
python - <<'PY'
import json
from copy import deepcopy
from pathlib import Path
from pymisp import MISPEvent
from experiments.compare_event import compare, event

source = event(Path("examples/rokh-solis.json"))
loaded = MISPEvent(strict_validation=True)
loaded.from_dict(**deepcopy(source))
compare(source, json.loads(loaded.to_json()))
PY
~~~

The local comparison matched eight Objects, 40 Attributes, ten directed references and the five tags on F4, J3 and J4. All Attributes have IDS use and correlation disabled. This case was tested with PyMISP only. The live results above apply to the Mueller Events.

For an optional server check, use the same object and taxonomy revisions as the Mueller examples. Import the file as an unpublished, organisation-only Event on a private training instance. Before any local enrichment, compare a single JSON export with `python3 experiments/compare_event.py examples/rokh-solis.json /path/to/rokh-solis-export.json`.

## Build the paper

Use pdfLaTeX with a full TeX Live installation and latexmk. The manuscript uses three local PNG screenshots in Figure 3. All other figures, tables and references are in the LaTeX source. No shell escape or external bibliography processor is needed.

~~~sh
make pdf
make arxiv
~~~

The outputs are `build/main.pdf` and `build/fimi-misp-arxiv.tar.gz`. The archive includes `main.tex` and the three required PNG files under `screenshots/`. After extraction in a clean directory, two passes of `pdflatex main.tex` rebuild the paper.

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

The reports compare link UUIDs, both typed endpoints and verbs. They also check the Event UUID, the Notes and their subjects, the two source Attributes and the Opinion with its score, comment and target. The text Attribute warning is expected. Matching the saved baseline reproduces a known loss of information. To assess a new build, inspect the individual checks and compare them with the intended graph in Figure 1. Server integration results in section 10 come from the cited MISP reports and are outside this script.

## Before arXiv submission

Confirm the final metadata and disclosures, select CC BY 4.0 in the arXiv submission form, recheck the implementation status snapshot and rebuild the archive. This repository does not submit to arXiv.
