# Analysing foreign information manipulation and interference (FIMI) and disinformation with MISP

[arXiv:2612.44631](https://arxiv.org/abs/2612.44631) · [LaTeX source](main.tex) · [Cite this paper](#cite-this-paper)

*Preprint intended for presentation at FIRST CON 2027.*

**Alexandre Dulaunoy** and **Cédric Bonhomme** · CIRCL, Luxembourg

© 2026 Alexandre Dulaunoy and Cédric Bonhomme. The manuscript, its original figures and the worked examples are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE) for the legal text. The licence does not alter the rights attached to cited third-party material.

MISP is an open-source platform for collecting, analysing and sharing threat intelligence. An analyst starts with an **Event**, a case file. The MISP standard describes how to exchange it in JSON. A partner can use stable identifiers to follow a correction back to the original assessment and the evidence it cites.

The paper shows how MISP 3.0.2 and its data libraries support a complete workflow for foreign information manipulation and interference (FIMI) and disinformation analysis. In the fictional Lydora case, two outlets reproduce one archived notice. The desk can document that shared origin, retain a reviewer's dissent, track unfinished work locally and hand the corrected assessment to an authorised recipient.

**New to MISP?** Start with section 2 for a record from the case in JSON. Table 5 in section 10 connects seven questions from collection through handover to the relevant MISP features. The Mueller and [Rokh Solis](#explore-rokh-solis) exercises use public reports. Section 9 explains why the tested STIX conversion loses links that MISP 3.0.2 preserves in native Event JSON.

## Check the installation before reproducing the examples

[MISP 3.0.2](https://github.com/MISP/MISP/releases/tag/v3.0.2) includes Event Review and exports Analyst Data attached to other Analyst Data. To use Review, apply the database migration that creates the `reviews` table and enable `MISP.event_evidence_review` in Server Settings. It defaults to off. The setting controls the tab. Event JSON export works independently.

**If Review is missing**, check the installed revision as well as the setting. On 24 December 2026 the tag resolved to [`v3.0.2` at `316ebb14`](https://github.com/MISP/MISP/tree/316ebb14cc6af5c1dff134f94196f765f4d83c21). An earlier copy of the tag at [`3d47489`](https://github.com/MISP/MISP/tree/3d474892e77037c234e23d0b4bd9afac4cbd884a) also displayed 3.0.2 but lacked the tab. Its Lydora export included two reverse references on Attributes and omitted the link to the earlier Note. Update that installation before repeating the test.

**Test provenance.** The current tag and [`728a392`](https://github.com/MISP/MISP/tree/728a39298af766321467636aa48a60ff29471158), used for the live checks and all screenshots on 23 December, share Git tree `747a2f28aef3f54e2e673deb2b1bb183a809db80`. This covers all tracked files and pinned submodule revisions. To verify the match in a MISP clone containing both commits, run `git diff --exit-code 728a392 316ebb14`.

The release pins the following libraries under `app/files`. Administrators can update them independently. Load the bundled definitions into the instance before selecting them in the interface.

| Library | Pinned revision | Coverage of these exercises |
| --- | --- | --- |
| Objects | [0dd6849](https://github.com/MISP/misp-objects/tree/0dd684906e9c2a06abd6339f0d068e60fb3c65d1/objects) | Includes `evidence-use`, `collection-scope`, `investigative-statement` and `investigative-finding`. |
| Taxonomies | [034ff41](https://github.com/MISP/misp-taxonomies/tree/034ff4145e209a073e24035edbd8f8ad78322518) | Includes `fimi-evidence`, `fimi-exposure` and `investigative-assessment`. |
| Galaxy | [5b0c8b8](https://github.com/MISP/misp-galaxy/tree/5b0c8b8b546c12076e38c988ef0dddb84fd5031f/clusters) | Includes the `fimi-ims` catalogue with Rokh Solis. |
| Event templates | [9ed997a](https://github.com/MISP/misp-event-templates/tree/9ed997a05d2db71c93c2c37f832e2859eb1c5f8d/templates) | Load the [FIMI incident review form](https://github.com/MISP/misp-event-templates/blob/6840e147b2f912d1179e68740a06a7553772d5cb/templates/fimi-incident-review/definition.json) separately or use its prompts in an Event Report. |

The Galaxy entries, intake form and exposure taxonomy are optional for the public-report Events. The [catalogue updater](https://github.com/MISP/MISP/blob/316ebb14cc6af5c1dff134f94196f765f4d83c21/app/Model/Taxonomy.php#L63-L73) skips taxonomies restricted to Attributes. We tested exact searches for imported tags. Availability in a menu is a separate check.

## Follow the Lydora correction

In the [synthetic Event](https://github.com/MISP/misp-book/blob/1764dfc99cd5f7fb1c9e65badf1b210061a645d7/disinformation/examples/lydora-analyst-data.json), the analyst records a correction using standard MISP Analyst Data. Check the recipient’s copy against Figure 1.

1. Find the initial Note (N1). The Opinion of 15 belongs to N1.
2. Find the correction (N2). It has a `supersedes` Relationship to N1 and two `supported-by` Relationships to the archived extract (C1) and the joint desk’s confirmation (R3).
3. Compare each link’s UUID, direction, verb and typed endpoints. A count of three alone can hide a change of source.

Request Analyst Data with `includeAnalystData` when using `/events/restSearch`. In the live check, MISP returned both Notes, the Opinion on N1 and the three outgoing Relationships from N2. [MISP #11440](https://github.com/MISP/MISP/pull/11440) also reports a two-instance test that recovered all six records after reimport. A Relationship can refer to a target outside the export. Resolve both endpoints in the recipient’s copy and flag missing evidence. The [Table 4 experiment](#reproduce-table-4) tests PyMISP and STIX separately without a MISP server.

### Review work within your organisation

Open the [Review tab](screenshots/review.md) on the Event. A user with permission to add records can mark a visible record reviewed. A read-only colleague in the same organisation can follow the discussion and see the shared counts.

In Lydora, select **All** in the **Note** row. Open N1 and read the Opinion, then choose **Mark as reviewed**. The tab advances to N2. Follow **Earlier versions** to see why the first assessment was disputed. The mark records that your organisation examined N1 on this instance. It conveys no agreement and stays out of exports and synchronisation.

[![Review tab showing one reviewed Note and one pending correction, with two sources and the earlier assessment](screenshots/review-lydora-panel.png)](screenshots/review.md)

The [screenshot walkthrough](screenshots/review.md) also covers Object fields, changed records and a reproducible 1,100-Attribute pagination check.

## Explore the Mueller report examples

### Volume I and the distinction between interference and coordination

[Download the MISP Event](examples/mueller-ira.json) for section 7. It illustrates how to record the conclusions of an investigation and an analyst’s interpretation separately. The source is the [US Special Counsel’s report, Volume I](https://www.justice.gov/archives/sco/file/1373816/dl?inline=). The Event contains paraphrases from the public record. The original message was not independently obtained.

Use an isolated training instance with the [object templates](https://github.com/MISP/misp-objects/tree/0dd684906e9c2a06abd6339f0d068e60fb3c65d1/objects) and [taxonomies](https://github.com/MISP/misp-taxonomies/tree/034ff4145e209a073e24035edbd8f8ad78322518) used in the paper. Import the JSON as an unpublished, organisation-only Event. All 22 Attributes have IDS use and correlation disabled.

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

### Live results on 23 December 2026

[Open the screenshot walkthrough](screenshots/README.md) to see all four Objects in each exercise.

![The MISP Objects tab showing the three outgoing citations from the reviewing analyst’s judgment](screenshots/citations.png)

We loaded the bundled Object templates and imported both unpublished Events with `POST /events/add`. A read-only account in the same organisation retrieved each Event through `GET /events/view/{uuid}` and `POST /events/restSearch` with JSON output and an Event ID filter. The [Objects screenshots](screenshots/README.md) show how the judgment cites the statement and findings. The [Review screenshots](screenshots/review.md) show the status of the finding and its fields.

| Event | Objects | Attributes including Object fields | Directed Object References | Tags on Attributes |
| --- | ---: | ---: | ---: | ---: |
| Volume I | 4 | 22 | 3 | 4 |
| Volume II | 4 | 18 | 5 | 1 |

All 40 Attributes had IDS use and correlation disabled. Searches through `POST /attributes/restSearch`, scoped to each Event with the full conclusion tag, returned only F1 for `established`, F2 for `not-established` and F3 for `no-determination`. Neither Event returned a match for `refuted`. Searching the title or matching a substring of the conclusion would be a different test.

The source files use `object_uuid` for the originating Object. The server returned `source_uuid`. The checker requires either spelling to identify the enclosing Object and rejects inconsistent sources. The test covers local retrieval within one organisation.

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

The [Rokh Solis cluster](https://github.com/MISP/misp-galaxy/blob/5b0c8b8b546c12076e38c988ef0dddb84fd5031f/clusters/fimi-ims.json) in `fimi-ims` has UUID `84f84a89-c7a5-4905-8cee-f0b428d67441`. Where available, attach it to the Event to index the set. The mappings cover [organisation impersonation on pp. 7–8](https://www.sgdsn.gouv.fr/files/files/viginum/SGDSN_VIGINUM_Technical-Report_Rokh-Solis.pdf#page=9) and inauthentic commenting on p. 9. The example works without the cluster and omits account identifiers, campaign domains and personal allegations.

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

The PyMISP round trip and read-only retrievals on the same instance matched eight Objects, 40 Attributes, ten directed references and the five tags on F4, J3 and J4. All Attributes have IDS use and correlation disabled. The same read-only account used for the Mueller examples found only F4 for `established` and no matches for `not-established`, `no-determination` or `refuted`.

To repeat the server check, use the MISP 3.0.2 revision listed above. Import the file as an unpublished, organisation-only Event on a private training instance. Before any local enrichment, compare a single JSON export with `python3 experiments/compare_event.py examples/rokh-solis.json /path/to/rokh-solis-export.json`.

## Build the paper

Use pdfLaTeX with a full TeX Live installation and latexmk. The manuscript uses three local PNG screenshots in Figure 3 and a live Review tab capture in Figure 5. All other figures, tables and references are in the LaTeX source. No shell escape or external bibliography processor is needed.

~~~sh
make pdf
make arxiv
~~~

The outputs are `build/main.pdf` and `build/fimi-misp-arxiv.tar.gz`. The archive includes `main.tex` and the four required PNG files under `screenshots/`. After extraction in a clean directory, two passes of `pdflatex main.tex` rebuild the paper.

## Reproduce Table 4

Use Python 3.12, Git, curl and a POSIX shell. Run from the repository root in an isolated environment. The script downloads the synthetic fixture and checks out the merged [PyMISP source fix](https://github.com/MISP/PyMISP/pull/1533) from GitHub. It runs each client with the same released converter in separate Python processes, leaves the working files in a temporary directory and compares each JSON report with [the recorded results](experiments/results).

~~~sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install pymisp==3.0.0 misp-stix==2026.12.10 stix2==3.0.2
make check
~~~

| Output | PyMISP | misp-stix |
| --- | --- | --- |
| baseline | 3.0.0 | 2026.12.10 |
| client | [19175a0](https://github.com/MISP/PyMISP/commit/19175a081a4672c256d5b44afac301d4377d5ba6) | 2026.12.10 |

The client run selects the merged PyMISP revision via `PYTHONPATH`. For offline use, run `python experiments/check.py PATH_TO_FIXTURE` in the desired environment with [this exact MISP Book fixture](https://github.com/MISP/misp-book/blob/1764dfc99cd5f7fb1c9e65badf1b210061a645d7/disinformation/examples/lydora-analyst-data.json). The script checks its SHA-256 digest.

The reports compare link UUIDs, both typed endpoints and verbs. They also check the Event UUID, the Notes and their subjects, the two source Attributes and the Opinion with its score, comment and target. The text Attribute warning is expected.

- PyMISP 3.0.0 returned three links originating on the Event. With the merged client, all three originated on N2. Both clients preserved the Opinion on N1 when used alone.
- Both STIX paths returned zero links and moved the Opinion to the Event. A successful `make check` means the measurements match the saved results, including these losses.

The [historical outputs](experiments/results/historical) and [original reproduction instructions](https://github.com/adulau/fimi-misp-paper/blob/fc200b67f8ca856d6229a03affda9c52de4df409/README.md#reproduce-table-4) preserve the earlier converter experiment. The current paper and `make check` use the released converter only.

## Cite this paper

Alexandre Dulaunoy and Cédric Bonhomme (2026). *Analysing foreign information manipulation and interference (FIMI) and disinformation with MISP*. [arXiv:2612.44631](https://arxiv.org/abs/2612.44631).

```bibtex
@misc{dulaunoy2026fimi,
  author        = {Dulaunoy, Alexandre and Bonhomme, Cédric},
  title         = {Analysing foreign information manipulation and interference ({FIMI}) and disinformation with {MISP}},
  year          = {2026},
  eprint        = {2612.44631},
  archivePrefix = {arXiv},
  url           = {https://arxiv.org/abs/2612.44631}
}
```
