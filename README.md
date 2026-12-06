# UltimateFlasher

A tiny strobe board for diving. It flashes two Cree XM-L LEDs in patterns from one 21700 cell, charges over USB, and turns on and off with a double press of a piezo switch.

It replaces my earlier TinyFlasher.

![Strobe running](docs/media/demo.gif)

[Full demo video (MP4)](docs/media/demo.mp4)

| Assembled strobe | The board (about 14 mm wide) |
|---|---|
| ![Assembled strobe](docs/media/assembled-strobe.jpg) | ![PCB](docs/media/pcb.jpg) |

## 3D model

![Flasher Ultimate CAD model](docs/media/cad.gif)

The housing assembly (tube, piezo switch, battery, end lenses and LED slug) is in [`cad/Flasher_Ultimate.step`](cad/Flasher_Ultimate.step). It's a STEP file, so it opens in Fusion, FreeCAD, SolidWorks, Onshape and most other CAD tools.

---

## What's on the board

- **ATtiny412**: the small chip that runs the flash patterns
- **Two LED driver transistors**: one per XM-L LED (LEDs are driven directly, each flash lasts 500 ms at most)
- **Single-cell (1S) Li-ion charger**: charges the 18650 from 5 V USB
- **Charge-pin protection**: the charge pins pass through the housing and sit in salt water, so the board is designed so no battery voltage ever shows up on them ("no bleed-back")
- **Piezo switch input**: a 2-wire passive piezo button. Double-press to turn on, or to change mode

## What you need

**To build the light:**

- 1 × UltimateFlasher board (assembled by a PCB assembly service)
- 1 × 18650 Li-ion cell (protected cell recommended)
- 2 × Cree XM-L LEDs on star boards (with heatsinking to the housing)
- 1 × 2-wire piezo switch
- 2 × charge pins/contacts through the housing bulkhead
- Thin silicone wire, solder and a soldering iron

**To program it (one time):**

- 1 × Arduino Nano or a Nano clone
- 1 × 4.7 kΩ resistor
- 1 × 10 µF capacitor
- A few jumper wires
- A PC with VS Code and the PlatformIO extension

---

## Step 1: Wire the light

Solder each wire to the board pad named in the table below. **Check the pad labels on the board's silkscreen (or the schematic in `hardware/`) before soldering.**

| Wire from | Goes to board pad |
|---|---|
| 18650 **+** | BAT+ |
| 18650 **−** | BAT− / GND |
| LED 1 **+** | LED1+ |
| LED 1 **−** | LED1− |
| LED 2 **+** | LED2+ |
| LED 2 **−** | LED2− |
| Piezo switch (either wire) | SW |
| Piezo switch (other wire) | GND |
| Charge pin **+** (outside) | CHG+ |
| Charge pin **−** (outside) | CHG− / GND |
| Programming (Step 2 only) | UPDI, VCC, GND |

> 📝 The pad names above follow the circuit's functions. The exact pad positions will be confirmed against the KiCad files once they are added to `hardware/`.

**Tips for beginners:**

1. **Leave the battery for last.** Solder everything else first, then connect the battery.
2. **Get polarity right.** A reversed battery can destroy the board straight away. Red = +, black = −.
3. **Keep the LED wires short and thick enough.** They carry the most current.
4. **Seal the charge pins well.** They're the only part exposed to the sea.

---

## Step 2: Program the board

The ATtiny412 is programmed through a single wire called **UPDI**. An Arduino Nano can be turned into a UPDI programmer.

### 2a. Turn the Nano into a programmer (one time)

1. Download **jtag2updi**: <https://github.com/ElTangas/jtag2updi>
2. Open it in the Arduino IDE (open `jtag2updi.ino`, and leave the other files in the same folder).
3. Pick **Tools → Board → Arduino Nano** and the correct COM port. For many clones you also need **Processor → ATmega328P (Old Bootloader)**.
4. Click **Upload**. The Nano is now a UPDI programmer.
5. Plug a **10 µF capacitor between the Nano's RST and GND pins** (the stripe/− leg goes to GND). This stops the Nano resetting itself while it programs.

### 2b. Connect the Nano to the board

**Remove the 18650 first.** The Nano powers the board while it's being programmed.

| Arduino Nano | UltimateFlasher |
|---|---|
| **D6** → **4.7 kΩ resistor** → | **UPDI** |
| **5V** | **VCC** |
| **GND** | **GND** |

(The UPDI line is pin 6 of the ATtiny412.)

### 2c. Upload the firmware

1. Install **VS Code**, then add the **PlatformIO** extension.
2. Download this repository (green **Code** button → **Download ZIP**) and unzip it.
3. In VS Code, choose **File → Open Folder** and select the unzipped folder.
4. Open `platformio.ini` and change `upload_port` to your Nano's COM port (for example `COM5`). You can find it in Windows Device Manager under *Ports*.
5. Click the **→ (Upload)** arrow on the blue bar at the bottom of the window.
6. Wait for **SUCCESS**. Unplug the Nano and connect the 18650.

**If it fails:**

- `UPDI initialisation failed`: check the resistor and the D6 wire, and make sure the 10 µF capacitor is in.
- `Port not found`: the wrong COM port is set, or the clone needs a CH340 USB driver.

---

## Step 3: Use it

| Action | Result |
|---|---|
| Double-press the switch | Turns on / moves to the next flash pattern |
| *(see firmware for full mode list)* | |

Charge it by putting 5 V USB on the charge pins.

---

## Repository layout

```
cad/        STEP model of the housing assembly
docs/media/ Photos, demo video and CAD turntable GIF
firmware/   PlatformIO project for the ATtiny412 (to be added)
hardware/   Schematic, PCB, Gerbers, BOM and pick-and-place files (to be added)
```

## Licence

To be confirmed by the author.
