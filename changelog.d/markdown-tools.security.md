<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
Atlas Reactorum — change fragment
-->

The packages below the Markdown and JavaScript linters move to their repaired
releases, markdown-it 15.3.0 and re2js 2.13.0 through overrides. markdown-it
repairs two texts that made the parser work for a time that grows with the
square of their length (GHSA-jjvp-r8pp-c49x and GHSA-h3w3-h3f6-6jhg).

The browser that checks the documentation pages is driven through ws 8.23.4,
which repairs two published faults that let a remote peer exhaust memory or time
(GHSA-8862-65x6-997w and GHSA-25qv-j4h4-x525).
