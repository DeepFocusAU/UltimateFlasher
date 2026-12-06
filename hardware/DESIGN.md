# UltimateFlasher v1: 1S Li-ion twin XM-L strobe (ATtiny412)

**Board: 12.45 × 14.5 mm, 1.0 mm corner radius, 2-layer, all SMD parts on the top side (single-sided PCBA).**
EAGLE 9 files (open the `.sch` in Fusion: File → Open → Open from my computer; keep the `.brd` beside it).

## Circuit
| Ref | Part (LCSC) | Job |
|---|---|---|
| D1 | 1N5819WS (C191023) | Blocks the cell from reaching the salt-water charge pins |
| R2 | 100k (C25741) | Holds CHG+ at ~0 V when unplugged (stops leakage bleed-back) |
| U1 | MCP73831T-2ACI/OT (C424093) | 1S charger, 4.2 V |
| R1 | 2k (C4109) | Charge current = 1000/R1 = 500 mA (3k3 → 300 mA) |
| C1, C2 | 4.7 µF 0603 (C19666) | Charger in/out |
| U2 | ATtiny412-SSNR (C1337190) | Runs straight off the cell (1.8–5.5 V) |
| C3 | 100 nF 0402 (C1525) | MCU decoupling |
| Q1, Q2 | AO3400A (C20917) | Low-side switch per LED, direct drive |
| R3, R4 | 100k (C25741) | Gate pull-downs (LEDs off in reset or while programming) |
| R5 | 1k (C11702) | Piezo input series resistor |
| C4 | 10 nF 0402 (C15195) | Piezo input filter (same topology as TinyFlasher: 1k + 10 nF, internal pull-up) |

## MCU pins (megaTinyCore Arduino numbers)
| Signal | Port | Arduino |
|---|---|---|
| LED A gate (Q1) | PA7 | 1 |
| LED B gate (Q2) | PA1 | 2 |
| Piezo | PA2 | 3 (fully async, wakes from power-down) |
| UPDI | PA0 | 5 |
| Spare | PA6 / PA3 | 0 / 4 |

## Wire pads (through-hole, labelled on the bottom silk)
CHG+/CHG- and PZ+/PZ-: 0.7 mm hole / 1.4 mm pad. BAT+/BAT-, LEDA±, LEDB±: 0.9 mm hole / 1.7 mm pad (20–22 AWG).
UPDI: 1 mm test pad on the bottom; power from BAT+/BAT- while programming.

## Pick-and-place / fab validation (JLCPCB rules)
Checked by `tools/check.py`, `tools/cy.py` and `tools/edge.py`:
- Copper clearance ≥ 0.15 mm everywhere (JLC min 0.127). Tracks ≥ 0.25 mm. Vias 0.3/0.5 mm (2-layer min drill 0.3).
- Copper to board edge ≥ 0.30 mm, including the 1.0 mm rounded corners.
- Hole-to-hole edge ≥ 0.55 mm. THT annular rings 0.35–0.40 mm.
- Part-to-part spacing (pads + body) ≥ 0.2 mm. The flagged U2/C3 pair is a bounding-box artefact; the real gap is 0.22 mm.
- All nets connected, including the bottom GND pour.
- Polarity marks on silk: U1/U2 pin-1 dots, D1 cathode bar. Smallest part is 0402, finest pitch is 0.95 mm.
- Silk text is 0.8 mm high with 0.15 mm stroke.
- Not on board: fiducials and tooling holes (no room). Order with **"Panel by JLCPCB" + edge rails**; JLC adds fiducials and tooling holes on the rails.
- CPL rotations are EAGLE's. Check SOT-23, SOT-23-5 and SOD-323 orientation in JLC's placement preview.

## Notes
- LED current is limited only by the cell and the LED itself (~3–5 A on a full cell). Firmware hard-limits each flash to 500 ms.
- Firmware cuts off below 3.1 V, but there's no protection IC on the board: use a protected 18650.
- The piezo input expects a pulse-to-GND type switch (as TinyFlasher). For a bare piezo element that produces a positive pulse, set PA2 to `PORT_ISC_RISING_gc` with no pull-up, and change C4 to a 1M resistor.

## Regenerating
`tools/` contains the generator (`board.py` placement, `route.py` routing, `export.py` EAGLE output, `jlc.py` BOM/CPL, `check.py`/`cy.py`/`edge.py` checks). Run from `tools/` with Python 3 + numpy, scipy and matplotlib: `python export.py && python jlc.py`. Outputs go to `tools/out/`. Once you start editing in Fusion, stop using the generators.
