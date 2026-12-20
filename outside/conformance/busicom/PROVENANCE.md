# The Busicom 141-PF program

Outside the seal. This is the conformance program for the factory node's processor core. Nobody here wrote it.

## What it is

The program of the Busicom 141-PF printing calculator, 1971: five 4001 ROMs of 256 bytes each, 1,280 bytes in all. The fifth ROM holds the optional square root.

| File | ROM | Address |
|---|---|---|
| `roms/busicom/busicom.l01` | 0 | 000 to 0FF |
| `roms/busicom/busicom.l02` | 1 | 100 to 1FF |
| `roms/busicom/busicom.l05` | 2 | 200 to 2FF |
| `roms/busicom/busicom.l07` | 3 | 300 to 3FF |
| `roms/busicom/busicom.l11` | 4 | 400 to 4FF |

The file names are the ones MAME's `busicom` machine asks for.

## Where the bytes came from

The binaries were recovered by Tim McNerney and Fred Huettig with the Computer History Museum in November 2005. The annotated listing is by Barry Silverman, Brian Silverman, Tim McNerney and Lajos Kintli.

The bytes here were read on 20 December 2026 out of the byte column of release 1.0.1 of that listing:

    http://www.4004.com/2009/Busicom-141PF-Calculator_asm_rel-1-0-1.txt

Only the bytes were taken. The listing itself is not in this repository.

## The check

Each page was checked against the SHA-1 that MAME's own Busicom driver carries (`src/mame/skeleton/busicom.cpp` at tag `mame0289`). All five match. Two sources that do not depend on each other agree on every byte. The sums are in `SHA1SUMS`.

## Licence

The legal notice at the head of the listing says:

> The original Busicom binary code is not a copyrighted work and may be freely distributed without restriction. The commented code and related documentation (the "work") are subject to the terms of this license.

The licence it then names for the commentary is Creative Commons Attribution-NonCommercial-ShareAlike 2.5.

So the bytes are committed and the commentary is not. The statement about the binary is the recoverers' own. Nothing here tests it further.
