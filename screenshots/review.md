# Reviewing a correction in MISP

The Review tab answers a local question. Which records has someone in our organisation examined on this instance? The supporting evidence, dissent and revisions have their own records in Analyst Data.

We repeated the exercises on 23 December 2026 using [MISP `develop` at 9a035b0](https://github.com/MISP/MISP/commit/9a035b047629b90918fffee7c63a20b1a791abb8), PHP 8.4.29, MariaDB 11.4.14 and Redis 7.4.12. Use the commit to reproduce these results. The [version file](https://github.com/MISP/MISP/blob/9a035b047629b90918fffee7c63a20b1a791abb8/VERSION.json) reports 3.0.2, but the [commit behind the v3.0.2 tag when we tested](https://github.com/MISP/MISP/tree/4fc693ef8be11e55b1b1023aafeb7c6efcfe5717) lacked the Review tab.

The [original work](https://github.com/MISP/MISP/commit/b0a64e82c920bbb5b87d299998dd11dbbbd5c71f) from [MISP #11436](https://github.com/MISP/MISP/pull/11436) reached `develop` through a [follow-up branch](https://github.com/MISP/MISP/commit/f8f7c25b4d6bdbef784cc06273c7c17f4b4a94e3). The [follow-up change](https://github.com/MISP/MISP/commit/14ef123a765868e40baaa2a2041e920eae7b6808) introduced explicit review marks per organisation and SQL pagination.

The Chromium screenshots show local training accounts and an example organisation.

Apply the database migrations and enable `MISP.event_evidence_review` in Server Settings on a private training instance. Marking requires permission to add records and access to the target. An administrator using **View as** sees the selected user's organisation in read-only mode. The [implementation notes](https://github.com/MISP/MISP/blob/9a035b047629b90918fffee7c63a20b1a791abb8/docs/dev/event-evidence-review.md) describe the storage and permission checks.

## One correction, two decisions

Import the [Lydora Event](https://github.com/MISP/misp-book/blob/1764dfc99cd5f7fb1c9e65badf1b210061a645d7/disinformation/examples/lydora-analyst-data.json) in a fresh instance. Open **Review**. All five rows start pending, comprising the Event, two standalone Attributes and two direct Notes. The Opinion and three Relationships appear in the discussion. They do not add queue rows or mark their subjects reviewed.

Select **All** on the Note row and open the first assessment, N1. Check what the Opinion of 15 disputes. Choose **Mark as reviewed**. The next pending Note is N2. The correction cites the archived extract and the desk report. Read the latter before counting sources. It explains why two publications share one acquisition.

![The pending correction and its supporting material, with the original Note already reviewed](review-lydora.png)

Follow **Earlier versions** back to N1. The mark identifies the last reviewer and time. The disagreement still concerns the original Note. **Mark as pending** removes a direct mark. **Next pending** moves through the filtered queue without marking the open record.

![The original Note is reviewed and still carries the dissenting Opinion](review-dissent.png)

A second analyst with the Read Only role in the same organisation saw four pending rows and one reviewed row. The analyst could follow the correction back to N1 but had no button to change the mark.

In the [read-only view at 1366 × 768](review-reader.png), the [seasonal illustration](https://github.com/MISP/MISP/blob/9a035b047629b90918fffee7c63a20b1a791abb8/app/View/Events/view_evidence.ctp) obscured parts of **Earlier versions** and the Relationship text. It appears on 23–26 December according to the server's date. It ignores pointer input. The illustration was hidden at 390 pixels wide and in print. Reduced motion stopped the fly animation but left the illustration visible.

In an Event JSON search with Analyst Data enabled, the three outgoing links from N2 remained present after marking N1. The two Notes, Opinion and three Relationships matched the fixture by UUID, typed subject and content or link direction. The local mark was absent. A partner can receive the correction and decide independently which records to examine.

## What does one Object count for?

Import the [Volume I exercise](../examples/mueller-ira.json) and open **Review**. The queue has five rows, one Event and four Objects. Each Object represents its fields, so the 22 fields contribute no additional rows. Select **All** for Objects and open the first investigative finding, F1. Check the proposition, source and limitations before marking the Object. Reopen it to see the status of its six fields.

![The reviewed finding in the Volume I exercise with the status of its fields](review-object.png)

An Object mark covers its fields. A field can also have its own mark. The detail panel lists up to 200 fields of one Object in this build. For the source passages and the distinction between F1 and F2, see the [Mueller walkthrough](README.md).

## Reproduce the pagination and edit check

From the repository root, create a synthetic, unpublished, organisation-only Event. The generator runs offline. Its text Attributes have IDS use and correlation disabled.

~~~sh
mkdir -p build
python3 experiments/queue_fixture.py > build/lydora-queue.json
~~~

1. Import the file once into an isolated training instance. Add an organisation-only Note with the text “Last field annotation” directly to the Attribute “Exercise field 1099”.
2. Mark the Event row reviewed. Select **All** for all record types. The Event, 1,100 standalone Attributes and one direct Note give 1,102 records. The first page contains eight rows and page 138 contains six. We checked the final page with the same authenticated queue request the tab uses, setting `part=queue&status=all&page=138` on `/events/viewEvidence/{id}`. The database counts and pages the results. The browser can request the queue and the open record separately.
3. Search for “Exercise field 1099”, open the Attribute and mark it reviewed. Wait until the next second, then edit its comment in MISP. The Attribute timestamp must be later than the review.
4. Refresh the queue after the edit, find the Attribute under **Pending** and open it. Clear the filters. The Event row remains reviewed. The edited Attribute shows **Changed** and counts towards the 1,101 pending records. The read-only account saw the same totals.

![A changed Attribute with the previous review time and the full pending count](review-changed.png)

Timestamp comparisons also apply to Objects and Event Reports. A synchronised edit can have a timestamp older than a local mark. Editing a Note clears its marks. The Event's own mark does not track changes to its contents. This exercise checks the returned rows and status transitions. It measures neither latency nor maximum event size.
