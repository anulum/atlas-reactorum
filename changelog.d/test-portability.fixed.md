<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
Atlas Reactorum — change fragment
-->

The tests of the JavaScript and web tools run when the temporary directory is on another
file system than the checkout, for example in memory: they copy the installed packages
where a hard link is impossible. The limits that end a hanging process or browser wait
are longer, so that a loaded machine does not break them, and `browser-check.py` waits up
to 60 seconds for a page instead of 15.
The copies of the atlas that many tests work in go as soon as their test has passed. One
run used to keep them all and could fill a small disk.
