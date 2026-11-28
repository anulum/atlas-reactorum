<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
ATLAS REACTORUM — SCPN Reactor Systems group and project map
-->

# SCPN Reactor Systems

SCPN Reactor Systems develops software and evidence for studying reactor and process systems. This map helps researchers find a model or dataset, software teams find a stable interface, and reviewers distinguish a runnable calculation from evidence that supports a physical claim.

The snapshot dated **$as_of** covers **$entry_count entries**. It includes $owning_count owning repositories. The challenge collection occupies one supplementary entry, alongside those repositories. The [project records](../metadata/group_map/ecosystem_projects.json) identify the sources behind the inventory. The [map contract](../metadata/group_map/README.md) explains how those records are built and checked.

## Where to start

- **Study the evidence.** Start with [Atlas Reactorum](https://github.com/anulum/atlas-reactorum) and its [portfolio citations](../metadata/reactor_portfolio/README.md). Follow a specific source, comparison and stated scope before relying on a result.
- **Run a model.** Start with [SCPN-FUSION-CORE](https://github.com/anulum/scpn-fusion-core) for tokamak research or [SCPN-MIF-CORE](https://github.com/anulum/scpn-mif-core) for magneto-inertial research. Read the project's install instructions and the evidence for the exact operation.
- **Reproduce a public comparison.** Use the [Fusion Equilibrium Challenge reproduction package](https://github.com/anulum/fusion-equilibrium-challenge) for its separately documented task, data splits and metrics.

## Portfolio by family

![The reactor portfolio grouped into foundations, fusion devices, fission concepts, chemical and biological processes, hybrid systems, a catalogue and a challenge collection.](assets/ecosystem-reactor-families.svg)

$counts.

| Status | Meaning in this map |
| --- | --- |
| Released | A tagged distribution on the public package index or a tagged public research archive. |
| In development | A public project has source, a description or a computational prototype under development. |
| Scaffold | The owner declares an architecture boundary. Tooling or reference records may exist within that boundary. |
| Planned name | A name has no repository or implementation record. There are no such entries in this repository snapshot. |

The version column identifies the published package or tagged research archive when available. A source version identifies the development checkout declaration. The validation reports describe what the evidence supports for each project.

$project_tables

## What the parts own

![Architecture layers connect dated case inputs to project-owned solvers and predictors, optional shared kernels, and a separately qualified evidence and consuming layer.](assets/ecosystem-core-architecture.svg)

**Atlas Reactorum** presents reactor-family, source and claim records for navigation. Project owners keep authority over their configurations, methods, evidence and releases. The phase orchestrator owns its registry, and Studio owns its catalogue and receiving contracts. A citation in Atlas supplies provenance and a route to the owner. [Atlas map decision](adr/0002-group-and-project-map.md).

**Device and process cores** own their case definitions, supported inputs, units, coordinates, applicability and solver or predictor claims. A core can depend on Reactor Kernels for reusable numerical or geometry operations. The case owner still qualifies the selected version, host and exact public operation. Coupled systems define additional port, time support and conservation evidence for the joined case.

**Shared evidence and manifests** carry configuration, source and method identity, artifact digests, scope and disposition. Registry pins are data contracts. Studio capability manifests and evidence bundles are receiving contracts where the owning project declares them. A comparison needs the selected reference, metric and limits alongside its execution record. [Studio Platform](https://github.com/anulum/scpn-studio-platform) · [Phase Orchestrator](https://github.com/anulum/scpn-phase-orchestrator) · [Reactor Kernels](https://github.com/anulum/scpn-reactor-kernels).

## Cross-group contracts

![Reactor Systems supplies different kinds of interfaces to Integration and Control, Discovery and Experimentation, Quantum, Neuromorphic, and Agentic Coordination. Relationships distinguish package links, data contracts, and intended exchanges.](assets/ecosystem-group-contracts.svg)

| Group | Confirmed or proposed relation | What a consumer needs |
| --- | --- | --- |
| Systems Integration and Control | The phase registry provides pinned configuration data. FUSION and MIF declare optional Studio integration, and MIF declares optional SCPN Control integration. FUSION also owns its internal closed-loop controller workflows. | Exact supported schema and package origin, sign and units, observations and commands, and independent evidence for any claimed control effect. |
| Scientific Discovery and Experimentation | Intended use through adapters for simulators, independently specified reference solvers or oracles, and curated datasets. | Source and version, case and method, data rights, physical units and support, and a benchmark or experiment scoped to the claimed task. |
| Quantum Computing Systems | MIF declares optional SCPN Quantum Control integration. | An eligible installed profile and evidence for the specific optional operation before attributing a result to it. |
| Neuromorphic Computing Systems | MIF declares optional SC-NeuroCore integration. | Versioned representation and timing at the boundary, and separate software, hardware and experimental evidence. |
| Agentic Coordination and Assurance | Intended use for coordinating work, reviewing provenance and handing over evidence. | Authorized task and artefact identities. Coordination metadata does not certify a model or supply experimental observations. |

The following rows come from the declarations in the snapshot. This inventory lists package requirements, optional dependencies and registry pins separately from physical data or live measurement streams.

$declared_links

## What has improved since 12 October

- The [Fusion Equilibrium Challenge package](https://github.com/anulum/fusion-equilibrium-challenge) now has its own entry and separates development-fold scores, final-submission identity and physics diagnostics. It provides a reproducible, task-bounded reference alongside the owning reactor projects.
- [FUSION](https://github.com/anulum/scpn-fusion-core/blob/main/CHANGELOG.md) publishes versioned equilibrium and control software, including explicit accepted and open numerical validation lanes. Public release status is recorded independently from the scope of the benchmark results.
- Shared [Reactor Kernels](https://github.com/anulum/scpn-reactor-kernels/blob/main/VALIDATION.md) keeps numerical, geometry and native checks close to the implementation. Core-local cases identify which shared operations and revisions they actually depend on.
- Atlas reports publisher-source drift as its own observation. Publication checks read the retained, validated evidence instead of treating a current publisher response as a substitute. [Atlas validation scope](../VALIDATION.md).

## Evidence by claim

| Claim | Evidence required | Status at the snapshot |
| --- | --- | --- |
| A package can be obtained and its supported interface exercised. | Release artefact, exact interpreter and dependencies, and a clean installed command or API observation. | **Partial across the group.** The inventory records the indexed solver packages. Development and scaffold rows need their own installation evidence. [FUSION on PyPI](https://pypi.org/project/scpn-fusion/) · [MIF on PyPI](https://pypi.org/project/scpn-mif-core/). |
| A numerical operation agrees with a reference on a stated case. | Exact case, method, reference, metric, tolerance and reproducible outputs. | **Qualified for selected documented comparisons.** Kernel closed-form controls and selected FUSION operator, equilibrium and reduced-order checks have their own bounds and receipts. [Kernels validation](https://github.com/anulum/scpn-reactor-kernels/blob/main/VALIDATION.md) · [FUSION validation](https://github.com/anulum/scpn-fusion-core/blob/main/VALIDATION.md). |
| A predictor generalizes on a held-out reconstruction task. | Frozen model and input sets, split identity, independent scoring and a defined applicability domain. | **Partial.** The challenge package records development-fold DIII-D and MAST scores and identifies a separate final submission. Use the scores only for the documented task and split. [Challenge result and controls](https://github.com/anulum/fusion-equilibrium-challenge#result). |
| Results agree with a specified facility experiment. | Authorized facility observations, calibration, configuration, uncertainties and a traceable comparison at an exact operating point. | **Partial evidence in selected research records.** Facility-derived challenge inputs support task-specific scoring. The FUSION Golden Base disturbance traces cited in its validation notes are synthetic DIII-D-like profiles. The map establishes no facility qualification. [FUSION data provenance](https://github.com/anulum/scpn-fusion-core/blob/main/VALIDATION.md#diii-d-shot-provenance). |
| A coupled design conserves quantities and closes feedback. | Qualified component ports, common time support, units and sign, inventory and residuals, and an independent joint reference for that exact case. | **None established at group level.** The prototypes, planning boundaries and source references describe where to collect that evidence. |
| A result is suitable for certified or operational use. | Applicable independent qualification and operating authority for the exact system, site and limits. | **None established by this map.** The project-specific validation and authorization records govern any such use. |

## Development roadmap

![Development gates proceed from a dated source and design boundary to installed operation, independent reference agreement, qualified integration, and separately authorized use.](assets/ecosystem-development-gates.svg)

| Step | Deliverable | Gate |
| --- | --- | --- |
| Settle source and design | Case, applicability, source, rights, solver and predictor ownership. | Owner review of the exact model and versioned input and output contracts. |
| Build and install | Reproducible software and native artefacts for the selected targets. | Clean installation, dependency consistency, supported public operation, parity where applicable and bounded failure behaviour. |
| Compare with references | Replays with cited benchmark, analytical or authorized experiment inputs. | Independent method and agreed metric, uncertainty and acceptance threshold for the exact scope. |
| Integrate and reproduce | Versioned adapters, coupled-system tests, consumed data lineage and a package another group can inspect. | Exact receiving and producer evidence, compatible scope and independent review of coupling and recovery. |
| Admit a new use | Auditable scope, operating conditions, permissions and owner disposition. | The competent owner or authority accepts that exact use. |

## Licensing and sources

$licensing

Software, datasets, facility records and third-party papers retain their respective terms. Follow the owning repository, release and dataset source before redistributing an artefact.

- [Snapshot and renderer contract](../metadata/group_map/README.md)
- [Atlas portfolio citations](../metadata/reactor_portfolio/README.md)
- [Fusion Equilibrium Challenge archived research record](https://doi.org/10.5281/zenodo.23480092)
