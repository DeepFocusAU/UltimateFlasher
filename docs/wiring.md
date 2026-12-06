# Wiring

![Wiring diagram](wiring.png)

## Pads
Pads are labelled on the **bottom** silkscreen with short codes (the "Silk label" column). The diagram is drawn from the top (parts side).

| Pad | Silk label | Hole / pad | Connect to | Wire |
|---|---|---|---|---|
| BAT+ | BAT+ | 0.9 / 1.7 mm | 18650 + | 20–22 AWG |
| BAT− | BAT- | 0.9 / 1.7 mm | 18650 − | 20–22 AWG |
| LEDA+ / LEDA− | A+ / A- | 0.9 / 1.7 mm | LED A anode / cathode | 20–22 AWG |
| LEDB+ / LEDB− | B+ / B- | 0.9 / 1.7 mm | LED B anode / cathode | 20–22 AWG |
| CHG+ / CHG− | C+ / C- | 0.7 / 1.4 mm | Bulkhead charge pins | 24–26 AWG |
| PZ+ / PZ− | P+ / P- | 0.7 / 1.4 mm | Piezo switch (PZ− is ground) | 24–26 AWG |
| UPDI | (bottom test pad, unlabelled) | 1.0 mm SMD | Programmer only | — |

## Assembly order
1. **Program the board first** (see [Programming](programming.md)), with only the programmer connected.
2. Solder the LED, piezo and charge-pin wires.
3. Connect the cell **last**: BAT− first, then BAT+.
4. Check: a double press should start both LEDs flashing, and another double press should stop them.
5. Check charging: put 5 V on the bulkhead pins and the cell voltage should rise. With the charger unplugged, the pins should read about 0 V.

## Notes
- **Use a protected 18650.** The board has no protection IC. The firmware stops at 3.1 V, but nothing protects the cell against a short.
- LED current is limited only by the cell and the LED, so expect about 3–5 A per flash on a full cell. Keep BAT and LED wires short, and mount the LEDs on stars or a heatsink.
- The charge pins are isolated from the cell by D1 and pulled to 0 V by R2, so the cell can't leak current back out to the seawater-exposed pins.
- Piezo: written for a pulse-to-GND switch (the same type as TinyFlasher). For a bare piezo element, see the note in [DESIGN.md](../hardware/DESIGN.md).
