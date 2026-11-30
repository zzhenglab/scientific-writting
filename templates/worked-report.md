# Paired changes in gas inventory across porous framework preparations

## Abstract

Increasing the minimum loading difference can change which gas has the larger calculated inventory in most retained framework preparations. We examined paired nitric oxide and carbon monoxide loadings for 1,581 prepared structures in the released GasoPhore screen at 298 K and 0.30 bar. Carbon monoxide had the larger point estimate in 1,003 preparations, and the median difference across all preparations was small. Introducing an absolute difference threshold changed the composition of the retained population. At the largest threshold examined, 0.100 mmol per gram, more preparations favored nitric oxide, even though carbon monoxide had the larger loading more frequently in the population as a whole. The direction favored by a count of structures thus depends on the size of the loading difference the comparison is intended to detect. Reporting that magnitude alongside the sign connects a population-level description with the material contrast that would warrant a more precise calculation.

## Introduction

A porous solid can present similar equilibrium environments to two small gases even when their calculated inventories differ systematically across a population. A common trend in the two loadings leaves open which gas fills a particular structure more strongly and by how much. The distinction matters for candidate selection because a small displacement within a dense population can dominate a count based on the sign of a difference.

Herein, we examine the loading contrast through (i) a comparison of the paired inventories, (ii) a distribution of signed differences and (iii) a sensitivity analysis across stated effect-size thresholds. Each preparation retains its identity throughout the comparison at the pressure and temperature specified in the [released data](https://github.com/zzhenglab/GasoPhore/tree/v1.1.0/data).

## Size and direction of the loading difference

The positive relation between the two loadings extended across the reported population (Figure 1). At a threshold of 0.010 mmol per gram, 286 preparations favored carbon monoxide and 248 favored nitric oxide (Figure 2). Raising the threshold to 0.050 mmol per gram left seven preparations on the carbon monoxide side and 61 on the nitric oxide side. These counts describe differences between simulation point estimates under two illustrative thresholds. Assigning a resolved preference to any preparation requires its own sampling uncertainty.

## Concluding Remarks

The sign of a paired difference describes which gas has the larger predicted inventory, while the magnitude determines whether a preparation enters a screen for a consequential contrast. Among preparations hitherto grouped by the sign of the difference, an effect-size threshold identifies candidates for a more precise calculation.

## Document and data

[Word example](worked-report.docx), [compiled PDF](worked-report.pdf), [paired loading data](../examples/paired-loadings.csv) and [reproduction script](../examples/worked_report.py). The linked single-file specimen retains its earlier layout. For a new article and SI use the [paired Word workflow](supporting-information.md). Run `python examples/worked_report.py --pdf` from the repository root to regenerate the plots, the Word manuscript and its PDF proof. PDF export uses Microsoft Word on Windows or LibreOffice on PATH. Without `--pdf` the command regenerates both plots and the Word manuscript. The input results originate from simulations of dry framework preparations. The threshold analysis is a new descriptive calculation on the released data. The teaching document uses a data citation and has no connection to a personal Zotero library.

When starting a different preprint, follow the [figure composition procedure](../figure-examples/manuscript-figures.md) with its actual data. This worked document contains conclusions specific to the paired loading table.
