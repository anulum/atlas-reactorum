# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# Atlas Reactorum — tests/test_release_rebuild.py
"""Exercise the real release pipeline with complete portable Atlas sources."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta
from hashlib import sha256
from pathlib import Path
from threading import Thread

import pytest

from tools.rebuild import PRODUCTS, copy_source, repository_files, reproduce, snapshot

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def release_baseline(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Build the complete actual release in an owned candidate tree.

    Parameters
    ----------
    tmp_path_factory : pytest.TempPathFactory
        Session-owned temporary parent for the copied public source tree.

    Returns
    -------
    pathlib.Path
        Baseline whose seven native producers succeeded with a fixed inventory
        epoch and whose thirteen presentation payloads match the checkout.
    """
    root = tmp_path_factory.mktemp("atlas-release") / "source"
    copy_source(ROOT, root)
    env = {**os.environ, "SOURCE_DATE_EPOCH": "1790782681", "PYTHONDONTWRITEBYTECODE": "1"}
    for command in (
        ["node", "04_interactive_presentation/scripts/export_taxonomy.cjs"],
        ["node", "04_interactive_presentation/scripts/evidence_history.cjs", "--build", "."],
        [
            sys.executable,
            "05_global_reactor_map/imports/power_units/official_source_enrichment/build_power_projection.py",
            "05_global_reactor_map/imports/power_units/power_reactor_units.tsv",
            "05_global_reactor_map/imports/power_units/official_source_enrichment",
        ],
        [sys.executable, "04_interactive_presentation/scripts/build_datasets.py"],
        [sys.executable, "metadata/map_basemap/build.py"],
        [sys.executable, "metadata/coverage_audit/build_coverage.py"],
        ["/usr/bin/bash", "metadata/build_inventory.sh"],
    ):
        result = subprocess.run(command, cwd=root, env=env, capture_output=True, timeout=600)
        assert result.returncode == 0, result.stderr.decode()
    # Only the provenance label was stale: actual record payloads remain exact.
    for product in PRODUCTS[:13]:
        assert (root / product).read_bytes() == (ROOT / product).read_bytes()
    return root


@pytest.fixture
def release_candidate(release_baseline: Path, tmp_path: Path) -> Path:
    """Copy a complete reviewed baseline before each negative mutation.

    Parameters
    ----------
    release_baseline : pathlib.Path
        Session baseline built by the actual release producers.
    tmp_path : pathlib.Path
        Test-owned directory; each mutation receives a separate copy.

    Returns
    -------
    pathlib.Path
        Writable candidate with all accepted products and their source inputs.
    """
    root = tmp_path / "candidate"
    shutil.copytree(release_baseline, root)
    return root


def test_real_release_api_creates_all_products_and_preserves_candidate(
    release_baseline: Path, tmp_path: Path
) -> None:
    """Reproduce all accepted products and remove the owned build tree without source changes."""
    before = snapshot(release_baseline)
    assert reproduce(release_baseline, tmp_path) == []
    assert snapshot(release_baseline) == before
    assert list(tmp_path.iterdir()) == []


def test_default_platform_workspace_reproduces_actual_release(release_baseline: Path) -> None:
    """Use the configured platform temporary parent to reproduce the complete real baseline."""
    assert reproduce(release_baseline) == []


@pytest.mark.parametrize("product", PRODUCTS)
def test_each_missing_accepted_product_refuses_without_a_build(
    release_candidate: Path, tmp_path: Path, product: Path
) -> None:
    """Refuse each absent release product before allocating a build or changing other files."""
    (release_candidate / product).unlink()
    before = snapshot(release_candidate)
    assert reproduce(release_candidate, tmp_path) == [
        f"reproducibility: missing accepted product {product}"
    ]
    assert snapshot(release_candidate) == before
    assert list(tmp_path.glob("atlas-rebuild-*")) == []


def test_corrupted_accepted_javascript_is_detected_by_real_export(
    release_candidate: Path, tmp_path: Path
) -> None:
    """Detect a changed accepted wrapper by comparing it with the actual regenerated export."""
    product = Path("04_interactive_presentation/data/taxonomy-audit.js")
    with (release_candidate / product).open("ab") as handle:
        handle.write(b"\n")
    before = snapshot(release_candidate)
    assert f"reproducibility: product changed {product}" in reproduce(release_candidate, tmp_path)
    assert snapshot(release_candidate) == before


def test_unimported_current_source_cannot_be_replaced_by_retained_history(
    release_candidate: Path, tmp_path: Path
) -> None:
    """Refuse a journal whose latest explicit observation differs from the real exporter."""
    source = release_candidate / "04_interactive_presentation/data/taxonomy-evidence-profiles.json"
    document = json.loads(source.read_text())
    document["records"][0]["parameters"][0]["reason"] += " Controlled source update."
    changed = tmp_path / "changed-profiles.json"
    changed.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n")
    journal = release_candidate / "metadata/evidence_history/history.json"
    successor = tmp_path / "successor-history.json"
    retained = json.loads(journal.read_text())
    observed_at = datetime.fromisoformat(retained["imports"][-1]["observed_at"])
    node = shutil.which("node")
    assert node is not None
    result = subprocess.run(
        [
            node,
            str(release_candidate / "04_interactive_presentation/scripts/evidence_history.cjs"),
            "--import",
            str(journal),
            str(changed),
            (observed_at + timedelta(days=1))
            .isoformat(timespec="milliseconds")
            .replace("+00:00", "Z"),
            str(successor),
        ],
        capture_output=True,
        timeout=600,
    )
    assert result.returncode == 0, result.stderr.decode()
    shutil.copy2(successor, journal)
    before = snapshot(release_candidate)
    assert "reproducibility: history exited 2" in reproduce(release_candidate, tmp_path)
    assert snapshot(release_candidate) == before


def test_missing_real_node_exporter_fails_and_reports_every_uncreated_product(
    release_candidate: Path, tmp_path: Path
) -> None:
    """Report native exporter failure and every uncreated product when its source is missing."""
    (release_candidate / "04_interactive_presentation/scripts/export_taxonomy.cjs").unlink()
    failures = reproduce(release_candidate, tmp_path)
    assert "reproducibility: taxonomy exited 1" in failures
    assert all(f"reproducibility: product was not created {path}" in failures for path in PRODUCTS)


@pytest.mark.parametrize("receipt", ["", "Atlas\nGenerated (UTC): invalid\n"])
def test_invalid_actual_inventory_receipt_fails_closed(
    release_candidate: Path, tmp_path: Path, receipt: str
) -> None:
    """Refuse an absent or malformed recorded build epoch instead of substituting the clock."""
    (release_candidate / "metadata/validation_report.txt").write_text(receipt)
    assert reproduce(release_candidate, tmp_path) == [
        "reproducibility: source, workspace or build receipt cannot be read"
    ]


@pytest.mark.parametrize("timeout", [0.0, -1.0, float("nan"), float("inf")])
def test_invalid_timeout_cannot_disable_process_bound(
    release_baseline: Path, tmp_path: Path, timeout: float
) -> None:
    """Reject zero, negative and nonfinite deadlines before starting a native builder."""
    assert reproduce(release_baseline, tmp_path, timeout=timeout) == [
        "reproducibility: timeout must be positive"
    ]


def test_real_node_timeout_cleans_only_owned_tree(release_baseline: Path, tmp_path: Path) -> None:
    """Bound the actual Node process and clean its build tree while preserving accepted bytes."""
    before = snapshot(release_baseline)
    assert reproduce(release_baseline, tmp_path, timeout=1e-9) == [
        "reproducibility: builder timed out"
    ]
    assert snapshot(release_baseline) == before
    assert list(tmp_path.iterdir()) == []


def test_workspace_inside_candidate_is_refused(release_baseline: Path) -> None:
    """Reject a temporary parent inside the baseline so build cleanup cannot remove source."""
    assert reproduce(release_baseline, release_baseline / "metadata") == [
        "reproducibility: workspace must be outside the candidate"
    ]


def test_missing_workspace_and_missing_root_fail_closed(
    release_baseline: Path, tmp_path: Path
) -> None:
    """Refuse either missing input root without falling back to another candidate or workspace."""
    message = ["reproducibility: source, workspace or build receipt cannot be read"]
    assert reproduce(release_baseline, tmp_path / "absent") == message
    assert reproduce(tmp_path / "absent", tmp_path) == message


def test_owned_symlink_is_refused_without_following_it(
    release_candidate: Path, tmp_path: Path
) -> None:
    """Reject an owned alias even when it targets a readable file within the candidate."""
    (release_candidate / "README-alias.md").symlink_to(release_candidate / "README.md")
    assert reproduce(release_candidate, tmp_path) == [
        "reproducibility: source, workspace or build receipt cannot be read"
    ]


def test_walk_reports_unreadable_directory_and_prunes_private_environment_links(
    release_candidate: Path, tmp_path: Path
) -> None:
    """Surface unreadable roots while omitting private records, environment links and coverage data.

    The copied candidate remains reproducible; a private-tree omission must
    not prevent its public inputs from reaching the native build.
    """
    with pytest.raises(OSError):
        list(repository_files(tmp_path / "absent"))
    (release_candidate / ".venv").symlink_to(tmp_path / "absent", target_is_directory=True)
    private = release_candidate / "docs/internal"
    private.mkdir(parents=True)
    (private / "not-public.md").write_text("Private continuity is not release content.\n")
    (release_candidate / ".coverage.test").write_bytes(b"coverage transient")
    assert not any(
        ".venv" in path.parts or "internal" in path.parts or path.name.startswith(".coverage")
        for path in repository_files(release_candidate)
    )
    assert reproduce(release_candidate, tmp_path) == []


def test_concurrent_candidate_and_stage_edits_are_detected(
    release_candidate: Path, tmp_path: Path
) -> None:
    """Detect real concurrent candidate changes, staged-input edits and undeclared build outputs.

    The writer waits for the actual coverage producer's output before changing
    files, so all three refusal assertions cross the real build boundary.
    """
    events: list[str] = []

    def edit_after_real_coverage_report() -> None:
        deadline = time.monotonic() + 600
        while time.monotonic() < deadline:
            stages = list(
                tmp_path.glob("atlas-rebuild-*/source/metadata/coverage_audit/COVERAGE.md")
            )
            if stages:
                stage = stages[0].parents[2]
                (stage / "README.md").write_text("Concurrent editorial update.\n")
                shutil.copy2(release_candidate / "README.md", stage / "additional-release-note.md")
                with (release_candidate / "README.md").open("a") as handle:
                    handle.write("\nConcurrent editorial update.\n")
                events.append("edited")
                return
            time.sleep(0.005)

    writer = Thread(target=edit_after_real_coverage_report)
    writer.start()
    try:
        failures = reproduce(release_candidate, tmp_path)
    finally:
        writer.join(timeout=600)
    assert not writer.is_alive()
    assert events == ["edited"]
    assert "reproducibility: candidate changed during verification" in failures
    assert "reproducibility: staged input changed README.md" in failures
    assert "reproducibility: undeclared build output additional-release-note.md" in failures


def test_native_inventory_honours_epoch_and_refuses_invalid_epoch(
    release_candidate: Path,
) -> None:
    """Reject an invalid epoch without writes and reproduce the baseline with its original epoch."""
    before = snapshot(release_candidate)
    result = subprocess.run(
        ["/usr/bin/bash", "metadata/build_inventory.sh"],
        cwd=release_candidate,
        env={**os.environ, "SOURCE_DATE_EPOCH": "invalid"},
        capture_output=True,
        timeout=600,
    )
    assert result.returncode == 1
    assert snapshot(release_candidate) == before
    result = subprocess.run(
        ["/usr/bin/bash", "metadata/build_inventory.sh"],
        cwd=release_candidate,
        env={**os.environ, "SOURCE_DATE_EPOCH": "1790782681"},
        capture_output=True,
        timeout=600,
    )
    assert result.returncode == 0
    assert snapshot(release_candidate) == before


@pytest.mark.parametrize(
    "section",
    [
        "01_nuclear",
        "02_chemical_biochemical",
        "03_hybrid_emerging",
        "04_interactive_presentation",
    ],
)
def test_every_published_checksum_list_holds_for_its_section(section: str) -> None:
    """Each list names every file of its section, once, with the present digest."""
    listed = {}
    for row in (ROOT / section / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, _, name = row.partition("  ")
        assert name not in listed
        listed[name] = digest
    assert listed == {
        f"./{path.relative_to(ROOT / section).as_posix()}": sha256(path.read_bytes()).hexdigest()
        for path in repository_files(ROOT / section)
        if path.name != "SHA256SUMS"
    }


def test_a_local_site_build_changes_no_product(release_candidate: Path) -> None:
    """A documentation build beside the sources is neither counted nor compared."""
    before = snapshot(release_candidate)
    site = release_candidate / "build" / "site"
    site.mkdir(parents=True)
    (site / "index.html").write_text("<title>local</title>", encoding="utf-8")
    shutil.copyfile(release_candidate / "README.md", site / "README.md")
    result = subprocess.run(
        ["/usr/bin/bash", "metadata/build_inventory.sh"],
        cwd=release_candidate,
        env={**os.environ, "SOURCE_DATE_EPOCH": "1790782681"},
        capture_output=True,
        timeout=600,
    )
    assert result.returncode == 0, result.stderr.decode()
    assert snapshot(release_candidate) == before
    nested = release_candidate / "metadata" / "build"
    nested.mkdir()
    (nested / "note.md").write_text("content", encoding="utf-8")
    assert nested / "note.md" in set(repository_files(release_candidate))


def _collating_locale() -> str | None:
    """Return an installed locale whose collation differs from byte order, if one exists.

    Returns
    -------
    str or None
        Locale name that sorts ``a`` before ``B``, or ``None`` when only byte-order
        locales are installed.
    """
    listed = subprocess.run(
        ["/usr/bin/locale", "-a"], capture_output=True, text=True, timeout=600, check=False
    ).stdout.split()
    for name in listed:
        if not name.lower().endswith(("utf8", "utf-8")) or name.lower().startswith(("c.", "posix")):
            continue
        ordered = subprocess.run(
            ["/usr/bin/sort"],
            input="B-probe\na-probe\n",
            env={**os.environ, "LC_ALL": name},
            capture_output=True,
            text=True,
            timeout=600,
            check=False,
        ).stdout.split()
        if ordered == ["a-probe", "B-probe"]:
            return name
    return None


def test_native_inventory_orders_checksums_by_bytes_under_any_caller_locale(
    release_candidate: Path,
) -> None:
    """Write identical checksum and duplicate products under byte order and a collating locale."""
    for name in ("B-collation-probe.md", "a-collation-probe.md"):
        (release_candidate / "metadata" / name).write_text("collation probe\n", encoding="utf-8")
    products = ("metadata/SHA256SUMS", "metadata/duplicate_files.tsv")
    outputs = []
    for locale_name in ("C.UTF-8", _collating_locale() or "C.UTF-8"):
        result = subprocess.run(
            ["/usr/bin/bash", "metadata/build_inventory.sh"],
            cwd=release_candidate,
            env={**os.environ, "SOURCE_DATE_EPOCH": "1790782681", "LC_ALL": locale_name},
            capture_output=True,
            timeout=600,
        )
        assert result.returncode == 0, result.stderr.decode()
        outputs.append([(release_candidate / product).read_bytes() for product in products])
    assert outputs[0] == outputs[1]
    checksums = outputs[0][0].decode()
    assert checksums.index("metadata/B-collation-probe.md") < checksums.index(
        "metadata/a-collation-probe.md"
    )
    assert (
        "./metadata/B-collation-probe.md | ./metadata/a-collation-probe.md"
        in outputs[0][1].decode()
    )


def test_named_pipe_is_refused_before_reading_source_bytes(
    release_candidate: Path, tmp_path: Path
) -> None:
    """Refuse a real unfinished FIFO before traversal can block on reading it."""
    os.mkfifo(release_candidate / "unfinished-input.tsv")
    assert reproduce(release_candidate, tmp_path) == [
        "reproducibility: source, workspace or build receipt cannot be read"
    ]


def test_public_directory_named_internal_is_not_treated_as_private(
    release_candidate: Path,
) -> None:
    """Keep metadata/internal in the public inventory; only docs/internal has private custody."""
    path = release_candidate / "metadata/internal/README.md"
    path.parent.mkdir()
    shutil.copy2(release_candidate / "README.md", path)
    assert path in set(repository_files(release_candidate))


def test_public_source_copy_preserves_catalogue_directories_and_refuses_symlinks(
    release_candidate: Path, tmp_path: Path
) -> None:
    """Copy real catalogue contents without release products and reject an owned source alias."""
    source = tmp_path / "public-source-copy"
    copy_source(release_candidate, source)
    assert (source / "02_chemical_biochemical/01_ideal_flow_batch_cstr_pfr").is_dir()
    guide = Path("02_chemical_biochemical/01_ideal_flow_batch_cstr_pfr/README.md")
    assert (source / guide).read_bytes() == (release_candidate / guide).read_bytes()
    assert not any((source / product).exists() for product in PRODUCTS)
    (release_candidate / "README-alias.md").symlink_to(release_candidate / "README.md")
    with pytest.raises(OSError, match="symlink"):
        copy_source(release_candidate, tmp_path / "refused-source-copy")


@pytest.mark.parametrize("entrypoint", ["make", "preflight"])
@pytest.mark.parametrize("explicit_selector", [False, True])
def test_selected_full_python_overrides_real_stdlib_only_ambient_python(
    release_candidate: Path, tmp_path: Path, entrypoint: str, explicit_selector: bool
) -> None:
    """Use both public builders with a real dependency-free ambient interpreter."""
    ambient = tmp_path / "stdlib-environment"
    created = subprocess.run(
        [sys.executable, "-m", "venv", "--without-pip", str(ambient)],
        capture_output=True,
        timeout=600,
    )
    assert created.returncode == 0, created.stderr.decode()
    dependency = subprocess.run(
        [str(ambient / "bin/python"), "-c", "import jsonschema"],
        capture_output=True,
        timeout=600,
    )
    assert dependency.returncode != 0 and b"ModuleNotFoundError" in dependency.stderr
    environment = {
        **os.environ,
        "PATH": str(ambient / "bin") + os.pathsep + os.environ["PATH"],
        "SOURCE_DATE_EPOCH": "1790782681",
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    environment.pop("ATLAS_PYTHON", None)
    if explicit_selector:
        environment["ATLAS_PYTHON"] = sys.executable
    command = (
        ["make", "build", "VENV=" + str(Path(sys.executable).parent.parent)]
        if entrypoint == "make"
        else [
            sys.executable,
            str(ROOT / "tools/preflight.py"),
            "--root",
            str(release_candidate),
            "--check",
            "reproducibility",
        ]
    )
    before = snapshot(release_candidate)
    result = subprocess.run(
        command, cwd=release_candidate, env=environment, capture_output=True, timeout=600
    )
    assert result.returncode == 0, result.stderr.decode() + result.stdout.decode()
    assert snapshot(release_candidate) == before


@pytest.mark.parametrize("entrypoint", ["make", "preflight"])
def test_explicit_unavailable_python_selector_refuses_and_preserves_accepted_products(
    release_candidate: Path, tmp_path: Path, entrypoint: str
) -> None:
    """Keep explicit interpreter refusal instead of silently selecting another Python."""
    environment = {**os.environ, "ATLAS_PYTHON": str(tmp_path / "unavailable-python")}
    command = (
        ["make", "build", "VENV=" + str(Path(sys.executable).parent.parent)]
        if entrypoint == "make"
        else [
            sys.executable,
            str(ROOT / "tools/preflight.py"),
            "--root",
            str(release_candidate),
            "--check",
            "reproducibility",
        ]
    )
    before = snapshot(release_candidate)
    result = subprocess.run(
        command, cwd=release_candidate, env=environment, capture_output=True, timeout=600
    )
    assert result.returncode != 0
    assert snapshot(release_candidate) == before


@pytest.mark.parametrize("parent", [Path("."), Path("04_interactive_presentation")])
def test_installed_node_dependencies_are_not_library_content(
    release_candidate: Path, parent: Path
) -> None:
    """Keep actual installed dependency files out of library counts, duplicates and checksums.

    The dependency tree holds an installed package that package.json names, an
    empty Markdown file, which the library report must not label as missing
    source content, and a copy of the accepted public README, which exercises
    the duplicate boundary in the same native run.
    All 26 accepted products and owned source bytes must remain identical.

    Parameters
    ----------
    release_candidate : pathlib.Path
        Full release built by its five actual producers in an owned source copy.
    parent : pathlib.Path
        Root or presentation directory receiving the installed dependency tree.
    """
    before = snapshot(release_candidate)
    dependencies = release_candidate / parent / "node_modules"
    package = ROOT / "node_modules/globals"
    assert package.is_dir()
    shutil.copytree(package, dependencies / package.name)
    (dependencies / "empty.md").touch()
    shutil.copy2(release_candidate / "README.md", dependencies / "library-README.md")
    result = subprocess.run(
        ["/usr/bin/bash", "metadata/build_inventory.sh"],
        cwd=release_candidate,
        env={**os.environ, "SOURCE_DATE_EPOCH": "1790782681"},
        capture_output=True,
        timeout=600,
    )
    assert result.returncode == 0, result.stderr.decode()
    assert snapshot(release_candidate) == before
