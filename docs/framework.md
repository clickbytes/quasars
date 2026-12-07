# Framework: how the work runs

This repository follows the process of seed's [`framework-core.md`](https://github.com/clickbytes/seed/blob/master/docs/framework-core.md) (layers L0 to L5, the ten-step iteration, weight of a result, read levels, who decides). Method rules come from seed's `methodology.md` (explore and confirm are kept apart; no fitting after seeing data presented as prediction; null results are results). This page lists only what is different or added.

## 1. What is the same as in seed

- One iteration = question, literature first, plan with gates + kill condition + null built like the target **committed before the run**, instrument control (G0), run, record, check, merge by pull request.
- Records are append-only: `docs/probes.md`, `docs/negatives.md`, `docs/leads.md`, `docs/CHANGELOG.md`.
- Read levels on every outside number: memory < search summary < agent's reading of the HTML < own reading with section/equation numbers. Memory never decides a gate.
- Owner decides: visibility, name, anything sent outside the repository. Stop when only owner decisions remain.

## 2. What is different

| item | here | why |
|---|---|---|
| numbering | iterations start at 1; each report names the seed iteration it relates to | separate repository |
| new read level **D** | a table downloaded by script, with URL, date, licence and SHA256 in `data/<source>/README.md`; the number is as published in that table | a catalogue row is data, not a paper reading. D ranks with "own reading" for the value in the table, and says nothing about the paper's method |
| row-level provenance | every catalogue row carries `source_id`, `read_level`, `method` (how mass/L were measured) and `flag_quality` | the atlas mixes dynamical, reverberation, virial, GW and X-ray-binary masses; they must never be silently merged |
| mass-method ladder | `dynamical` > `gw` > `reverberation` > `xray_binary_dynamical` > `single_epoch_virial` > `scaling_relation` | a gate may use a lower rung only with its scatter in the null |
| ratio eta | every object class gets the dimensionless ratio that places it relative to a balance (eta = 1); the definition is written in `catalogue/catalogue.md` before values are computed | the guiding idea of the study |
| selection first | every catalogue is flux-, volume- or detection-limited; each source README states the selection, and a test built on it must model it in the null | T1 is dominated by selection |
| status tag (timeline) | MEASURED / DERIVED / HYPOTHESIS | the timeline mixes past data and far future |

## 3. Layers in this repository

| layer | page |
|---|---|
| L1 core | [`framework.md`](framework.md) (this page) and seed's framework-core |
| L2 domain | [`catalogue/catalogue.md`](../catalogue/catalogue.md) (columns, units, read levels), [`timeline/timeline.md`](../timeline/timeline.md) |
| L3 plan | [`plan.md`](plan.md) |
| L5 records | [`probes.md`](probes.md), [`negatives.md`](negatives.md), [`leads.md`](leads.md), [`CHANGELOG.md`](CHANGELOG.md), `iterations/` |

## 4. Closed by citation (not re-run here)

From seed: the "DNA of the Universe" concept (iteration 157: scale-dependent electromagnetism H3 excluded; prototype function unfalsifiable); Omega_c/Omega_b = 5.36 and g-dagger ~ cH0/(2 pi) not beyond chance (iteration 114, p = 0.385 and 0.86); Chandrasekhar scale from m_P^3/m_p^2 (iteration 112); the core of five inputs (lead 44); objects as powers of alpha, beta, m_p in Planck units (iteration 148, after Tegmark et al. 2006 table 2). Read level of these citations: own reading of seed's reports (cloned 2026-12-07); the underlying papers are not re-read here.
