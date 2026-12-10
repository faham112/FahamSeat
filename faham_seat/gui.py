import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from .config import Config
from .backends import get_backend

BG, FG, ACC = "#1e1e2e", "#cdd6f4", "#89b4fa"

def run():
    cfg, be = Config.load(), get_backend()
    root = tk.Tk(); root.title("FahamSeat"); root.geometry("760x460"); root.configure(bg=BG)
    st = ttk.Style(root); st.theme_use("clam")
    st.configure(".", background=BG, foreground=FG, fieldbackground="#313244")
    st.configure("Treeview", rowheight=26); st.configure("TButton", padding=6)
    ttk.Label(root, text="FahamSeat — Multiseat Manager", font=("Segoe UI", 14, "bold"),
              foreground=ACC).pack(pady=8)
    seats = ttk.Treeview(root, columns=("kb", "ms", "lim", "win"), height=7)
    for c, t, w in (("#0", "Seat", 100), ("kb", "Keyboard", 220), ("ms", "Mouse", 220),
                    ("lim", "Limit", 90), ("win", "Window", 100)):
        seats.heading(c, text=t); seats.column(c, width=w)
    seats.pack(fill="x", padx=10)
    devs = ttk.Combobox(root, state="readonly", width=90); devs.pack(pady=8)

    def refresh():
        seats.delete(*seats.get_children())
        for s in cfg.seats:
            seats.insert("", "end", iid=s.name, text=s.name, values=(
                s.keyboard or "-", s.mouse or "-",
                f"{s.daily_limit_min}m" if s.daily_limit_min else "∞", f"{s.allowed_from}-{s.allowed_to}"))
        d = be.list_devices(); devs["values"] = [f'{x["kind"]} | {x["name"]} | {x["id"]}' for x in d]
        refresh.d = d
    def add():
        n = simpledialog.askstring("Seat", "Seat name:")
        if n:
            try: cfg.add_seat(n); cfg.save(); refresh()
            except ValueError as e: messagebox.showerror("Error", str(e))
    def assign():
        sel = seats.selection()
        if not sel or devs.current() < 0: return
        d = refresh.d[devs.current()]; cfg.assign(sel[0], d["kind"], d["id"]); cfg.save(); refresh()
    def limit():
        sel = seats.selection()
        if not sel: return
        m = simpledialog.askinteger("Limit", "Daily minutes (0 = unlimited):", minvalue=0)
        if m is not None: cfg.get(sel[0]).daily_limit_min = m; cfg.save(); refresh()
    def apply():
        try: be.apply(cfg); messagebox.showinfo("FahamSeat", "Applied.")
        except Exception as e: messagebox.showerror("Error", str(e))
    bar = ttk.Frame(root); bar.pack(pady=6)
    for t, f in (("Add seat", add), ("Assign device", assign), ("Set limit", limit),
                 ("Refresh", refresh), ("Apply", apply)):
        ttk.Button(bar, text=t, command=f).pack(side="left", padx=4)
    refresh(); root.mainloop()
