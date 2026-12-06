<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
ATLAS REACTORUM — public documentation
-->

# Atlas Reactorum

![An open reactor atlas connects a geographic record to a source card.](docs/assets/repo_header.png)

![Atlas Reactorum logo](docs/assets/atlas-reactorum-logo.png)

The interactive facility map includes country borders from Natural Earth, with disputed or uncertain boundary segments drawn as dashed lines. [Basemap provenance](metadata/map_basemap/README.md).

An English-first, source-aware atlas and research library of reactor
technology: nuclear fission, plasma and alternative fusion, chemical and
biochemical reactors, hybrid systems, and explicitly labelled speculative
technologies.

The atlas separates three things that are commonly conflated — the physical
principle, the maturity of the technology, and the strength of the evidence
behind a claim. Coverage is deliberately broad, but completeness is never
fabricated: a large record count is not a count of unique reactor vessels.

## Open the atlas

[Open Atlas Reactorum online](https://anulum.github.io/atlas-reactorum/04_interactive_presentation/).

Open [`04_interactive_presentation/index.html`](04_interactive_presentation/index.html)
in a modern browser. It is fully static, carries no runtime dependencies, and
works from `file://` with no build server.

Current integrated snapshot:

- 135 indexed architectures, subtypes, operating modes and integration concepts;
- an evidence profile for every entry, retaining 599 citations and 148 sources,
  explicit entity categories, historical questions and a JSON download;
- source-linked two/three-entry comparisons, version-bound share links and
  JSON downloads preserving original claims, sources and missing-value reasons;
- six source-linked learning paths, with overview/research reading depths,
  cited answer feedback and downloads retaining the same original evidence;
- retained claim histories with exact dated-revision links and locally prepared,
  source-backed correction proposals awaiting curator review;
- 13,459 facility and project records, of which 13,357 carry coordinates;
- 98 evidence-screened fusion companies, programmes and adjacent organisations;
- 30 public ANULUM reactor-related repositories;
- domain, layer, source-dataset, country, status and text filters over the full
  dataset, with filtered CSV and JSON export.

The [evidence profile contract](metadata/evidence_profiles/README.md) separates
source support, provisional entity mapping, classification review and source
rights. Unknown retrieval dates and complete-entry flags remain unchanged;
a citation count does not establish scientific acceptance.

The default fusion input is the pinned
[IAEA FFDB catalogue](05_global_reactor_map/imports/fusion/ffdb/README.md):
174 source records, including 137 publisher map points. The builder validates
the complete capture, manifest, source table and field provenance before
writing outputs. Missing coordinates and operation dates remain absent;
historical overlays do not fill them.

These are overlapping discovery records, not a deduplicated asset register. An
industrial-site record usually establishes a regulated facility or activity,
not the number or design of reactors inside it. Company and speculative-
technology records document claims and evidence boundaries; inclusion is not
technical validation.

The [comparison guide](04_interactive_presentation/README.md#compare-cite-and-share)
explains stable IDs, snapshot-bound links and source-preserving exports. An
unavailable linked version is refused rather than replaced with current data.
Parameter compatibility does not establish scientific acceptance.

Start with [a source-linked learning path](04_interactive_presentation/README.md#source-linked-learning)
to read a principle, inspect its source, check its stated limit and compare its
examples. Each link binds both the complete profile snapshot and the authored
question catalogue. An answer check establishes agreement with the cited
statement; human comprehension remains unmeasured.

The [history and correction guide](metadata/evidence_history/README.md) explains
original snapshots, separate source/review/observation dates and the manual
curator workflow. The journal starts with its first actual Atlas observation;
earlier changes are not reconstructed. A proposal or curator decision does not
rewrite accepted data.

## The map

The facility layer is a canvas map engine with no runtime dependencies. It
draws on the Equal Earth projection, which is equal-area, so visual density on
the map is honest density on the globe. Points are indexed in a quadtree and
aggregated into screen-space groups: a group is filled by its majority domain
and ringed by its rarest, so a single fusion device among four hundred chemical
sites is still visible.

Pan by dragging or with the arrow keys, zoom with the wheel or `+` and `-`,
reset with `0`, and select a group to zoom into it. Every mapped record is also
reachable by keyboard and assistive technology. See
[`04_interactive_presentation/map/README.md`](04_interactive_presentation/map/README.md).

Canonical Reactor project citations, including local expansion proposals,
are available in [the versioned portfolio snapshot](metadata/reactor_portfolio/README.md).
These citations preserve producer revisions and do not certify their claims.

The [SCPN Reactor Systems group and project map](docs/ecosystem.md) presents
the whole portfolio the atlas belongs to: every project, its state on a stated
date and the links between them, generated from a dated source snapshot.

## Repository guide

- [`00_index/README.md`](00_index/README.md) — scope, coverage and evidence rules
- [`01_nuclear/`](01_nuclear/) — fission and fusion literature
- [`02_chemical_biochemical/`](02_chemical_biochemical/) — chemical and biochemical literature
- [`03_hybrid_emerging/`](03_hybrid_emerging/) — hybrid and speculative concepts
- [`04_interactive_presentation/README.md`](04_interactive_presentation/README.md) — atlas use, rebuild and validation
- [`05_global_reactor_map/README.md`](05_global_reactor_map/README.md) — facility-map schema, imports and limitations
- [`metadata/`](metadata/) — inventories, audits, provenance and checksums
- [`metadata/coverage_audit/COVERAGE.md`](metadata/coverage_audit/COVERAGE.md) — generated field-level research backlog
- [`CHANGELOG.md`](CHANGELOG.md) — released and unreleased changes

## Rebuild and validate

```bash
node 04_interactive_presentation/scripts/export_taxonomy.cjs
node 04_interactive_presentation/scripts/evidence_history.cjs --build .
python3 04_interactive_presentation/scripts/build_datasets.py
python3 metadata/coverage_audit/build_coverage.py
(cd 04_interactive_presentation && ./validate.sh)
./metadata/build_inventory.sh
```

`validate.sh` verifies that its required tools are present before running any
check, and runs the map engine's and taxonomy citation/export tests, so a checker that cannot execute
is reported as a failure rather than as a check that passed.

The taxonomy detail view retains 599 source-inspected statements for 135 entries,
including 480 statements bound to complete physical fields, with exact
locators and support boundaries. Unknown original retrieval dates remain
explicit. All 135 entries have a completed author review of their original
fields against selected sources, with scoped maturity/evidence decisions and
explicit unsupported outcomes. Independent acceptance and current activity
remain unasserted; the original profiles retain their historical review state.
Research configurations distinguish pool/tank geometry, dissolved aqueous fuel,
critical versus source-driven subcritical operation, and pulsing as a mode.
Homogeneous composition does not imply uniform gas or neutron distributions.
EPFL and Mainz provide named teaching/control and pulse examples; facility
limits, licensing and pulse capability are not universal.
Electrolysers and fuel cells have separate reaction directions and ionic carriers.
The dated DOE/NETL/PNNL sources support material, heat-integration and durability
limits; cost/life targets, universal fuel tolerance and current fleet performance
are not inferred. AEM precious-metal reduction remains potential.
Batch and semi-batch entries distinguish exothermic heat release from other
campaigns; stopping feed need not stop reaction of accumulated material. CSTR
and plug-flow entries identify ideal model assumptions. Cascade feed and
temperature options retain process-specific benefits and coupled-stage limits.
The [citation contract](metadata/taxonomy_audit/README.md) documents the authored
metadata, catalogue-only source custody and schema 1.3.0 audit exports.

`python3 tools/preflight.py --check reproducibility` rebuilds the 24 offline
release products in a fresh external temporary tree and requires identical
bytes, including both JSON and JavaScript exports and the inventory receipts.
It preserves accepted files. Use `--workspace /absolute/external/workspace`
to select an existing temporary parent. This checks the release build from
frozen local inputs; it does not perform fresh source acquisition or rights
verification. See [Validation](VALIDATION.md) for the contract and limitations.

The map engine's tests can also be run directly:

```bash
(cd 04_interactive_presentation/map && node --test tests/*.test.js)
```

The browser integration check is documented in the presentation README.
Dataset-specific import directories carry their own builders, source
registries, rights notes and validators.

`make build VENV=/absolute/development/environment` carries that environment's
Python into taxonomy validation as well as the Python builders. Running
`tools/preflight.py` with a selected Python carries the same interpreter into
its taxonomy child. An explicit `ATLAS_PYTHON` setting selects that child
interpreter instead; an unavailable explicit interpreter fails the build.

Third-party document bodies are retained in separate owner-controlled local
custody. [The document manifest](metadata/document_custody.json) preserves
checksums and source references; source access does not establish redistribution
rights.

## Rights and attribution

The repository's own code and documentation are licensed under the GNU Affero
General Public License, version 3 or later; see [`LICENSE`](LICENSE) and
[`COMMERCIAL-LICENCE.md`](COMMERCIAL-LICENCE.md).

The material it catalogues is not covered by that licence. This repository
aggregates sources with differing licences and rights conditions — do not
assume a single blanket licence applies. Follow each catalogue row, source
registry, local attribution file and dataset README. The generated datasets'
[component rights map](04_interactive_presentation/data/source_rights.json)
binds each source layer and overlay to its attribution and input digest.
Copyright-retained
sources are used only for bounded factual assertions and are never
redistributed as full works; a catalogue-only record is a valid record where
access or redistribution is restricted.

Published facility fields retain 1,631 verbatim source assertions: 1,092 end-use
labels and 539 feedstocks or fuel classifications. They supply purpose/use
for 1,342 records and fuel/feed classifications for 533 records. Six secondary
WRI categories remain classifications of whole plants. Per-field provenance
records the original cell, source identifier, capture date, licence and hash;
unknown reactor composition and current physical operation remain unknown.
The current facility dataset uses schema 1.4.0. Search, facility details and filtered
CSV/JSON retain these fields, and CSV carries the assertion array as JSON.

Research records also retain 172 original operator, purpose and first-criticality
assertions across 80 facilities from the discovery table and five accepted
enrichment rounds. Each assertion identifies its original table, SHA-256,
publisher URL, retrieval date, source role, rights and verification scope.
Superseded assertions and every accepted source link remain accessible in the
facility detail and downloads. Retrieval dates do not establish publication
dates, reactor events or present operation; first criticality is distinct from
first operation.

The complete primary field review retains 358 decisions for originally blank
fields in the 172-record research cohort: 275 selected values and 83 held or
explicit no-fill outcomes. Map details and JSON/CSV exports retain every
source, scope and decision. Original nonempty cells remain unchanged.

The [research notebook and CLI](examples/research/README.md) restore a downloaded
comparison against explicit original-file and whole-profile hashes, retaining
source locators, original claims and missing parameter reasons.

## Support the project

[![GitHub Sponsors](https://img.shields.io/badge/GitHub-Sponsors-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/anulum)

Support development through GitHub Sponsors or the other destinations in
[the funding metadata](.github/FUNDING.yml). Sponsorship does not affect source
review or the evidence assigned to a record.

The [power-unit source review](05_global_reactor_map/imports/power_units/official_source_enrichment/README.md) covers all 930 originally blank operator/class fields: 54 qualified fills, 35 held candidates and 841 bounded unknowns. Map details and exports retain documentary role, period, scope and failed capture attempts. Historical, intended and licensed roles do not imply current generation; independent review remains unrecorded.

<p align="center">
  <a href="https://www.anulum.li">
    <img src="docs/assets/protoscience_logo.png" height="44" alt="PROTOSCIENCE">
  </a>
  <br><br>
  <a href="https://www.anulum.li">
    <img src="docs/assets/anulum_logo.png" height="70" alt="ANULUM">
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.anulum.li">
    <img src="docs/assets/fortis_studio_logo.jpg" height="70" alt="Fortis Studio">
  </a>
  <br>
  <em>Developed by <a href="https://www.anulum.li">ANULUM</a> / Fortis Studio under PROTOSCIENCE</em>
</p>

## Text and data mining reservation

The rightsholder, Miroslav Šotek (ANULUM), expressly reserves the use of the
works in this repository for text and data mining, including the collection of
this content for, and its use in, training, fine-tuning or evaluating machine
learning and artificial intelligence models, in accordance with Article 4(3) of
Directive (EU) 2019/790 and the national provisions transposing it.

No permission for such use has been granted beyond what the licence in
`LICENSE` grants. This reservation does not change that licence: uses the
licence permits remain permitted on its terms, including its attribution and
share-alike conditions.

Reservation made on 2026-10-19. Requests for permission: contact the
rightsholder through the contact listed in this repository.
