# elevator_simulation

Exported from [PyRasp](https://pyrasp.com) on 2026-12-03. Parts cost in the simulator: $8.25 (simulator prices, not shop prices).

## Files

- `main.py`: the program. It uses the same libraries as a real Pi, so it runs there as it is.
- `WIRING.md`: the shopping list and every connection, step by step.
- `circuit.py`: the circuit as PyRasp code. It only runs in PyRasp; `WIRING.md` is the same circuit for a real bench.
- `schematic.svg`: the circuit as a schematic diagram, with the same part names (R1, D1…) as `WIRING.md`. Opens in any browser.
- `board.png`: the board as it looked in the simulator.

## Run it on a Raspberry Pi

1. Wire the circuit as `WIRING.md` describes, with the Pi switched off.
1. Install the system libraries:

   ```sh
   sudo apt install python3-gpiozero
   ```
1. Copy this folder to the Pi and run the program from it:

   ```sh
   python3 main.py
   ```

## Simulator vs real hardware

Real parts vary: sensor readings are noisier, timings drift, and a wiring mistake can damage a part instead of showing an error.
Double-check each connection against `WIRING.md` before powering up.
