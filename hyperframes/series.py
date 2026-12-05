"""Parts every numbered whodunit case reuses (spec 2026-12-05 follow hook).

- case_tag(n): the "CASE #n · NEW CASE DAILY" pill on frame 0, so a viewer sees it is a daily series.
- reveal_card(...): a hidden full-screen "CASE #prev SOLVED" card with the previous culprit, shown near the end,
  so the only place to get yesterday's answer is today's video.
- reveal_js(...): cut to the card on "yesterday's" and back to the scene (= frame 0) on "follow", keeping the loop.
"""

from characters import character

GOLD = "#ffd23f"

SERIES_CSS = """
#casetag { position:absolute; left:90px; top:375px; padding:4px 18px; border-radius:14px; background:%(g)s; color:#111;
  font-size:30px; letter-spacing:1px; white-space:nowrap; box-shadow:0 5px 0 #000; }
.rv { position:absolute; left:90px; right:90px; top:170px; height:980px; }
.rvhd { position:absolute; left:0; right:0; top:0; text-align:center; font-size:76px; color:%(g)s; text-shadow:0 8px 0 #000;
  white-space:nowrap; }
.rvb { position:absolute; left:50%%; top:150px; width:540px; margin-left:-270px; }
.rvname { position:absolute; left:0; right:0; top:780px; text-align:center; }
.rvname span { display:inline-block; padding:14px 34px; border-radius:26px; border:6px solid #111; color:#111; font-size:60px;
  box-shadow:0 10px 0 #000; white-space:nowrap; }
""" % {"g": GOLD}


def case_tag(n: int) -> str:
    return f'<div id="casetag">CASE #{n} &middot; NEW CASE DAILY</div>'


def reveal_card(prev_no: int, role: str, colour: str, ch: dict) -> str:
    """No suspect letter: a big "B" right after today's B card reads as today's answer (review 2026-12-05)."""
    return (f'<div class="view" id="RV" style="opacity:0"><div class="rv"><div class="rvhd">CASE #{prev_no} SOLVED</div>'
            f'<div class="rvb" id="rvb">{character("rv", width=540, **ch)}</div>'
            f'<div class="rvname"><span style="background:{colour}">THE {role}</span></div></div></div>')


def reveal_js(t_show: float, t_back: float, prev_view: str) -> list[list]:
    pop = 'tl.fromTo("#%s",{scale:1.25},{scale:1,duration:.22,ease:"back.out(2.5)",immediateRender:false},@);'
    a, b = round(t_show, 3), round(t_back, 3)
    return [[a, f'tl.set("#{prev_view}",{{opacity:0}},@);'], [a, 'tl.set("#RV",{opacity:1},@);'], [a, pop % "rvb"],
            [b, 'tl.set("#RV",{opacity:0},@);'], [b, 'tl.set("#S",{opacity:1},@);'], [b, pop % "S"]]
