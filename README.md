# Decision Intelligence Under Data Uncertainty

### An Empirical Analysis of Australian Dwelling Price Revisions

An exploratory business informatics study examining how revisions to official statistics affect the reliability of decision-support dashboards.

## Research Paper & Supporting Materials

### When Australian Dwelling Price Changes Reverse

*A comparison of consecutive ABS releases across eight states and territories*

**Author:** Ahmed Hossain Majumder  
**Year:** 2026  
**Status:** Exploratory working paper, not peer-reviewed  
**Research areas:** Business Informatics, Decision Support and Data Quality

| Research Resources | Access |
|---|---|
| Research Paper | [View PDF](./Majumder-2026-Australian-Dwelling-Price-Revisions.pdf) |
| Replication Package | [Download ZIP](./Majumder-2026-Australian-Dwelling-Price-Revisions-Replication.zip) |
| Interactive Dashboard | [Explore Dashboard](https://ahmnobel.github.io/Decision-Intelligence-Under-Data-Uncertainty/) |
## Proposed Doctoral Research

### When Should an Analyst Wait?

*Testing whether revision histories improve decisions on Australian housing dashboards.*

Building on the exploratory findings of this project, I propose a doctoral research study investigating how the presentation of statistical uncertainty influences human judgement and decision-making.

### Proposed Research Questions

- Does displaying historical revisions improve decision quality?
- How does uncertainty visualisation influence human judgement?
- Can decision-support systems balance the risks of premature decisions against the costs of waiting?

### Proposed Methodology

- Randomised controlled dashboard experiment
- Comparative evaluation of three dashboard designs
- Behavioural decision-making analysis
- Statistical evaluation of decision quality
- Reproducible computational research

**Research stage:** Proposed study, open to academic feedback and methodological refinement.

[Read the Two-Page Research Concept (PDF)](./Majumder-Research-Concept.pdf)

### Academic Collaboration

I welcome academic feedback, research collaboration and prospective doctoral supervision opportunities in information systems, decision analytics and human-centred business intelligence.

[Academic Portfolio](https://ahmnobel.github.io/) · [LinkedIn](https://www.linkedin.com/in/ahmed-nobel) · [Email](mailto:ahmednobel66@gmail.com)

## Key Research Findings

- 17 Australian Bureau of Statistics releases analysed.
- 128 state and territory comparisons.
- 34 directional reversals (26.6%).
- 12 of 34 reversals missed when updating only the latest price.

## Research Motivation

Can decision-makers trust a dashboard when the underlying official statistics are revised?

This project investigates how statistical revisions influence the interpretation of economic indicators and the reliability of business intelligence systems.


## Why archive every release?

In the ACT, the March 2026 publication showed quarterly growth of 1.36%. The June publication implied a fall of 1.32% for that same March quarter. Both values are calculated from the displayed levels. A database that overwrites the first estimates loses the information needed to explain that change.

Across eight states and territories and 16 quarters, 34 of 128 comparisons changed sign. In 12 of those 34 cases, refreshing only the current level would miss the reversal. The national direction reversed in four of 16 quarters, analysed separately. There were nine quarters with stable national direction and at least one local reversal. The median absolute growth revision across local comparisons was 1.299 percentage points.

## Reproduce in a clean directory

Use Python 3.10 or later, standard library only. On Windows open Command Prompt in the extracted folder.

~~~text
py -m unittest -v
py study.py
~~~

On macOS or Linux substitute python3 for py. The second command regenerates comparisons.csv, results.txt and index.html from the frozen vintages.csv and explorer.template.html. The PDF is a static write-up. The dashboard runs without Python. To publish it, put the files at the repository root and serve index.html. The CSV download follows the current threshold and excludes the national series.

## Data and provenance

Based on Australian Bureau of Statistics data, [Total Value of Dwellings](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/total-value-dwellings), mean dwelling price by state and territory. Consult the **source** column for all 17 release URLs. Original figures are displayed in thousands of Australian dollars, converted here to whole AUD. The snapshot uses publicly displayed tables retrieved through web search and page extracts in December 2026. It has no automated live updates. For formal publication, independently verify each row against the archived ABS tables, preserve copies and publication dates, and check for corrections since first publication. The archived reference-quarter page is a proxy for what was visible at release time.

- Vintage is the release reference quarter, not its publication date. The consecutive three-quarter tables run from 2022 Q3 to 2026 Q3. This window was selected for data availability.
- The 153 rows each contain a region and three mean price levels for the indicated quarter and its two predecessors. No interpolation. The national series is excluded from local totals to avoid double counting.
- The paired file contains 144 observations including the separate 16 national comparisons. The final release provides a revision only. Each region-quarter receives equal weight. Mean prices do not control for composition or inflation.
- [ABS methods](https://www.abs.gov.au/statistics/detailed-methodology-information/concepts-sources-methods/total-value-dwellings-concepts-sources-and-methods/latest-release) describe why additional information can trigger revisions. The next publication is a comparison point, not a measure of truth.
- [Croushore and Stark (1999), WP 99-04](https://www.philadelphiafed.org/the-economy/macroeconomics/a-real-time-data-set-for-macroeconomists) motivate studying successive versions of economic statistics. This pilot applies that framework. A literature review is needed to establish novelty.

## Audit protocol

For release t let A and B be its reported prior and current levels. Let C and D be levels for the same dates from release t+1. Compute 100 × (B/A − 1) and 100 × (D/C − 1). A reversal occurs when (B − A)(D − C) < 0. Zero changes are excluded from reversal counts and there were no ties here. Dollar-change revision equals (D − B) − (C − A). The counterfactual holds A fixed and checks whether (D − A)(B − A) remains nonnegative among reversals. This is arithmetic attribution, not causal inference.

Changing the explorer's threshold withholds calls whose initial absolute growth is at or below the selected value. Coverage is the retained share of all local observations. The rate is reversals divided by retained observations. The 1% example removes 49 calls including 19 reversals, yet in the last four quarters all five reversals survive. The split and thresholds are retrospective. The same quarters share economic shocks and adjacent observations overlap, so naive independent-observation confidence intervals would be misleading. Leave-one-out ranges in results.txt describe sensitivity, not sampling uncertainty.

## Research development

The next test should register a decision rule before collecting future releases. Track waits, reversals and costs alongside coverage and compare with always reporting. For a human study, seek ethics review before collecting participant data. The PDF outlines the design. No human study has been conducted.

This is an AI-assisted research pilot. Audit the data, reproduce the figures and document independent changes before presenting it as research. Credit the ABS for source data. See [ABS copyright](https://www.abs.gov.au/copyright). The MIT licence applies only to original project code.
