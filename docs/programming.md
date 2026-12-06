# Programming

The ATtiny412 is programmed over **UPDI**, which uses one signal wire. The test pad is on the bottom of the board.

## Arduino Nano clone as the programmer (jtag2updi)
1. Open the jtag2updi sketch (github.com/ElTangas/jtag2updi) and upload it to the Nano as normal.
2. Wire it up:

| Nano | UltimateFlasher |
|---|---|
| D6 → **4.7 kΩ** → | UPDI pad |
| GND | BAT− |
| 5V | BAT+ (**cell not connected**) |

3. Fit a **10 µF capacitor between the Nano's RST and GND** so it doesn't reset itself when the upload starts.
4. Upload from the project folder:
```
pio run -e ATtiny412 -t upload
```
If more than one COM port is present, set `upload_port` in `platformio.ini`.

## Alternative: USB-serial adapter (SerialUPDI)
CH340 / CP2102 / FT232 adapter: TX → 1 kΩ → RX, and RX → UPDI pad. Then:
```
pio run -e ATtiny412_serialupdi -t upload
```

## Notes
- Program before sealing or potting, or keep the UPDI pad reachable.
- The gate pull-downs keep both LEDs off while programming, but leave the cell disconnected anyway.
