from faham_seat.config import Config
def test_flow(tmp_path):
    c = Config(); c.add_seat("A"); c.add_seat("B")
    c.assign("A", "keyboard", "k1"); c.assign("B", "keyboard", "k1")
    assert c.get("A").keyboard is None and c.get("B").keyboard == "k1"
    s = c.get("B"); s.daily_limit_min = 10; s.used_today_min = 10
    assert not s.can_run("12:00")
    p = tmp_path / "c.json"; c.save(str(p)); assert Config.load(str(p)).get("B").keyboard == "k1"
