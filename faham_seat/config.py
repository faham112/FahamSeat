"""Seat/profile configuration stored as JSON."""
import json, os, time
from dataclasses import dataclass, field, asdict
from typing import Optional

CONFIG_PATH = os.path.join(os.path.expanduser("~"), ".fahamseat", "config.json")

@dataclass
class Seat:
    name: str
    keyboard: Optional[str] = None      # device id
    mouse: Optional[str] = None         # device id
    monitor: Optional[int] = None       # monitor index
    user: str = ""                      # OS user for this seat
    daily_limit_min: int = 0            # 0 = unlimited
    allowed_from: str = "00:00"         # schedule window HH:MM
    allowed_to: str = "23:59"
    used_today_min: int = 0

    def in_schedule(self, now=None) -> bool:
        now = now or time.strftime("%H:%M")
        return self.allowed_from <= now <= self.allowed_to

    def can_run(self, now=None) -> bool:
        within = self.daily_limit_min == 0 or self.used_today_min < self.daily_limit_min
        return within and self.in_schedule(now)

@dataclass
class Config:
    profile: str = "default"
    seats: list = field(default_factory=list)

    def add_seat(self, name: str) -> Seat:
        if any(s.name == name for s in self.seats):
            raise ValueError(f"seat '{name}' exists")
        if len(self.seats) >= 8:
            raise ValueError("max 8 seats")
        s = Seat(name); self.seats.append(s); return s

    def get(self, name: str) -> Seat:
        for s in self.seats:
            if s.name == name: return s
        raise KeyError(name)

    def assign(self, seat: str, kind: str, device_id: str):
        if kind not in ("keyboard", "mouse"): raise ValueError(kind)
        for s in self.seats:               # a device belongs to one seat only
            if getattr(s, kind) == device_id: setattr(s, kind, None)
        setattr(self.get(seat), kind, device_id)

    def save(self, path=CONFIG_PATH):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            json.dump({"profile": self.profile, "seats": [asdict(s) for s in self.seats]}, f, indent=2)

    @classmethod
    def load(cls, path=CONFIG_PATH):
        if not os.path.exists(path): return cls()
        d = json.load(open(path))
        return cls(d.get("profile", "default"), [Seat(**s) for s in d.get("seats", [])])
