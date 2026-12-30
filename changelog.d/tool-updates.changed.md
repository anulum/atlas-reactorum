<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
Atlas Reactorum — change fragment
-->

The development tools, the JavaScript packages, the prose checker and the runner
hardening action are at their newest releases of 30 December 2026; TypeScript
stays at 6.0.3, the newest that its ESLint parser accepts. The checks run on
Node.js 26.15.1 and Go 1.27.5.

The map tests draw through `@napi-rs/canvas`, the library that jsdom 31 asks for,
in place of `canvas`, which jsdom no longer uses. It needs no install script.
