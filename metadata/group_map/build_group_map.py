#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# Atlas Reactorum — metadata/group_map/build_group_map.py
"""Build the SCPN Reactor Systems group map from its dated source snapshot.

The accepted source snapshot records, for every repository of the group, values
read from that repository's own files, from the public Python index and from
the public repository listing. This builder derives the project data file, the
public page from its template, that snapshot and from the retained
portfolio citations. It reads nothing else and reaches no network.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from collections.abc import Sequence
from pathlib import Path
from string import Template
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT = Path(__file__).with_name("source_snapshot.json")
CITATIONS = ROOT / "metadata/reactor_portfolio/links.v1.json"
GROUP = "SCPN-REACTOR-SYSTEMS"
ATLAS = "ATLAS-REACTORUM"
CHALLENGE = "challenges-competitions"
REGISTRY_OWNER = ("SCPN-PHASE-ORCHESTRATOR", "SCPN-SYSTEMS-INTEGRATION-AND-CONTROL")
OUTPUTS = {
    "data": Path("metadata/group_map/ecosystem_projects.json"),
    "page": Path("docs/ecosystem.md"),
}
FAMILIES = {
    "solver_library": "Solver libraries",
    "shared_kernel_library": "Shared kernel library",
    "fusion_device": "Fusion device cores",
    "fission_device": "Fission device scaffolds",
    "chemical_device": "Chemical and biochemical device scaffolds",
    "hybrid_composition": "Hybrid composition scaffolds",
    "catalogue": "Catalogue scaffold",
    "evidence_library": "Evidence library",
    "research_challenge": "Research challenges",
}
MANIFEST_FAMILY = {
    "reactor-domain.json": "fusion_device",
    "kernels-domain.json": "shared_kernel_library",
}
CITED_CATEGORY = {
    "fusion_device": "device",
    "shared_kernel_library": "shared_kernel_library",
    "solver_library": "solver_library",
}
KIND = {
    "solver_library": "package",
    "shared_kernel_library": "package",
    "evidence_library": "tool",
    "research_challenge": "tool",
}
MATURITIES = {"architecture_only", "computational_prototype"}
CLASSIFIERS = {
    "Development Status :: 2 - Pre-Alpha": "pre-alpha",
    "Development Status :: 3 - Alpha": "alpha",
    "Development Status :: 4 - Beta": "beta",
    "Development Status :: 5 - Production/Stable": "stable",
}
STATUS_ORDER = ("released", "under development", "architecture stage")
GROUP_TITLES = {
    "SC-NEUROMORPHIC-COMPUTING-SYSTEMS": "SC Neuromorphic Computing Systems",
    "SCPN-QUANTUM-COMPUTING-SYSTEMS": "SCPN Quantum Computing Systems",
    "SCPN-SYSTEMS-INTEGRATION-AND-CONTROL": "SCPN Systems Integration and Control",
}
TEMPLATE = Path(__file__).with_name("ecosystem_template.md.in")


def load_snapshot(path: Path) -> dict[str, Any]:
    """Read and admit the dated source snapshot of the group.

    Parameters
    ----------
    path : pathlib.Path
        Source snapshot envelope.

    Returns
    -------
    dict
        The unchanged envelope.

    Raises
    ------
    ValueError
        If the schema, group, capture date, count or project identities are not
        the ones this builder owns.
    """
    snapshot: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    if snapshot.get("schema") != "scpn.reactor-group-source-snapshot.v1":
        raise ValueError("source snapshot schema is not recognised")
    if snapshot.get("group") != GROUP:
        raise ValueError("source snapshot belongs to another group")
    try:
        dt.date.fromisoformat(str(snapshot.get("captured")))
    except ValueError as error:
        raise ValueError("source snapshot capture date is not a full ISO date") from error
    records = snapshot.get("records")
    if not isinstance(records, list) or snapshot.get("count") != len(records):
        raise ValueError("source snapshot count differs from its records")
    names = [record["project"] for record in records]
    if names != sorted(set(names)):
        raise ValueError("source snapshot projects are duplicated or unordered")
    if snapshot.get("supplementary_entries", []) not in ([], [CHALLENGE]):
        raise ValueError("source snapshot has unknown supplementary entries")
    return snapshot


def load_citations(path: Path) -> dict[str, str]:
    """Read the category of every project in the retained portfolio citations.

    Parameters
    ----------
    path : pathlib.Path
        Portfolio citation snapshot of this repository.

    Returns
    -------
    dict of str to str
        Cited category by project identifier.

    Raises
    ------
    ValueError
        If the citation snapshot does not belong to the group.
    """
    document: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    if document.get("owner_group") != GROUP:
        raise ValueError("portfolio citations belong to another group")
    return {record["project_id"]: record["category"] for record in document["records"]}


def family_of(record: dict[str, Any], cited: dict[str, str]) -> str:
    """Return the family a repository declares, checked against its citation.

    Parameters
    ----------
    record : dict
        One source snapshot record.
    cited : dict of str to str
        Cited category by project identifier.

    Returns
    -------
    str
        A key of ``FAMILIES``.

    Raises
    ------
    ValueError
        If the repository declares no family this builder knows, or its
        declaration disagrees with the retained citation.
    """
    name = record["project"]
    manifest = record["manifest"]
    if name == ATLAS and manifest is None and name not in cited:
        return "evidence_library"
    if name == CHALLENGE and manifest is None and name not in cited:
        return "research_challenge"
    if name not in cited:
        raise ValueError(f"{name} has no retained portfolio citation")
    if manifest is None:
        family = cited[name]
    else:
        family = MANIFEST_FAMILY.get(manifest["file"]) or manifest["category"]
    if family not in FAMILIES or family in {"evidence_library", "research_challenge"}:
        raise ValueError(f"{name} declares no known family")
    if CITED_CATEGORY.get(family, family) != cited[name]:
        raise ValueError(f"{name} family differs from its retained citation")
    return family


def _licence(record: dict[str, Any]) -> tuple[str, str]:
    licence = record["licence"]
    declared = {value for value in (licence["packaging"], licence["readme_spdx"]) if value}
    if len(declared) != 1:
        raise ValueError(f"{record['project']} states no single licence")
    source = "pyproject.toml [project].license" if licence["packaging"] else "README.md SPDX line"
    return declared.pop(), source


def _function(record: dict[str, Any], plans: dict[str, str]) -> tuple[str, str]:
    manifest = record["manifest"] or {}
    if manifest.get("device_family"):
        family = manifest["device_family"].replace("_", " ")
        return (
            f"Device-level description of the {family} family",
            f"{manifest['file']} device_family",
        )
    if manifest.get("boundary"):
        named = re.sub(
            r"\b[A-Z]\d+\b", lambda code: plans.get(code[0], code[0]), manifest["boundary"]
        )
        return named, f"{manifest['file']} boundary"
    if record["description"]:
        return record["description"], "pyproject.toml [project].description"
    raise ValueError(f"{record['project']} states no function")


def _device(manifest: dict[str, Any]) -> dict[str, Any] | None:
    if not manifest.get("device_family"):
        return None
    return {
        "device_family": manifest["device_family"],
        "confinement_family": manifest["confinement_family"],
        "configurations": manifest["configurations"],
        "implemented_capabilities": manifest["capabilities"],
    }


def _status(record: dict[str, Any], maturity: str | None) -> tuple[str, str]:
    index = record["index"]
    if record["project"] == CHALLENGE:
        doi = record.get("published_research_artifact")
        tag = record.get("publication_tag")
        if (
            record["hosting"]["visibility"] != "public"
            or not isinstance(doi, str)
            or not re.fullmatch(r"10\.\d{4,9}/[-._;()/A-Za-z0-9]+", doi)
            or not tag
            or tag != record.get("latest_release_tag")
            or not record["release_tags"]
        ):
            raise ValueError("challenge has no tagged public research archive")
        return "released", f"public research archive {doi} with tag {tag}"
    if index and record["release_tags"]:
        return "released", f"index entry {index['name']} {index['version']} with release tags"
    if maturity == "architecture_only":
        return "architecture stage", f"{record['manifest']['file']} evidence_maturity"
    if record["hosting"]["visibility"] == "public":
        return "under development", "public repository without a package release"
    raise ValueError(f"{record['project']} matches no status rule")


def _links(record: dict[str, Any]) -> list[dict[str, str]]:
    links: list[dict[str, str]] = []
    name = record["project"]
    for requirement in record["requirements"]:
        extra = requirement["extra"]
        kind = "optional interface" if extra else "package dependency"
        where = f"{name}/pyproject.toml line {requirement['line']}"
        links.append(
            {
                "to": requirement["to"],
                "to_group": requirement["to_group"],
                "kind": kind,
                "evidence": f"{where} (extra {extra})" if extra else where,
            }
        )
    pin = (record["manifest"] or {}).get("registry_pin")
    if pin:
        digest = pin["digest_sha256"][:12]
        links.append(
            {
                "to": REGISTRY_OWNER[0],
                "to_group": REGISTRY_OWNER[1],
                "kind": "pinned contract",
                "evidence": f"{name}/{record['manifest']['file']} spo_registry version "
                f"{pin['version']} digest {digest}",
            }
        )
    return links


def build_data(
    snapshot: dict[str, Any], cited: dict[str, str], source_sha256: str
) -> dict[str, Any]:
    """Derive the project data file from an admitted source snapshot.

    Parameters
    ----------
    snapshot : dict
        Admitted source snapshot envelope.
    cited : dict of str to str
        Cited category by project identifier.
    source_sha256 : str
        SHA-256 of the exact snapshot bytes the data are derived from.

    Returns
    -------
    dict
        Project data in the ``ecosystem-projects/1.0`` shape, with the group's
        declared evidence maturity and field sources beside it.

    Raises
    ------
    ValueError
        If a record lacks a licence, a function, a known family, a known
        evidence maturity or a status rule, or if the snapshot and the
        retained citations name different projects.
    """
    projects = []
    plans = {
        record["manifest"]["plan_id"]: record["project"]
        for record in snapshot["records"]
        if (record["manifest"] or {}).get("plan_id")
    }
    for record in snapshot["records"]:
        family = family_of(record, cited)
        manifest = record["manifest"] or {}
        maturity = manifest.get("evidence_maturity")
        if maturity is not None and maturity not in MATURITIES:
            raise ValueError(f"{record['project']} declares an unknown evidence maturity")
        function, function_source = _function(record, plans)
        licence, licence_source = _licence(record)
        visibility = record["hosting"]["visibility"]
        if visibility not in {"public", None}:
            raise ValueError(f"{record['project']} is neither public nor unpublished")
        status, status_where = _status(record, maturity)
        index = record["index"]
        classifier = CLASSIFIERS.get(record["classifier"])
        projects.append(
            {
                "name": record["project"],
                "family": family,
                "kind": KIND.get(family, "component"),
                "function": function,
                "function_source": function_source,
                "owning_groups": [GROUP],
                "primary_group": GROUP,
                "status": status,
                "status_source": {"where": status_where, "date": snapshot["captured"]},
                "version": {
                    "value": index["version"] if index else None,
                    "source": f"index entry {index['name']}" if index else None,
                },
                "source_version": record.get("source_version"),
                "repository_tag": record.get("latest_release_tag"),
                "research_artifact": (
                    {
                        "doi": record["published_research_artifact"],
                        "tag": record["publication_tag"],
                    }
                    if family == "research_challenge"
                    else None
                ),
                "maturity": {
                    "value": classifier,
                    "source": "pyproject.toml classifier" if classifier else None,
                },
                "declared_evidence_maturity": {"value": maturity, "source": manifest.get("file")},
                "device": _device(manifest),
                "repository": {
                    "hosted_in": record["project"],
                    "visibility": visibility or "not published",
                    "url": f"https://github.com/{record['hosting']['slug']}"
                    if visibility
                    else None,
                },
                "packages": [{"index": f"PyPI {index['name']}", "published": True}]
                if index
                else [],
                "licence": licence,
                "licence_source": licence_source,
                "commercial_licence_available": record["licence"]["commercial_line"] is not None,
                "links": _links(record),
            }
        )
    expected = set(cited) | {ATLAS} | set(snapshot.get("supplementary_entries", []))
    if {project["name"] for project in projects} != expected:
        raise ValueError("source snapshot and portfolio citations name different projects")
    return {
        "format": "ecosystem-projects/1.0",
        "group": GROUP,
        "as_of": snapshot["captured"],
        "source_snapshot": {"file": "source_snapshot.json", "sha256": source_sha256},
        "projects": projects,
    }


def _cell(text: str) -> str:
    text = re.sub(r"; ([a-z])", lambda match: ". " + match[1].upper(), text)
    text = text.replace("; ", ". ")
    text = re.sub(r"; ([a-z])", lambda match: ". " + match[1].upper(), text)
    return text.replace("|", "\\|")


def _name(project: dict[str, Any]) -> str:
    url = project["repository"]["url"]
    return f"[{project['name']}]({url})" if url else project["name"]


STATUS_LABELS = {
    "released": "Released",
    "under development": "In development",
    "architecture stage": "Scaffold",
}
CONFINEMENT_LABELS = {
    "magnetic_closed": "Closed magnetic confinement",
    "magnetic_open": "Open magnetic confinement",
    "self_magnetic": "Self-magnetic confinement",
    "electrostatic": "Electrostatic confinement",
    "beam_target": "Beam–target concepts",
    "inertial": "Inertial confinement",
    "magneto_inertial": "Magneto-inertial confinement",
    "hybrid": "Hybrid confinement",
    "extension": "Other fusion concepts",
}


def _project_row(project: dict[str, Any]) -> str:
    package = ""
    if project["packages"]:
        package = f"{project['packages'][0]['index']} {project['version']['value']}"
        maturity = project["maturity"]["value"]
        if maturity:
            package += f" ({maturity})"
    elif artifact := project["research_artifact"]:
        package = f"[Archive {artifact['tag']}](https://doi.org/{artifact['doi']})"
    elif project["source_version"]:
        package = f"Source {project['source_version']}"
    elif project["repository_tag"]:
        package = f"Repository {project['repository_tag']}"
    device = project["device"]
    function = _cell(project["function"]).rstrip(".") + "."
    if device:
        configurations = ", ".join(item.replace("_", " ") for item in device["configurations"])
        function = f"{CONFINEMENT_LABELS[device['confinement_family']]}."
        if configurations:
            function += f" Configurations include {_cell(configurations)}."
    declared = project["declared_evidence_maturity"]["value"]
    cells = (
        _name(project),
        function,
        STATUS_LABELS[project["status"]],
        project["repository"]["visibility"].capitalize(),
        declared.replace("_", " ").capitalize() if declared else "Unstated",
        package or "Unstated",
    )
    return "| " + " | ".join(cells) + " |"


def _project_tables(projects: list[dict[str, Any]]) -> str:
    lines = []
    for family, title in FAMILIES.items():
        members = [project for project in projects if project["family"] == family]
        if members:
            lines.extend(
                [
                    f"### {title} ({len(members)})",
                    "",
                    "| Project | Scope | Status | Repository | Declared evidence maturity | Version |",
                    "| --- | --- | --- | --- | --- | --- |",
                    *(_project_row(project) for project in members),
                    "",
                ]
            )
    return "\n".join(lines).rstrip()


def _declared_links(projects: list[dict[str, Any]]) -> str:
    lines = ["| From | To | Kind | Source |", "| --- | --- | --- | --- |"]
    grouped: dict[tuple[str, str, str], list[tuple[dict[str, Any], dict[str, str]]]] = {}
    for project in projects:
        for link in project["links"]:
            key = (link["to_group"], link["to"], link["kind"])
            grouped.setdefault(key, []).append((project, link))
    for (group, target, kind), entries in sorted(grouped.items()):
        destination = target if group == GROUP else f"{target} ({GROUP_TITLES[group]})"
        if len(entries) > 1 and all(p["family"] == "fusion_device" for p, _ in entries):
            parents = f"{len(entries)} fusion device cores"
            source = (
                "Per-core manifests"
                if kind == "pinned contract"
                else "Per-core package requirements"
            )
            lines.append(
                f"| {parents} | {destination} | {kind} | {source} in the project records |"
            )
            continue
        for project, link in entries:
            lines.append(
                f"| {project['name']} | {destination} | {kind} | {_cell(link['evidence'])} |"
            )
    return "\n".join(lines)


def render_page(data: dict[str, Any]) -> str:
    """Render the public map from the accepted template and project data."""
    projects = data["projects"]
    counts = ", ".join(
        f"{sum(project['status'] == status for project in projects)} {label}"
        for status, label in zip(
            STATUS_ORDER, ("released", "in development", "scaffolds"), strict=True
        )
    )
    licences = sorted({p["licence"] for p in projects})
    licence_summary = f"Every project states {' or '.join(licences)}."
    if all(p["commercial_licence_available"] for p in projects):
        licence_summary += " A commercial licence is available for each."
    return Template(TEMPLATE.read_text(encoding="utf-8")).substitute(
        as_of=data["as_of"],
        entry_count=len(projects),
        owning_count=sum(p["family"] != "research_challenge" for p in projects),
        counts=counts,
        project_tables=_project_tables(projects),
        declared_links=_declared_links(projects),
        licensing=licence_summary,
    )


def render(snapshot_path: Path, citations_path: Path) -> dict[str, str]:
    """Render every output of the group map from the given sources.

    Parameters
    ----------
    snapshot_path : pathlib.Path
        Dated source snapshot of the group.
    citations_path : pathlib.Path
        Retained portfolio citations of this repository.

    Returns
    -------
    dict of str to str
        Output text by output name: ``data`` and ``page``.

    Raises
    ------
    ValueError
        If either source is refused.
    """
    raw = snapshot_path.read_bytes()
    snapshot = load_snapshot(snapshot_path)
    data = build_data(snapshot, load_citations(citations_path), hashlib.sha256(raw).hexdigest())
    return {
        "data": json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        "page": render_page(data),
    }


def main(argv: Sequence[str] | None = None) -> int:
    """Check the accepted outputs or write a separate candidate bundle.

    Parameters
    ----------
    argv : sequence of str, optional
        Command-line arguments; the process arguments when omitted.

    Returns
    -------
    int
        Zero when the accepted outputs equal the rendered bytes or the bundle
        was written, one when a source is refused, an accepted output differs
        or the destination lies inside the repository.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SNAPSHOT)
    parser.add_argument("--citations", type=Path, default=CITATIONS)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--output-dir", type=Path)
    arguments = parser.parse_args(argv)
    try:
        rendered = render(arguments.source, arguments.citations)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"REFUSED: {error}", file=sys.stderr)
        return 1
    if arguments.check:
        differing = [
            str(path)
            for name, path in OUTPUTS.items()
            if not (ROOT / path).is_file()
            or (ROOT / path).read_text(encoding="utf-8") != rendered[name]
        ]
        if differing:
            print("REFUSED: accepted outputs differ: " + ", ".join(differing), file=sys.stderr)
            return 1
        print(f"CHECK PASSED\tprojects\t{len(json.loads(rendered['data'])['projects'])}")
        return 0
    destination = arguments.output_dir.resolve()
    if not destination.is_dir() or destination == ROOT or ROOT in destination.parents:
        print(
            "REFUSED: output directory must exist outside the accepted repository", file=sys.stderr
        )
        return 1
    for name, path in OUTPUTS.items():
        (destination / path.name).write_text(rendered[name], encoding="utf-8")
    print(f"Wrote {len(OUTPUTS)} files to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
