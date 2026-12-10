import argparse
from .config import Config
from .backends import get_backend

def main(argv=None):
    p = argparse.ArgumentParser("fahamseat", description="FahamSeat multiseat manager")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("devices"); sub.add_parser("list"); sub.add_parser("apply"); sub.add_parser("gui")
    a = sub.add_parser("add"); a.add_argument("name")
    s = sub.add_parser("assign"); s.add_argument("seat"); s.add_argument("kind"); s.add_argument("device")
    l = sub.add_parser("limit"); l.add_argument("seat"); l.add_argument("--minutes", type=int, default=0)
    l.add_argument("--from", dest="frm", default="00:00"); l.add_argument("--to", default="23:59")
    args = p.parse_args(argv); cfg = Config.load()
    if args.cmd == "devices":
        for d in get_backend().list_devices(): print(d["kind"], d["id"], "-", d["name"])
    elif args.cmd == "add": cfg.add_seat(args.name); cfg.save()
    elif args.cmd == "assign": cfg.assign(args.seat, args.kind, args.device); cfg.save()
    elif args.cmd == "limit":
        s = cfg.get(args.seat); s.daily_limit_min, s.allowed_from, s.allowed_to = args.minutes, args.frm, args.to; cfg.save()
    elif args.cmd == "list":
        for s in cfg.seats:
            lim = "unlimited" if not s.daily_limit_min else f"{s.daily_limit_min} min/day"
            print(f"{s.name}: kb={s.keyboard} mouse={s.mouse} {lim} {s.allowed_from}-{s.allowed_to}")
    elif args.cmd == "apply": get_backend().apply(cfg)
    elif args.cmd == "gui":
        from .gui import run; run()
