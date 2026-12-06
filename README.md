# UltimateFlasher

A tiny strobe board for diving. It flashes two Cree XM-L LEDs in a pattern from one 21700 cell, charges through two salt-water-safe pins on the housing, and turns on and off with a double press of a piezo switch.

It replaces my earlier TinyFlasher. The first boards are built and working.

![Strobe running](docs/media/demo.gif)

[Full demo video (MP4)](docs/media/demo.mp4) · [Flash pattern and battery simulator](https://htmlpreview.github.io/?https://github.com/DeepFocusAU/ultimateflasher/blob/main/docs/simulator.html)

| Assembled strobe | The board (12.45 × 14.5 mm) |
|---|---|
| ![Assembled strobe](docs/media/assembled-strobe.jpg) | ![PCB](docs/media/pcb.jpg) |

## 3D model

![Flasher Ultimate CAD model](docs/media/cad.gif)

The housing assembly (tube, piezo switch, battery, end lenses and LED slug) is in [`cad/Flasher_Ultimate.step`](cad/Flasher_Ultimate.step). It's a STEP file, so it opens in Fusion, FreeCAD, SolidWorks, Onshape and most other CAD tools.

---

## What it does

| You do | It does |
|---|---|
| Press the switch twice, quickly (within about half a second) | Starts flashing |
| Press it twice again | Stops |
| Press it once | Nothing. Single knocks are ignored on purpose |
| Leave it running | Turns itself off after 10 minutes |
| Run the battery down | Stops, and won't restart, once the cell is below 3.1 V |

**Flash pattern:** LED A gives a 16 ms flash 8 times a second. LED B gives a 16 ms flash about 3 times a second. Both fire together on the first flash.

**Battery life (estimated):** total flashing time on one full cell, added up across the 10-minute runs.

| Cell | Warm water | Cold water (~10 °C) |
|---|---|---|
| 21700 Samsung 50E (5000 mAh) | about 8 h | about 6.4 h |
| 21700 Molicel P45B (4500 mAh) | about 7 h | about 5.6 h |
| 21700 Molicel P42A (4200 mAh) | about 6.5 h | about 5.2 h |

These are model figures, not measured, so allow ±20 %. The [simulator](https://htmlpreview.github.io/?https://github.com/DeepFocusAU/ultimateflasher/blob/main/docs/simulator.html) shows how they're worked out and lets you try other cells and flash settings. Switched off, it draws only a few µA, so a charged cell keeps for months.

---

## What's in this repository

```
src/main.cpp        The firmware (the program on the chip)
platformio.ini      Build and upload settings for PlatformIO
flash_attiny.bat    Double-click upload helper for Windows
hardware/           Circuit board: schematic, board, Gerbers, parts list (BOM), placement file (CPL)
hardware/tools/     Python scripts that generated and checked the board
docs/               Wiring, ordering, programming and firmware notes, plus the simulator
docs/media/         Photos, demo video and CAD turntable GIF
cad/                STEP model of the housing assembly
```

---

## Step 1: Get the boards made

The board is made and assembled by JLCPCB. You don't need to solder any of the tiny parts yourself.

1. Upload `hardware/UltimateFlasher_Gerbers_JLC.zip` at jlcpcb.com.
2. Choose 2 layers and **"Panel by JLCPCB" with edge rails**. The board is too small for its own alignment marks.
3. Turn on assembly (top side only). Upload `hardware/UltimateFlasher_BOM_JLC.csv` and `hardware/UltimateFlasher_CPL_JLC.csv`.
4. In JLC's preview, check the small parts Q1, Q2, U1 and D1 are turned the right way before you pay.

More detail: [docs/ordering.md](docs/ordering.md).

## Step 2: What else you need

- **A protected 21700 cell.** The board has no short-circuit protection of its own, so the cell must have it.
- 2 × Cree XM-L LEDs on 16 mm star boards, mounted on something metal to take the heat
- 1 × 2-wire piezo switch (the kind that pulses to ground)
- 2 × charge pins through the housing, for a 5 V USB charger
- Thin silicone wire, solder and a soldering iron
- **For programming (one time):** an Arduino Nano or clone, a 4.7 kΩ resistor, a 10 µF capacitor and a few jumper wires

## Step 3: Program the board (before wiring)

The chip is programmed through one wire, called UPDI. Its pad is on the **bottom** of the board, unlabelled. An Arduino Nano can act as the programmer.

**3a. Turn the Nano into a programmer (one time)**

1. Download **jtag2updi** from <https://github.com/ElTangas/jtag2updi>.
2. Open `jtag2updi.ino` in the Arduino IDE. Pick **Arduino Nano** as the board, and your COM port. Many clones also need **Processor → ATmega328P (Old Bootloader)**.
3. Click **Upload**.
4. Push a **10 µF capacitor into the Nano's RST and GND pins** (the stripe or short leg goes to GND). This stops the Nano resetting itself while it programs.

**3b. Connect the Nano to the board.** Leave the battery off. The Nano powers the board.

| Arduino Nano | UltimateFlasher pad |
|---|---|
| **D6** → 4.7 kΩ resistor → | **UPDI** (round pad on the bottom) |
| **5V** | **BAT+** |
| **GND** | **BAT−** |

**3c. Upload**

1. Install **VS Code** and add the **PlatformIO** extension.
2. Download this repository (green **Code** button → **Download ZIP**) and unzip it.
3. In VS Code, choose **File → Open Folder** and pick the unzipped folder.
4. Open `platformio.ini` and change `upload_port = COM24` to your Nano's port. Windows lists it in Device Manager under *Ports*.
5. Click the **→ (Upload)** arrow on the blue bar at the bottom. On Windows you can double-click `flash_attiny.bat` instead (add the COM port after its name if yours isn't COM24).
6. Wait for **SUCCESS**, then unplug the Nano.

If it fails: `UPDI initialisation failed` usually means a loose D6 wire or resistor, or the capacitor is missing. `Port not found` means the wrong COM port, or the clone needs its CH340 USB driver.

More detail, including a USB-serial adapter as the programmer: [docs/programming.md](docs/programming.md).

## Step 4: Wire it up

![Wiring diagram](docs/wiring.png)

The pad names are printed on the **bottom** of the board in short form (shown in brackets).

| Pad (silk label) | Connect to | Wire |
|---|---|---|
| BAT+ (BAT+) | Cell + | 20–22 AWG |
| BAT− (BAT-) | Cell − | 20–22 AWG |
| LEDA+ / LEDA− (A+ / A-) | LED A + / − | 20–22 AWG |
| LEDB+ / LEDB− (B+ / B-) | LED B + / − | 20–22 AWG |
| CHG+ / CHG− (C+ / C-) | Charge pins on the housing | 24–26 AWG |
| PZ+ / PZ− (P+ / P-) | Piezo switch (PZ− is ground) | 24–26 AWG |

**Order of work**

1. Solder the LED, piezo and charge-pin wires.
2. Connect the cell **last**: BAT− first, then BAT+. Red is +, black is −. A reversed cell can destroy the board.
3. Test: double-press, and both LEDs should flash. Double-press again to stop.
4. Test charging: put 5 V on the charge pins and the cell voltage should slowly rise. With the charger unplugged, the pins should read about 0 V. That means the cell can't leak current out into the sea.

**Tips:** keep the battery and LED wires short, because each flash pulls 3–5 A. Mount the LEDs on metal. Seal the charge pins well, because they are the only part in the water.

More detail: [docs/wiring.md](docs/wiring.md).

## Changing the flash pattern

Edit the `#define` lines near the top of `src/main.cpp`, then upload again. All times are in ticks of 15.625 ms:

| Setting | Default | Meaning |
|---|---|---|
| `FLASH_TICKS` | 1 | Length of each flash (1 = 16 ms) |
| `PERIOD_A` | 8 | LED A flashes every 8 ticks (125 ms) |
| `PERIOD_B` | 20 | LED B flashes every 20 ticks (312 ms) |

The [simulator](https://htmlpreview.github.io/?https://github.com/DeepFocusAU/ultimateflasher/blob/main/docs/simulator.html) shows a new pattern and its battery life before you upload. It also gives you the lines to paste in. The code refuses to build any setting that would keep an LED on for more than 500 ms.

---

## More detail

- [Hardware design notes](hardware/DESIGN.md): circuit, parts, layout checks
- [Firmware notes](docs/firmware.md): timing, power use, pin map
- [Ordering](docs/ordering.md) · [Programming](docs/programming.md) · [Wiring](docs/wiring.md)

## Licence

Not yet chosen by the author.
