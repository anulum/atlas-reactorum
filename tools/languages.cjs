// SPDX-License-Identifier: AGPL-3.0-or-later
// Commercial license available
// © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
// © Code 2020–2026 Miroslav Šotek. All rights reserved.
// ORCID: 0009-0009-3560-0851
// Contact: www.anulum.li | protoscience@anulum.li
// Atlas Reactorum — first-source refusal for unqualified languages and compiled artifacts.
"use strict";
const path = require("node:path");
const { sourceFiles } = require("./source-files.cjs");
const UNQUALIFIED = new Set([
  ".ts",
  ".tsx",
  ".mts",
  ".cts",
  ".jsx",
  ".rs",
  ".go",
  ".c",
  ".h",
  ".cc",
  ".cpp",
  ".cxx",
  ".hpp",
  ".hxx",
  ".java",
  ".kt",
  ".kts",
  ".scala",
  ".cs",
  ".fs",
  ".fsx",
  ".vb",
  ".swift",
  ".m",
  ".mm",
  ".jl",
  ".mojo",
  ".zig",
  ".v",
  ".sv",
  ".vhd",
  ".vhdl",
  ".lean",
  ".proto",
  ".pyx",
  ".pxd",
  ".cu",
  ".cuh",
  ".cl",
  ".f",
  ".f90",
  ".f95",
  ".r",
  ".lua",
  ".rb",
  ".pl",
  ".hs",
  ".ex",
  ".exs",
  ".erl",
  ".bash",
  ".zsh",
  ".ps1",
  ".so",
  ".dylib",
  ".dll",
  ".pyd",
  ".node",
  ".wasm",
  ".a",
  ".o",
  ".lib",
  ".class",
  ".jar",
]);
const SUPPORTED = new Set([
  ".py",
  ".pyi",
  ".js",
  ".cjs",
  ".mjs",
  ".sh",
  ".html",
  ".css",
  ".ipynb",
]);
const ASSETS = new Set([
  ".cff",
  ".csv",
  ".frames",
  ".geojson",
  ".in",
  ".jpg",
  ".json",
  ".license",
  ".md",
  ".png",
  ".sha256",
  ".toml",
  ".tsv",
  ".txt",
  ".xlsx",
  ".yaml",
  ".yml",
  ".zip",
]);
// Static illustrations owned and rendered by the ecosystem map.
const DOCUMENTATION_FIGURES = new Set([
  "docs/assets/ecosystem-core-architecture.svg",
  "docs/assets/ecosystem-development-gates.svg",
  "docs/assets/ecosystem-group-contracts.svg",
  "docs/assets/ecosystem-reactor-families.svg",
  "docs/assets/ecosystem-design-cycle.svg",
  "docs/assets/ecosystem-planned-interfaces.svg",
  "docs/assets/ecosystem-world-model-evidence.svg",
]);
// Owner-supplied brand marks, copied unchanged from the owner's brand kit.
const OWNER_BRAND_MARKS = new Set([
  "docs/assets/brand/PROTOSCIENCE.svg",
  "docs/assets/brand/anulum_aaa.svg",
  "docs/assets/brand/SCPN-RS_emblem_color.svg",
  "docs/assets/brand/SCPN-RS_emblem_white.svg",
  "docs/assets/brand/SCPN-RS_logo_color.svg",
  "docs/assets/brand/SCPN-RS_logo_white.svg",
]);
// Descriptive metadata stored beside the README illustration.
const ILLUSTRATION_METADATA = new Set(["docs/assets/repo_header.xmp"]);
const NAMED_FILES = new Set([
  ".editorconfig",
  ".gitattributes",
  ".gitignore",
  ".nojekyll",
  ".npmrc",
  ".prettierignore",
  ".vale.ini",
  "CODEOWNERS",
  "LICENSE",
  "Makefile",
  "SHA256SUMS",
  "changes.md.j2",
]);
/**
 * Refuse source/backend formats whose complete native role has not been enrolled.
 * @returns {void} Current maintained source and assets retain their owning gate routing.
 * @throws {Error} For unknown/unqualified formats or source suffixes hidden by case differences.
 */
function main() {
  if (process.version !== "v24.23.0")
    throw Error("source-language gate requires Node v24.23.0");
  for (const file of sourceFiles([])) {
    if (file.endsWith(".d.ts")) continue;
    const suffix = path.extname(file).toLowerCase();
    if (UNQUALIFIED.has(suffix))
      throw Error(
        "source requires complete native language/backend qualification: " +
          file,
      );
    if (SUPPORTED.has(suffix) && !file.endsWith(suffix))
      throw Error(
        "source suffix must use its native gate's lowercase form: " + file,
      );
    if (
      !SUPPORTED.has(suffix) &&
      !ASSETS.has(suffix) &&
      !DOCUMENTATION_FIGURES.has(file) &&
      !OWNER_BRAND_MARKS.has(file) &&
      !ILLUSTRATION_METADATA.has(file) &&
      !NAMED_FILES.has(path.basename(file))
    )
      throw Error(
        "source format requires explicit owning qualification: " + file,
      );
  }
}
if (require.main === module) main();
