# Wiring: elevator_simulation

Wire everything with the Pi switched off and unplugged. Pin numbers are physical positions on the
40-pin header: pin 1 has a square solder pad and odd pins run along the inner row. Run `pinout` in a
terminal on the Pi to see your board's header.

## Shopping list

| Qty | Part | Details |
| --: | --- | --- |
| 1 | Raspberry Pi 4 Model B (any 40-pin Pi works) | |
| 1 | LED, 5 mm | green |
| 4 | LED, 5 mm | red |
| 5 | Resistor, 1/4 W axial | 220 Ω |
| 1 | Solderless breadboard, full (830) |  |
| 4 | Tactile push button, 6 × 6 mm |  |
| 19 | Jumper wires | plus a breadboard to join parts |

## Raspberry Pi pins used

| Pin | Function | Goes to |
| --: | --- | --- |
| 6 | GND | Solderless breadboard, full (830), hole bottom-50 |
| 11 | GPIO17 | R1 Resistor (220 Ω), lead 2 |
| 13 | GPIO27 | R2 Resistor (220 Ω), lead 2 |
| 15 | GPIO22 | R3 Resistor (220 Ω), lead 2 |
| 16 | GPIO23 | R5 Resistor (220 Ω), lead 2 |
| 18 | GPIO24 | R4 Resistor (220 Ω), lead 2 |
| 29 | GPIO5 | Solderless breadboard, full (830), hole d8 |
| 31 | GPIO6 | Solderless breadboard, full (830), hole d15 |
| 33 | GPIO13 (PWM1) | Solderless breadboard, full (830), hole d22 |
| 35 | GPIO19 (PWM1) | Solderless breadboard, full (830), hole d29 |

Any GND pin is the same ground, and so is any 3V3 or 5V pin of the same voltage.

## Connections

One jumper per row. The colour matches the simulator picture.

| # | From | To | Colour |
| --: | --- | --- | --- |
| 1 | Pi pin 11, GPIO17 | R1 Resistor (220 Ω), lead 2 | red |
| 2 | Pi pin 13, GPIO27 | R2 Resistor (220 Ω), lead 2 | red |
| 3 | Pi pin 16, GPIO23 | R5 Resistor (220 Ω), lead 2 | red |
| 4 | Pi pin 18, GPIO24 | R4 Resistor (220 Ω), lead 2 | red |
| 5 | R3 Resistor (220 Ω), lead 2 | Pi pin 15, GPIO22 | red |
| 6 | D1 LED (red), K – Cathode (−, flat side) | Solderless breadboard, full (830), hole bottom-7 | green |
| 7 | D2 LED (red), K – Cathode (−, flat side) | Solderless breadboard, full (830), hole bottom-13 | green |
| 8 | D3 LED (red), K – Cathode (−, flat side) | Solderless breadboard, full (830), hole bottom-19 | green |
| 9 | D4 LED (red), K – Cathode (−, flat side) | Solderless breadboard, full (830), hole bottom-25 | green |
| 10 | D5 LED (green), K – Cathode (−, flat side) | Solderless breadboard, full (830), hole bottom-30 | green |
| 11 | Pi pin 6, GND | Solderless breadboard, full (830), hole bottom-50 | blue |
| 12 | Pi pin 33, GPIO13 (PWM1) | Solderless breadboard, full (830), hole d22 | orange |
| 13 | Solderless breadboard, full (830), hole d24 | Solderless breadboard, full (830), hole bottom-40 | yellow |
| 14 | Pi pin 31, GPIO6 | Solderless breadboard, full (830), hole d15 | orange |
| 15 | Pi pin 29, GPIO5 | Solderless breadboard, full (830), hole d8 | orange |
| 16 | Pi pin 35, GPIO19 (PWM1) | Solderless breadboard, full (830), hole d29 | orange |
| 17 | Solderless breadboard, full (830), hole d17 | Solderless breadboard, full (830), hole bottom-37 | yellow |
| 18 | Solderless breadboard, full (830), hole d10 | Solderless breadboard, full (830), hole bottom-34 | yellow |
| 19 | Solderless breadboard, full (830), hole d31 | Solderless breadboard, full (830), hole bottom-42 | yellow |

Parts plugged straight into the breadboard aren't listed as connections: `board.png` shows which holes each one sits in, and `schematic.svg` how they connect.

## Notes for real hardware

- The Pi's GPIO pins are 3.3 V only. A 5 V signal into a GPIO can damage the Pi.
- **Tactile push button, 6 × 6 mm**
  - Contacts bounce for a few milliseconds on press and release; software reads several quick presses unless it debounces.
  - An input wired only to a button floats while it is released. Use a pull-up or pull-down.
- **LED, 5 mm**
  - Always use a series resistor: (supply − forward voltage) ÷ current. From 3.3 V, 220–330 Ω is typical.
  - Blue and white LEDs need about 3 V, so they glow only faintly, or not at all, from a 3.3 V GPIO.
  - Infrared LEDs are invisible to the eye: they drop only about 1.2 V, and are what remotes and optocouplers are built from.
  - Current above the absolute maximum burns the LED out — it then stays dark for good.
- **Resistor, 1/4 W axial**
  - Non-polarised: either way round works.
  - Read the bands left to right: two digits, a multiplier, then tolerance (gold 5 %, brown 1 %).
  - Power is V²/R. More than 1/4 W and the resistor overheats.
- **Solderless breadboard, full (830)**
  - Each column of five holes (a–e, f–j) is one strip; the centre channel separates the two halves.
  - Each rail runs the full length of the board. Some real full-size boards split the rails in the middle.
  - Parts connect by pushing their legs into holes: place a leg on a hole and it is connected.
