# FahamSeat
Original multiseat manager by Faham Baloch. Several seats on one PC, each with its own keyboard, mouse and screen.

## Features
- Up to 8 seats, JSON config, dark Tk GUI + CLI
- Per-seat daily time limit and allowed-hours schedule
- Linux backend (systemd-logind `loginctl attach`) — working
- Windows backend — device enumeration works; input routing is phase 2

## Usage
    python fahamseat.py gui
    python fahamseat.py add Seat1
    python fahamseat.py devices
    python fahamseat.py assign Seat1 keyboard <device-id>
    python fahamseat.py limit Seat1 --minutes 90 --from 08:00 --to 22:00
    python fahamseat.py apply      # Linux: needs root

Requires Python 3.9+ (Tkinter). Tests: `pytest tests`.

## Build the Windows exe
On Windows: double-click `build_exe.bat` -> `dist\FahamSeat.exe`.
Or push to GitHub; the "Build Windows exe" workflow uploads the exe as an artifact.
Unsigned exes may trigger SmartScreen; click "More info" > "Run anyway".
