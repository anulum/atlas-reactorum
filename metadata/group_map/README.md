<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
Atlas Reactorum — group map contract
-->

# SCPN Reactor Systems group map

This directory holds the data behind the public
[group and project map](../../docs/ecosystem.md) of the SCPN Reactor Systems
Research Group. The atlas hosts the map as a navigation page
([ADR 0002](../../docs/adr/0002-group-and-project-map.md)). It owns none of the
projects on it and validates none of their statements.

| File | Role |
| --- | --- |
| `source_snapshot.json` | Dated source snapshot: one record per group repository or supplementary research entry. |
| `ecosystem_projects.json` | Project data derived from the snapshot, one entry per project. |
| `build_group_map.py` | Offline builder of the project data and of the page. |
| `ecosystem_template.md.in` | Public text and references to the reviewed figures, written relative to `docs/` where the page is rendered. |

## What a snapshot record holds

Each record holds only values read on the capture date from a named place:

- the repository's own files at the recorded commit: `pyproject.toml`
  (package name, description, licence, development-status classifier,
  requirements on other projects with their line, source version), the SPDX line and the
  commercial-licence line of `README.md`, and the repository's manifest
  (`reactor-domain.json`, `kernels-domain.json` or `project-boundary.json`:
  declared evidence maturity, family, configurations, number of listed
  capabilities, registry pin);
- the public Python index: whether the package exists there, and its latest
  version;
- the public repository listing of the hosting account: whether a public
  repository of that name exists. The supplementary challenge row records the
  public release tag and DOI from the challenge repository.

The collector runs outside this repository, because it reads the group's other
repositories. The recorded commit is the local canonical commit on the capture
date; a public link does not imply that this exact commit was published.

## How the project data are derived

`build_group_map.py` reads the snapshot the retained
[portfolio citations](../reactor_portfolio/README.md), and the page template. It
refuses a snapshot outside the cited set plus Atlas Reactorum and the admitted
challenge collection, a project
without a single stated licence, an unknown evidence maturity or family, and a
family that disagrees with the citation.

The status word follows three rules, in this order:

1. a package on the public index and at least one release tag, or a tagged public research archive for the challenge: `released`;
2. the manifest declares `architecture_only`: `architecture stage`;
3. a public repository otherwise: `under development`.

A project that matches no rule is refused; no status is guessed.

A scaffold's scope is its manifest's boundary sentence. Where that sentence
names another scaffold by its plan identifier, the builder writes the project
that the snapshot records under that identifier. The page formats source text for display.

The file follows the format `ecosystem-projects/1.0` shared by the groups of
the ecosystem. Beside the shared fields it carries what this group's
repositories state about themselves:
`declared_evidence_maturity`, `device` (family, confinement family,
configurations, number of listed capabilities), `family`, and the source of the
function and licence fields.

## Commands

```bash
python3 metadata/group_map/build_group_map.py --check
python3 metadata/group_map/build_group_map.py --output-dir /absolute/outside/directory
```

`--check` compares the accepted project data and page with the bytes rendered
from the accepted snapshot. `--output-dir` writes a candidate bundle into an
existing directory outside this repository; accepted files are never
rewritten by the builder. Review a candidate, then replace the accepted files together with the snapshot and
template they were rendered from. Keep the SVGs under `docs/assets/` in agreement
with the inventory and prose.

## What the map does not establish

- A status or a declared evidence maturity is the repository's own statement
  on the capture date. It is not a validation of physics, accuracy, safety or
  readiness by this atlas or by the group.
- The number of listed capabilities is a count of manifest entries, not a
  measure of what they compute.
- Counts on the page are computed for the capture date. They are not totals
  or targets.
- The declarations table traces confirmed relationships to their source files.
  The prose and overview diagram label intended exchanges explicitly. An optional interface or
  a pinned registry version is not a hard dependency.
- Unpublished repositories are named as local scaffolds. Naming them grants
  no registration, configuration identifier or publication.


## Architectural outlook in the public map

The target-design section is dated separately from the captured software and publication inventory. Its interface matrix counts distinct directed pairs between owning repositories, grouped by the supplier and receiver families in the portfolio. Each pair contributes one to a cell regardless of the number of operations it carries. The equivalent Markdown table is included below the figure for text readers.

When the proposed assignments change, update the dated matrix, table and total together. Preserve the distinction between a proposed connection and an accepted operation. The design-cycle and world-model lineage figures describe the intended workflow; neither changes a repository’s dated inventory status.
