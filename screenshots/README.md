# Reviewing the Mueller exercises in MISP

These screenshots were captured in Chromium on an isolated MISP 3.0.1 instance at [180fb7b](https://github.com/MISP/MISP/tree/180fb7beb8811fe1b79a8db3b749197e2832c5c9). A read-only analyst in the importing organisation opened both unpublished Events. All times shown as “minutes ago” refer to the training import. The report dates are in the records.

## Volume I · Follow the citations

Open [the Miami rally Event](../examples/mueller-ira.json) and select **Objects**. In the intelligence judgment row, open the outgoing reference count. The three entries give context for the judgment. The two findings come from the same Office and address different propositions.

![The MISP Objects tab shows the judgment’s three outgoing citations to one statement and two separate findings.](citations.png)

Switch to **Card view** and expand the Objects. The finding alone can look ambiguous. Read its proposition, authority, locator and standard together.

| Record | Inspect the live capture |
| --- | --- |
| S1 · [Statement](statement.png) | Check the difference between the message date and the later report. The speaker field identifies a persona. |
| F1 · [Interference](established.png) | The Office found interference through the IRA campaign established. |
| F2 · [Coordination](not-established.png) | The Office’s agreement test applies to a different question. The limitation explains why the result does not refute the proposition. |
| J1 · [Analyst judgment](judgment.png) | The analyst’s incident and coordination tags are attached to the judgment. They identify the question being assessed. |

![F2 in card view, with the not-established conclusion, proposition, source, applicable standard and limitation.](not-established.png)

## Volume II · Read the decision in context

Open [the Volume II Event](../examples/mueller-volume-ii.json). Inspect [F3](no-determination.png) and the [analyst’s assessment of the proposed summary](summary.png). The Office expressly declined to draw an ultimate conclusion. A redaction or missing passage alone could not justify this tag.

![F3 in card view, with the no-determination tag, authority, question, report location and basis.](no-determination.png)

Follow the two evidence uses. [The introduction](context.png) explains the procedure. [The conclusion](support.png) directly addresses the proposed summary. Each has one reference to a source passage and another to the same analyst judgment.

![The evidence-use Object for the conclusion records support and shared origin and explains its dependence on the same report.](support.png)

## Compare the finding Attributes

The [F1](f1.png), [F2](f2.png) and [F3](f3.png) screenshots in Figure 3 were captured directly from the three finding cards. Their tag colours depend on the local instance. Compare the labels and the source text.
