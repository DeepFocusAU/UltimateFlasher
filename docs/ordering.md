# Ordering (JLCPCB)

## 1. Gerbers
Ready-made: upload **`hardware/UltimateFlasher_Gerbers_JLC.zip`** as-is (top/bottom copper with GND pour, mask, paste, silk, outline, Excellon drill).

If you edit the board in Fusion, regenerate the Gerbers there instead: **File → Open → Open from my computer**, select `hardware/UltimateFlasher.sch`, run **DRC**, then export with the **JLCPCB CAM** template.

## 2. Order
- PCB: 2 layers, 1.0 or 1.6 mm, any colour, HASL lead-free or ENIG.
- **Panel:** choose **"Panel by JLCPCB" with edge rails**. The board is too small for on-board fiducials, so JLC puts the fiducials and tooling holes on the rails.
- **Assembly:** top side only. Upload `hardware/UltimateFlasher_BOM_JLC.csv` and `hardware/UltimateFlasher_CPL_JLC.csv`. Every part has an LCSC number; all except U1 (MCP73831) and U2 (ATtiny412) are Basic parts.

## 3. Check before paying
- In JLC's placement preview, check the rotation of **Q1, Q2 (SOT-23), U1 (SOT-23-5) and D1 (SOD-323)**. JLC's library orientation can differ from EAGLE's by 90° or 180°.
- D1's cathode bar must face U1. U1 and U2 pin 1 are marked with a dot.
- The wire pads are through-holes with nothing fitted, so they won't appear in the BOM.
