# Architecture
config.py (seats, limits) -> backends/{linux,windows}.py -> cli.py / gui.py

## Windows phase 2 (not built yet)
Real multiseat on Windows needs, per seat: (1) a separate user session
(RDP loopback / Terminal Services), (2) a low-level input filter so each
keyboard/mouse (identified via Raw Input device handles) only reaches its
own session, (3) a monitor-bound window for the session. Suggested path:
a small C++/Rust service for Raw Input + session routing, driven by this
Python manager over a named pipe. Time limits are enforced by a timer
service that logs off a seat when `can_run()` is false.

## Roadmap
1. Limit enforcement service  2. Windows input service  3. Installer
