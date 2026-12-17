# PDB Consistency Gate

[Open the interactive study](https://aman070902.github.io/pdb-consistency-gate/) · [Two-page summary](research-summary.pdf) · [Methodology audit](audit.txt)

**Aman Verma** · MS Computer Science, Washington University in St. Louis · [Portfolio](https://amanverma07.vercel.app/) · [GitHub](https://github.com/aman070902)

Does pairing XML and mmCIF fields make it easier for local language models to identify controlled changes in validation reports? Can a model explain a discrepancy once software has verified the evidence?

## Original benchmark

Three models read 30 matched records from 1AKI, 1EJG and 1GFL in two formats. The 15 numerically equivalent controls and 15 changed copies supplied 180 field comparisons, including 22 controlled edits. All displayed inference is recorded.

| Reader | Raw F1 | Aligned F1 | Aligned true positives | Aligned false positives | Aligned misses |
| --- | ---: | ---: | ---: | ---: | ---: |
| Parser, same baseline shown twice | 100% | 100% | 22 | 0 | 0 |
| Llama 3.1 | 25.0% | 71.2% | 21 | 16 | 1 |
| Qwen2.5-Coder | 0% | 18.2% | 3 | 8 | 19 |
| Granite 3.3 | 0% | 0% | 0 | 0 | 22 |
| Union | 25.0% | 65.7% | 22 | 23 | 0 |
| Majority | 0% | 16.0% | 2 | 1 | 20 |
| Unanimous | 0% | 0% | 0 | 0 | 22 |

Qwen missed 13 aligned edits even when it copied both values correctly. Only one of 15 separate Llama review notes passed both screens. That draft omitted the requested review action. No independent human review was documented.

## Exploratory follow-up

On eight cases selected after the original study, changing the prompt and requiring one yes/no decision per field moved Qwen's aligned F1 from 0% to 80%. Granite reached 43.5% with 12 false positives. The subset was reused and the changes were made together. This is exploratory evidence of sensitivity to the response format. All 48 same-seed repetitions of the original task on those eight cases reproduced the saved answer text.

## Explore or reproduce

Open [index.html](index.html) locally or visit the hosted page. It uses embedded data and no inference server. Keep the other files beside it to use all relative download links.

- [Original results](benchmark.json) include inputs, answers, timing, predictions and scoring.
- [Follow-up results](follow-up.json) include the matched subset, controls and alternative format results.
- [Source and data](source.zip) contain the Python and JavaScript code, compressed public reports, edit plans, prompts, original outputs, supplemental captures and checksums. Extract the ZIP and start with `READ-AUDIT-FIRST.txt`. The archival HTML inside the ZIP preserves the offline demonstration. The public presentation is in this repository.
- [wwPDB XML schema](https://www.wwpdb.org/validation/schema/wwpdb_validation_v6.06.xsd) and [validation report dictionary](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Index/) document the fields. See the [wwPDB usage policy](https://www.wwpdb.org/about/usage-policies) and the attribution file in the ZIP for source credits.

## Limits

This small, purposively selected benchmark uses synthetic discrepancies in copies of public report excerpts. Revision checks support the selected comparisons. A common report-generation job remains unconfirmed. The dictionary gives four explicit XML aliases. EDIAm and OPIA rely on corresponding definitions and observed agreement. No inference of archive defects, whole-file equivalence, molecular validity or production readiness is warranted.

Independent research, unaffiliated with RCSB PDB or wwPDB.

## Coordinate visualization

The public site includes two rotating views of the public 1AKI coordinate entry. The left view uses atom records extracted from the PDBML XML coordinate file and converted into PDB format for display. The right uses the PDBx/mmCIF coordinate file. These coordinate files are distinct from the validation reports used in the benchmark. Both views show the protein backbone. Water is included in the source record count but not rendered.

The preprocessing script in `visualization/prepare_data.py` checks atom IDs, selected identity fields and coordinates against the PDBx/mmCIF file using gemmi 0.7.5. It does not compare the full files. `visualization/provenance.json` records counts, source URLs and checksums. Public coordinate files are available under the [wwPDB data policy](https://www.wwpdb.org/about/usage-policies). Structure depositors are D. Carter, J. He, J.R. Ruble and B. Wright. See [RCSB entry 1AKI](https://www.rcsb.org/structure/1AKI). Rendering uses [3Dmol.js](https://3dmol.org/) under the included BSD-3-Clause license.
