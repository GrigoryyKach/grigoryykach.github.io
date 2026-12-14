"""Small colour helpers (WCAG 2.x contrast in sRGB) used by build.py and check.py."""

LIGHT_BG, LIGHT_CARD = "#fafafa", "#ffffff"
DARK_BG, DARK_CARD = "#141415", "#19191b"
WHITE, INK = "#ffffff", "#141415"


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hexs(c):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(v))) for v in c)


def lum(h):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = lum(a), lum(b)
    if la < lb:
        la, lb = lb, la
    return (la + 0.05) / (lb + 0.05)


def mix(a, b, t):
    """a moved towards b by t (0..1)."""
    ra, rb = rgb(a), rgb(b)
    return hexs(tuple(ra[i] + (rb[i] - ra[i]) * t for i in range(3)))


def push(fg, toward, bgs, need):
    """Move fg towards `toward` until it has `need`:1 on every colour in bgs."""
    t = 0.0
    while t <= 1.0:
        c = mix(fg, toward, t)
        if all(contrast(c, b) >= need for b in bgs):
            return c
        t += 0.02
    return toward


def button_pair(accent, need=4.5):
    """Fill and text colour for a button: keeps the accent when white or ink text already passes, else nudges it."""
    best = None
    for on, toward in ((WHITE, "#000000"), (INK, "#ffffff")):
        t = 0.0
        while t <= 1.0:
            c = mix(accent, toward, t)
            if contrast(c, on) >= need:
                if best is None or t < best[0]:
                    best = (t, c, on)
                break
            t += 0.02
    return best[1], best[2]


def accent_vars(dark_hex, light_hex):
    """Per-app colours for both themes: solid fill, text on it, and an accent readable as text on the page."""
    fill_l, on_l = button_pair(light_hex)
    fill_d, on_d = button_pair(dark_hex)
    text_l = push(light_hex, "#000000", [LIGHT_BG, LIGHT_CARD], 5.2)
    text_d = push(dark_hex, "#ffffff", [DARK_BG, DARK_CARD], 5.2)
    return {"line": (light_hex, dark_hex), "fill": (fill_l, fill_d), "on": (on_l, on_d), "text": (text_l, text_d)}
