# Firmware

Source: `src/main.cpp` (PlatformIO, megaTinyCore, ATtiny412 at 1 MHz). Ported from TinyFlasher v2.

## Behaviour
| Action | Result |
|---|---|
| Double press (two presses within ~0.6 s) | Toggle flashing on/off |
| Single press | Ignored |
| 10 min running | Auto-off |
| Cell below 3.1 V | Refuses to start / stops |

## Timing (edit the `#define` block)
All times are in RTC ticks of 15.625 ms.

| Setting | Default | Meaning |
|---|---|---|
| `FLASH_TICKS` | 1 | Flash length (15.6 ms) |
| `PERIOD_A` | 8 | LED A every 125 ms (8 Hz) |
| `PERIOD_B` | 20 | LED B every 312 ms (3.2 Hz) |
| `MAX_ON_TICKS` | 32 | Hard 500 ms limit; checked at compile time |
| `DOUBLE_WINDOW_TICKS` | 40 | Time allowed for the second press |
| `AUTO_OFF_TICKS` | 38400 | 10 min |
| `VBAT_CUTOFF_MV` | 3100 | Low-battery cut-off |

## Pin map
| Signal | Port | Arduino pin |
|---|---|---|
| LED A gate | PA7 | 1 |
| LED B gate | PA1 | 2 |
| Piezo (pull-up, falling edge, wakes from power-down) | PA2 | 3 |
| UPDI | PA0 | 5 |

## Power
- **Idle:** the RTC is stopped and the CPU is in power-down, waiting for the piezo pin. About 0.1 µA for the MCU, plus a few µA of charger leakage.
- **Running:** the CPU wakes every 15.6 ms for a few microseconds, so the MCU draws a few µA. Almost all the current goes to the LEDs: roughly peak current × duty, i.e. about 12.5 % (A) plus 5 % (B) of 3–5 A.
- The cell voltage is measured against the internal 1.1 V reference about once a second, only between flashes so LED load doesn't drag the reading down.
