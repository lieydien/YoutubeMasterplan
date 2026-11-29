"""Small GSAP tween helpers for custom scenes: [offset, js] pairs where "@" becomes the absolute time."""


def blink(cid, offs):
    return [[o, f'tl.to("#{cid}-eyes",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},@);'] for o in offs]


def bob(cid, off, dur, amp=8):
    reps = max(1, int(dur / 1.1))
    return [[off, f'tl.to("#{cid}",{{y:-{amp},duration:1.1,yoyo:true,repeat:{reps},ease:"sine.inOut"}},@);']]


def loop_bob(cid, off, end, amp=8, half=1.1):
    """Bob from `off` to at most `end` with an even number of half-cycles, so it ends back at y:0 (loop-safe)."""
    n = max(2, int((end - off) / half) // 2 * 2)
    d = (end - off) / n
    return [[off, f'tl.to("#{cid}",{{y:-{amp},duration:{d:.4f},yoyo:true,repeat:{n - 1},ease:"sine.inOut"}},@);']]
