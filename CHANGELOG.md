<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
ATLAS REACTORUM — public documentation
-->

# Changelog

All notable changes to this project are documented here. The format follows
Keep a Changelog, and the project adheres to Semantic Versioning.

Each release adds its notes below this paragraph. The older entries were written
by hand.

<!-- towncrier release notes start -->

## [Unreleased]

### Added — 2026-12-13

- `SECURITY-INSIGHTS.yml`, an OpenSSF Security Insights 2.2.0 document of the
  reporting route, the owner, the licence, the linked policies, the security
  tools the workflows run and the release distribution point, and
  `MAINTAINERS.md` with the bus factor (one).
  `tests/test_security_insights.py` binds every fact the document states to
  the repository.
- Supply-chain and CI hardening: every workflow job starts with the pinned
  egress-hardening step; the security audit scans both locks
  (`requirements-dev.txt` and `package-lock.json`) with osv-scanner and runs
  the repository's own Semgrep rules (`.semgrep.yml`) in a digest-pinned
  container without network; pull requests get a dependency review.
  `tests/test_ci_hardening.py` keeps the arrangement in place.
- Lint hooks for YAML (yamllint), Markdown (markdownlint-cli2) and TOML
  (taplo), and a conventional-commit form check at commit-msg. They run as
  local hooks from the two locked development graphs, like every other
  hook here: yamllint 1.38.0, taplo 0.9.3 and conventional-pre-commit 4.5.0
  join `requirements-dev.txt`, markdownlint-cli2 0.24.2 joins
  `package-lock.json`.

### Changed — 2026-12-13

- The maintained prose (the repository root, `docs/` and `.github/`),
  `pyproject.toml` and `REUSE.toml` follow the new linters: e-mail addresses
  are autolinked, two table rows are re-aligned, a repeated `Fixed` list
  within one release section is one list (no entry changed), and the two
  TOML files take one format (two-space indentation, one array item per
  line, one space before a comment; the data are unchanged). The catalogue
  trees are not linted or reformatted: dataset inventories bind the bytes
  of their files.
- One workflow command longer than 160 characters is split with a line
  continuation; what runs is unchanged.

### Security — 2026-12-13

- markdownlint-cli2 0.24.2 reaches katex through its declared range
  `^0.16.0`, which GHSA-238p-pmpm-9mq7 (low) covers up to 0.18.1. An npm
  override takes katex 0.19.1, so `npm audit` reports no advisory.

### Security — 2026-12-08

- The build back-end setuptools moves from 80.9.0 to 84.2.1, the version of
  the group's other repositories, for two published advisories
  (GHSA-h35f-9h28-mq5c, fixed in 83.0.0, and GHSA-xmj3-9gf7-h52w, fixed in
  84.1.0).

### Changed — 2026-12-08

- The package metadata declares the licence as the SPDX expression
  `AGPL-3.0-or-later` (`project.license`) instead of a free-text table, and
  drops the licence classifier that an expression supersedes, as in the
  group's other repositories.
- The OpenSSF Scorecard workflow publishes its result, like the group's other
  repositories: it requests `id-token: write` to sign the publication and
  uploads the SARIF report to code scanning instead of keeping it as a
  fourteen-day artifact.
- The ANULUM logo, the Fortis Studio logo and the ANULUM company logo in
  `docs/assets/` are licensed as the owner's brand marks
  (`LicenseRef-Owner-Supplied-Emblem`, its text naming them), like the
  group's other marks, instead of under the repository licence. The ANULUM
  logo is the full-colour copy the group's other repositories carry instead
  of a reduced-palette copy.
- The ANULUM company logo is the file of the owner's 2026-12-08 brand kit:
  the same image in the kit's encoding, with the shared house set (title,
  author, description, copyright and licence, and the kit's name) as its
  metadata.
- The brand marks are those of the owner's 2026-12-08 brand kit: their
  metadata is the shared house set (title, author, description, copyright
  and licence, and the kit's name) instead of the editing tool's entries;
  the image data is unchanged, and every digest pin follows the new bytes.
- The XMP sidecar of the README artwork (`docs/assets/repo_header.xmp`)
  drops one subject entry and the source digests of the private master
  illustration and emblem; it keeps the title, the description, the
  remaining subjects, the image digest, the type and the format.
- The metadata of `docs/assets/repo_header.png` is the house set (title,
  author, description, copyright and licence, and a comment naming the
  collection and the repository) instead of the tool and provenance text it
  carried; the pixel data and every other chunk are unchanged.

### Added — 2026-10-12

- Group and project map of the SCPN Reactor Systems Research Group (`docs/ecosystem.md`), generated offline from a dated source snapshot of all 55 projects with their own declared state, licence and checkable links (`metadata/group_map/`). ADR 0002 records the atlas as host of the map.
- Complete 930-field review of the original GEM power unit gaps, with 54 qualified fills, 35 held and 841 bounded unknown outcomes. Preserve original source bytes and known values.
- Explicit historical, intended, designated and licensed roles plus documentary dates, scope observations and capture refusals in actual map details and standalone downloads. Independent review remains null.
- Offline hash-bound producer, matching Python/Node/browser admission and facility schema 1.4.0. CSV adds class, model, original tracker stage and complete decision JSON.

### Changed — 2026-10-12

- Live acquisition from third-party publishers runs in the scheduled `source-drift` workflow and no longer in the correctness gate. The gate's industrial round-seven cases read the last validated sources retained by that workflow; a publisher's change is reported there and blocks nothing. Cases that reach a publisher carry the `live_source` marker; `make test` leaves them out and `make source-drift` runs them.

### Fixed — 2026-10-12

- Identify the reviewed Swiss terms page with its two footer catalogue counters masked. A change of those counters no longer refuses a live acquisition; any other changed byte still does. The terms are reviewed at capture, on the page; a manifest records the page hash as custody and is no longer matched against a list of earlier page versions.
- Validate the published facility document as published, read the current release schema version in the two research integration checks, and cover validation of a power layer that has no documentary bundle beside it.

### Fixed — 2026-10-11

- Keep navigation evidence in one freshly created Chrome target, capturing every
  original controller region before closing it. Exercise explicit garbage collection.
- Preserve the seven source-supported taxonomy corrections in the Python/Node
  projection checks and cover the exporter's explicit review-file selector.
- Verify the npm bootstrap archive against its published SHA-512 before executing
  the pinned package manager in CI.

- Cover refusal of asserted current operation in a completed author review, retaining
  unknown activity and independent-review boundaries.
- Accept the separately inspected Swiss terms-page capture whose only changes
  are two footer catalogue counters. All other unreviewed page hashes refuse.
- Align the complete compatible development graph, native tool gates and hosted
  Python matrix with current upstream releases.

### Added — 2026-10-11

- Complete the author review of all 135 taxonomy entries and their 21 original
  fields against selected sources. Preserve all 599 original claims and 148
  source identities alongside scoped observations and explicit corrections.
- Separate author completion, independent acceptance and current activity in
  author-review schema 1.1 and reviewed-profile schema 2.1. Current downloads
  include the author, review date and complete original context.
- Display eight industrial-deployment claims as unqualified by their selected
  sources; retain separately supported laboratory, pilot and industrial stages.
  Historical operation, component results, forecasts and net-energy claims keep
  distinct evidence boundaries.

### Added — 2026-10-04

- Review all 358 originally missing operator, purpose and first-criticality
  fields across the 172 research-reactor identities. Add 275 source-backed
  values and retain 83 individually documented non-fill decisions, without
  changing original nonempty scientific values.
- Display the field evidence, source locators, date precision, rights and
  non-fill reasons in the map details. Preserve these assertions in the
  complete JSON and CSV downloads using facility schema 1.3.0.
- Publish the reproducible primary-field projection, source registry and
  source-specific rights notes. Require native documentation contracts on
  the research integration tests and native coverage checks for both field
  evidence renderers in the maintained validation commands.

### Fixed — 2026-10-04

- Accept the separately reviewed Swiss terms-page version whose only byte
  change is the footer dataset count, retaining exact resource grants and
  refusal of unreviewed hashes.
- Revalidate preserved industrial source captures after failed session
  preparation, keeping original source errors and bytes instead of attempting
  acquisition into the same existing directory.

## [0.1.0] — 2026-10-03

First public release of the source-linked atlas, static presentation and offline research library.

- Open directly on the interactive world map, with locations, source-linked
  details, search, filters and zoom visible before the supporting library.
  Keep desktop/mobile navigation and existing shared section links intact.
  Keep the complete map visible on initial mobile entry across system fonts.

- Accept an explicitly verified public historical input bundle for offline
  presentation builds, recording all nine source hashes. Preserve distinct
  original-input requirements for complete historical reconstruction.
- Verify separate historical report destinations and specific integrity
  refusals through the original command-line tools in both Python modes.
  Keep unexpected interpreter and filesystem exception details out of refusals.

- Reproduce the existing round-4 and round-5 research reports with their
  original provenance headers, retaining all report values and source inputs.

- Retain strict source-specific terms checking while accepting the reviewed
  Swiss portal page whose sole byte change is its global dataset counter.
  The original usage terms and dataset attribution requirements are unchanged.

- Add a source-linked research notebook and bounded CLI/API restoration of
  original comparison downloads with explicit whole-profile and file hashes.
  Preserve original statements, locators, rights and missing numeric values;
  refuse changed or unavailable source snapshots.
- Retain complete original evidence-profile snapshots with explicit Atlas
  observation dates, claim/source revisions and dated removal/return identities.
  Add exact historical links, source-preserving downloads and locally prepared
  pending corrections with separate curator decisions and reviewed source edits.
  The native offline build validates the retained journal and reproduces 22
  products without inventing source dates or automatically promoting proposals.

- Propagate the selected development Python into taxonomy validation from both
  `make build` and reproducibility preflight. Preserve explicit `ATLAS_PYTHON`
  selection and refusal instead of depending on an ambient Python's packages.

- Add six source-linked learning paths spanning water loops, magnetic
  confinement, chemical flow, wastewater treatment, electrochemical processes
  and neutron-source evidence. Overview/research depths retain identical
  evidence downloads; answer feedback cites the original statement and scope.
  Share links bind data and learning-content hashes and refuse stale versions.

- Add ordered stable-ID comparisons, complete-profile snapshot share links
  and source-preserving JSON downloads, with explicit missing-value/context
  limits and refusal of unavailable linked data versions.

- Add source-bound evidence profiles for all 135 entries, retaining all 599
  citations, 148 sources and original taxonomy/audit values.
- Add explicit snapshot validation and migration APIs, two versioned exports,
  keyboard-accessible questions and single-profile JSON downloads.
- Preserve original export formats and unknown dates; keep provisional entity
  mapping separate from source support and independent whole-entry review.
- Correct the dated validation history of the repaired shared JSON and
  publisher copyright compatibility findings.

The FFDB input is now an explicit data-only selection with separate artifact
and original-response hashes. All visible raw/display source cells remain
unchanged; the full renderer and permission-page HTML are retained privately.
The registered producer refuses mismatched source kind, origin or acquisition
date. Publisher data uses its source-specific permission reference.

### Catalogue, data and repository changes

### Repository hygiene

- Reconciled validation commands, architecture and trust boundaries with the
  pinned FFDB default, complete Python source enumeration and explicit local
  browser mode. Current focused evidence is separated from historical
  whole-suite measurements and unresolved security or source-rights decisions.
- Added exact JSON ownership sidecars for authored FFDB acquisition manifests,
  keeping publisher payloads and their redistribution review separate.

- Standardised hidden provenance comments throughout the documentation,
  including the generated field-completeness report.
- Added explicit version-one to version-two migration for generated industrial
  source provenance, with exact ordinary frozen reproduction retained.

### Fixed

- The original Swiss industrial test corpus is now included by the repository
  file rules, retaining its exact bytes, source-specific terms and attribution.
- Subcritical-assembly taxonomy now distinguishes the operating condition from
  a particular assembly's ability to reach criticality. The exact IAEA section
  replaces the blanket claim that design excludes all reactivity excursions.
- Dataset inventory counts the ten supplemental records rather than the
  three keys in their document wrapper.
- Corrected the Gauss GIGA citation to *World Fusion Outlook 2024*, printed
  page 21, after checking the original IAEA document.
- Company depth overlays now update current fields and presentation aliases
  together, including source dates and evidence links. Regenerated company
  JSON and JavaScript agree across all 39 enriched profiles. Current reference
  lists use the latest reviewed links without retaining superseded citations.

- `validate.sh` reported success when a checker was absent: the Slovak UI
  residue check depended on `ripgrep`, whose absence was read as "no matches"
  inside an `if`, so the check silently never ran.
- Facility points no longer carry a per-point drop shadow, which rendered
  dense regions as opaque mass.
- Keyboard access to mapped records no longer disappears above 500 rows.
- Cluster glyphs are capped below half the aggregation cell, so adjacent
  counts no longer overlap into an unreadable label.

### Added

- Pinned IAEA FFDB catalogue with 174 source identities, 137 publisher map
  points, complete source-cell provenance and an offline producer. The default
  map build validates the capture and both cached products, records their
  hashes and keeps historical enrichment separate. Explicit historical
  selection remains available without automatic fallback. The integrated
  snapshot now contains 13,459 records, including 13,357 coordinate pairs.
  Source-specific permission, unspecified map precision and unresolved
  captured-container rights remain visible.

- Five hundred and ninety-nine source-inspected taxonomy statements across 135 entries, exact section
  and printed/PDF page locators, validated source metadata and offline detail
  display. Four hundred and eighty statements bind complete physical fields; integral PWR
  retains the source's most-or-all component qualification. HTGR and fast-reactor
  citations cover principles, design characteristics and technical challenges,
  with historical programme and fuel-development boundaries. Gas-cooled fast
  reactors retain the distinction between conventional start-up fuel and the
  refractory high-temperature target; fast-core classification does not imply
  absence of every moderating material. SCWR and VHTR statements preserve
  potential cycle/industrial-heat benefits and material-development boundaries.
  Salt entries distinguish dissolved fuel from solid-fuel fluoride cooling and
  retain design-specific circulation, fuel-treatment and decay-heat constraints. Heavy-water and graphite citations distinguish CANDU pressure boundaries,
  vessel-internal degradation, historical Magnox operation and RBMK accident
  analysis, and AGR material/inspection requirements. Research configurations
  retain geometric, dissolved-fuel, critical/subcritical and pulse-mode boundaries;
  EPFL and Mainz supply named operating examples without universal controls or
  licensing claims. Electrolyser and fuel-cell statements distinguish ion transport,
  thermal integration, fuel/catalyst constraints and stack durability; historical
  cost and lifetime targets remain separate from measured current outcomes.
  Chemical statements preserve ideal mixing and plug-flow assumptions, exothermic
  heat-release limits and process-specific cascade evidence. Stopping semi-batch
  feed is not treated as stopping the reaction; staged feeds and temperatures
  are options whose benefits depend on kinetics. Schema 1.3.0 audit exports
  distinguish known retrieval dates from retained-source inspection and retain
  every historical audit field and
  keep full entry review pending. Native metadata, exporter and serializer tests
  now run in the presentation validator at 100 per cent coverage.

- Complete seven-artifact industrial round-seven bundle, with 153 Swiss SFOE
  biogas plants and 268 Italian ARPAE biogas-classified bioenergy records,
  source-specific rights, native validation and offline map integration.
  Before the FFDB replacement, the map contained 13,438 records, including
  13,234 with coordinates.
  Original source cells and existing facility/company records are preserved.

- Ten company-depth profiles with 33 dated source citations, 60 field/source
  associations, source-specific rights notes and native build/validation CLIs.
  The gap review records metadata reviewed while preserving unknown prototype
  fuel, company-authored evidence limits and differing historical/current claims.

- Dated FusionBenchmark rights observation separating current copying
  restrictions from the unverified historical licence assertion; corrected
  source and consumer documentation without changing retained source cells.
- Coverage documentation reconciled against complete frozen inputs: 54 research
  overlays, 34 distinct fusion overlay targets (32 base and two additions),
  98 company records and explicit map-coordinate provenance boundaries.

- Isolated preflight rebuild of all 18 offline release products, with complete
  JSON/JavaScript and inventory comparisons, input preservation, bounded native
  processes, public Markdown checks and seven-line script header checks.
- `SOURCE_DATE_EPOCH` support for reproducing the shell inventory's UTC receipt.

- Complete Wikidata research-reactor source cache and isolated offline/live
  candidate builds, with explicit status labels and incomplete-source refusal.

- Source-pinned citations for 54 canonical Reactor project repositories, with
  explicit proposal, producer-maturity and dated public-link boundaries.

- Canvas map engine for the facility layer, in seven single-responsibility
  modules under `04_interactive_presentation/map/`: projections, coastline
  recovery, quadtree spatial index, density aggregation, viewport, canvas
  renderer and orchestration. No runtime dependencies; loads over `file://`.
- Equal Earth equal-area projection with forward and inverse transforms, and
  plate carrée retained as the basemap's own frame.
- Coastline recovery that inverts the bundled plate carrée basemap to
  geographic coordinates, allowing reprojection without additional geometry.
- Quadtree index supporting viewport culling and pointer hit testing across
  the full 12,813-record mapped dataset.
- Screen-space density aggregation with area-proportional glyphs, majority
  domain fill and rarest-domain accent ring.
- Keyboard map interaction: arrow-key panning, `+`/`-` zoom, `0` reset and
  `Enter` to open the focused record.
- Parallel visually hidden focusable record list and an `aria-live` region,
  so the canvas layer is reachable by assistive technology.
- 85 unit tests for the map engine, executed by `validate.sh`.
- `pyproject.toml` with strict `mypy`, NumPy-convention docstring rules and a
  100 per cent coverage floor, statement and branch.
- `LICENSE`, `COMMERCIAL-LICENCE.md`, `CHANGELOG.md` and `docs/internal/`.

### Changed

- Added a component-level rights map for the generated facility/company data,
  retaining each source's attribution, licence scope and exact input digest.
  Original editorial contributions and source data retain separate terms.
- Restricted the public historical FusionBenchmark base to its six compilation
  fields for all 146 identities. The excluded Wikidata values and coordinate
  notes remain in separate original custody. An explicit complete-bundle
  selection validates nine frozen inputs before offline historical reproduction.
- Reconciled public validation, coverage and threat-model documentation with
  the current source selection and bounded independent security disposition.

- Industrial facility builds require an isolated candidate destination and
  verify all six complete source counts, scalar observations and stable IDs.
  Offline snapshots reproduce the dated catalogue without network access.

- Public repository catalogue acquisition now validates the complete paginated
  source before preparing a separate dated snapshot and output bundle. Failed
  writes and buffered closes preserve the prior destination and remove the
  partial temporary file.

- Reconciled the Atlas portfolio and presentation licence/publication boundary.
- Classified a downloaded Recaptcha interstitial as catalogue-only rather than
  article full text. Downloaded third-party PDF/ZIP custody remains local and
  outside Git pending source-specific rights and hosting review.

- Taxonomy audit extended to every entry, and its findings acted on. The 11 entries added after the
  first pass now carry audit records, so none is marked `not-yet-audited`.
  Findings recorded: two entries carry cross-assigned sources, one merges two
  physically distinct classes, one states an evidence scope that reads as an
  established reactor architecture rather than an established neutron source,
  one understates historical operation, and one duplicates a combination of
  two parent geometries. All five findings were then applied: the merged entry
  was split, giving 135 entries; sources were reassigned per entry; and the
  beam-target generator's evidence scope now states explicitly that it is an
  established neutron source making no net-energy claim.
- `add()` in the taxonomy source accepts per-entry source and evidence-scope
  overrides. Sources were previously inherited family-wide, which is how two
  entries came to cite a reference documenting a different technology.
- Facility map renders to canvas instead of one SVG `<circle>` per record.
- Default map projection is Equal Earth rather than plate carrée.
- `validate.sh` verifies its required tools before running and executes the
  map engine test suite.
- `browser-check.py` asserts canvas engine state, projection equal-area
  property, keyboard reachability and cluster record conservation.
- SPDX headers applied to all Python, shell and JavaScript sources.

### Security

- No credentials, tokens or keys are present in the repository.

- Retain 1,631 source-bound facility field assertions in schema 1.1.0, with
  per-field licences and capture dates. Distinguish published end use,
  feedstock and whole-plant fuel classification in search, details and exports.
  Frozen release validation does not depend on preparation fixtures.
