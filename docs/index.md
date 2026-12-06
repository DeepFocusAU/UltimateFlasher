# UltimateFlasher docs

A twin Cree XM-L strobe on one protected 18650. It charges through two salt-water-safe bulkhead pins and is switched on and off with a double press of a piezo switch.

![Board preview](../hardware/UltimateFlasher_preview.png)

| Page | What's in it |
|---|---|
| [Wiring](wiring.md) | What connects to each pad, wire sizes, assembly order |
| [Ordering (JLCPCB)](ordering.md) | Gerbers, BOM/CPL, panelling, checks before you pay |
| [Programming](programming.md) | Arduino Nano clone as a UPDI programmer, PlatformIO upload |
| [Firmware](firmware.md) | Behaviour, timing settings, power use, pin map |
| [Hardware design](../hardware/DESIGN.md) | Circuit, parts, layout rules and validation |

**At a glance**
- Board: 12.45 × 14.5 mm, 2-layer, 1 mm rounded corners, all parts on top (single-sided assembly)
- MCU: ATtiny412, running straight off the cell. Charger: MCP73831 at 500 mA. LED switches: 2 × AO3400A
- Sleep current: under 1 µA (MCU) plus the charger's few µA of leakage
- Use: double-press to start, double-press to stop. It turns itself off after 10 min, or below 3.1 V
