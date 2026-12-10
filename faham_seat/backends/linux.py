"""Linux: uses systemd-logind native multiseat (loginctl attach)."""
import re, subprocess
from .base import Backend

class LinuxBackend(Backend):
    def list_devices(self):
        out = []
        try: text = open("/proc/bus/input/devices").read()
        except OSError: return out
        for block in text.strip().split("\n\n"):
            name = re.search(r'N: Name="(.*)"', block)
            handlers = re.search(r"H: Handlers=(.*)", block)
            sysfs = re.search(r"S: Sysfs=(.*)", block)
            if not (name and handlers and sysfs): continue
            h = handlers.group(1)
            kind = "keyboard" if "kbd" in h and "leds" in h else "mouse" if "mouse" in h else None
            if kind: out.append({"id": "/sys" + sysfs.group(1), "kind": kind, "name": name.group(1)})
        return out

    def apply(self, config):
        for i, seat in enumerate(config.seats, start=1):
            sid = f"seat{i}"
            for dev in (seat.keyboard, seat.mouse):
                if dev:
                    subprocess.run(["loginctl", "attach", sid, dev], check=True)
