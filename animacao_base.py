import cairocffi as cairo, math, subprocess, sys

W, H, FPS, DUR = 1080, 1350, 30, 27.0
BG = (0.063, 0.086, 0.184)
YEL = (1.0, 0.788, 0.235)
CYA = (0.239, 0.839, 0.816)
PNK = (1.0, 0.42, 0.545)
WHT = (1, 1, 1)
GRY = (0.45, 0.5, 0.62)
CARD = (0.11, 0.145, 0.29)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def back(x):
    x = clamp(x)
    c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def prog(t, a, b):
    return clamp((t - a) / (b - a))


def text(cr, s, x, y, size, col, alpha=1, align="left", bold=True, mono=False):
    cr.select_font_face("DejaVu Sans Mono" if mono else "DejaVu Sans", 0, 1 if bold else 0)
    cr.set_font_size(size)
    ext = cr.text_extents(s)
    if align == "center":
        x -= ext[4] / 2
    elif align == "right":
        x -= ext[4]
    cr.set_source_rgba(*col, alpha)
    cr.move_to(x, y)
    cr.show_text(s)


def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cr.close_path()


def mascot(cr, cx, cy, s, t, alpha=1):
    """Original mascot: a friendly database cylinder."""
    bob = math.sin(t * 4) * 8 * s
    cy += bob
    w, h = 150 * s, 170 * s
    cr.save()
    cr.push_group()
    # shadow
    cr.set_source_rgba(0, 0, 0, 0.25)
    cr.save(); cr.translate(cx, cy + h / 2 + 30 * s - bob); cr.scale(w / 2, 12 * s); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.fill()
    # body
    cr.set_source_rgb(*CYA)
    cr.rectangle(cx - w / 2, cy - h / 2, w, h); cr.fill()
    cr.save(); cr.translate(cx, cy + h / 2); cr.scale(w / 2, 22 * s); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.fill()
    # bands
    cr.set_source_rgb(0.18, 0.66, 0.65)
    for yy in (-h / 6, h / 6):
        cr.save(); cr.translate(cx, cy + yy); cr.scale(w / 2, 22 * s); cr.arc(0, 0, 1, 0, math.pi); cr.restore()
        cr.set_line_width(6 * s); cr.stroke()
    # top
    cr.set_source_rgb(0.55, 0.95, 0.92)
    cr.save(); cr.translate(cx, cy - h / 2); cr.scale(w / 2, 22 * s); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.fill()
    # eyes (blink)
    blink = 0.12 if (t % 3.2) < 0.12 else 1
    for ex in (-30 * s, 30 * s):
        cr.set_source_rgb(1, 1, 1)
        cr.save(); cr.translate(cx + ex, cy - 30 * s); cr.scale(17 * s, 20 * s * blink); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.fill()
        cr.set_source_rgb(*BG)
        cr.save(); cr.translate(cx + ex + 3 * s, cy - 28 * s); cr.scale(8 * s, 10 * s * blink); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.fill()
    # smile
    cr.set_source_rgb(*BG); cr.set_line_width(6 * s)
    cr.arc(cx, cy + 5 * s, 26 * s, 0.15 * math.pi, 0.85 * math.pi); cr.stroke()
    # cheeks
    cr.set_source_rgba(*PNK, 0.6)
    for ex in (-55 * s, 55 * s):
        cr.arc(cx + ex, cy + 8 * s, 10 * s, 0, 2 * math.pi); cr.fill()
    cr.pop_group_to_source()
    cr.paint_with_alpha(alpha)
    cr.restore()


CLI = ["Ana", "Bruno", "Carla"]
PED = [("Ana", "101"), ("Carla", "103"), ("Davi", "104")]
RH = 78


def table(cr, x, y, w, title, header, rows, appear, dims, col, alpha=1):
    # title
    text(cr, title, x + w / 2, y - 22, 34, col, alpha, "center")
    rrect(cr, x, y, w, RH * (len(rows) + 1) + 10, 22)
    cr.set_source_rgba(*CARD, alpha); cr.fill()
    rrect(cr, x, y, w, RH, 22); cr.set_source_rgba(*col, 0.25 * alpha); cr.fill()
    n = len(header)
    for i, hname in enumerate(header):
        text(cr, hname, x + w * (i + 0.5) / n, y + 50, 28, col, alpha, "center")
    for r, row in enumerate(rows):
        a = alpha * ease(prog(appear, r * 0.25, r * 0.25 + 0.35)) * dims[r]
        yy = y + RH * (r + 1) + 52
        for i, v in enumerate(row):
            c = PNK if v == "NULL" else WHT
            text(cr, v, x + w * (i + 0.5) / n, yy, 32, c, a, "center", bold=(v == "NULL"), mono=(v == "NULL"))


def frame(cr, t):
    cr.set_source_rgb(*BG); cr.paint()
    # subtle dotted background
    cr.set_source_rgba(1, 1, 1, 0.04)
    for gx in range(0, W, 54):
        for gy in range(0, H, 54):
            cr.arc(gx + (t * 10) % 54, gy, 2.5, 0, 2 * math.pi); cr.fill()

    # footer brand
    text(cr, "Dicas de Dados · Alisson Rodrigues", W / 2, H - 40, 26, GRY, 1, "center", bold=False)

    # ---------- Scene 1: title (0-4.5)
    if t < 4.8:
        a = 1 - prog(t, 4.2, 4.8)
        p1 = back(prog(t, 0.2, 0.8)); p2 = back(prog(t, 0.6, 1.2)); p3 = back(prog(t, 1.0, 1.6))
        text(cr, "Você sabe a diferença", W / 2, 300 + (1 - p1) * 60, 62, WHT, a * clamp(p1), "center")
        text(cr, "entre INNER JOIN", W / 2, 390 + (1 - p2) * 60, 74, YEL, a * clamp(p2), "center")
        text(cr, "e LEFT JOIN?", W / 2, 480 + (1 - p3) * 60, 74, CYA, a * clamp(p3), "center")
        s = back(prog(t, 1.4, 2.2))
        mascot(cr, W / 2, 820 + (1 - s) * 400, 1.6, t, a)
        if t > 2.4:
            pb = ease(prog(t, 2.4, 2.9))
            rrect(cr, W / 2 - 300, 1060, 600, 90, 45); cr.set_source_rgba(*PNK, a * pb); cr.fill()
            text(cr, "Explico em 20 segundos!", W / 2, 1118, 36, WHT, a * pb, "center")
        return

    # ---------- Tables (4.8 - 23)
    if t < 23.3:
        fade = 1 - prog(t, 22.7, 23.3)
        sl = ease(prog(t, 4.8, 5.6)); sr = ease(prog(t, 5.0, 5.8))
        mode = "inner" if t < 15.5 else "left"
        # dims
        dl = [1, 1, 1]; dr = [1, 1, 1]
        if 9.0 <= t < 15.5:
            k = ease(prog(t, 9.0, 9.6))
            dl = [1, 1 - 0.75 * k, 1]; dr = [1, 1, 1 - 0.75 * k]
        elif t >= 15.5:
            k = ease(prog(t, 15.5, 16.1))
            dl = [1, 1, 1]; dr = [1, 1, 1 - 0.75 * k]
        lx = 60 - (1 - sl) * 600; rx = 560 + (1 - sr) * 600
        table(cr, lx, 300, 460, "clientes", ["nome"], [[c] for c in CLI], prog(t, 5.4, 7.0), dl, YEL, fade)
        table(cr, rx, 300, 460, "pedidos", ["cliente", "pedido"], [list(p) for p in PED], prog(t, 5.8, 7.4), dr, CYA, fade)

        # question bubble
        if 7.4 <= t < 9.2:
            pb = back(prog(t, 7.4, 7.9)) * (1 - prog(t, 8.8, 9.2))
            text(cr, "Juntando pelo nome do cliente...", W / 2, 760, 38, WHT, clamp(pb), "center")

        # connections
        if t >= 9.0:
            pc = ease(prog(t, 9.6, 10.6))
            cr.set_line_width(6)
            for li, ri in ((0, 0), (2, 1)):
                y1 = 300 + RH * (li + 1) + 40; y2 = 300 + RH * (ri + 1) + 40
                x1 = 60 + 460 - 40; x2 = 560 + 40
                cr.set_source_rgba(*YEL, fade * pc)
                cr.move_to(x1, y1)
                cr.line_to(x1 + (x2 - x1) * pc, y1 + (y2 - y1) * pc); cr.stroke()

        # label + result
        lab_col = YEL if mode == "inner" else PNK
        lab = "INNER JOIN" if mode == "inner" else "LEFT JOIN"
        sw = prog(t, 15.2, 15.8)
        lp = back(prog(t, 9.0, 9.5)) if mode == "inner" else back(prog(t, 15.5, 16.0))
        rrect(cr, W / 2 - 210, 140, 420, 90, 45)
        cr.set_source_rgba(*lab_col, fade * clamp(lp) * (1 - (sw if mode == "inner" else 0))); cr.fill()
        text(cr, lab, W / 2, 202, 48, BG, fade * clamp(lp) * (1 - (sw if mode == "inner" else 0)), "center")

        if mode == "inner":
            rows = [["Ana", "101"], ["Carla", "103"]]
            ap = prog(t, 10.8, 12.0)
            ra = fade * (1 - prog(t, 15.0, 15.5))
            expl = "Só quem aparece nas DUAS tabelas"
            ec = YEL
        else:
            rows = [["Ana", "101"], ["Bruno", "NULL"], ["Carla", "103"]]
            ap = prog(t, 16.4, 17.8)
            ra = fade
            expl = "Todos da esquerda; sem par vira NULL"
            ec = PNK
        if ap > 0 and ra > 0:
            ry = 780
            table(cr, W / 2 - 280, ry, 560, "resultado", ["nome", "pedido"], rows, ap, [1] * len(rows), lab_col, ra * ease(prog(ap, 0, 0.2)))
            ep = ease(prog(ap, 0.6, 1.0))
            text(cr, expl, W / 2, ry + RH * (len(rows) + 1) + 80, 34, ec, ra * ep, "center")
        # mascot peeking corner
        mascot(cr, 110, 1210, 0.5, t, fade * ease(prog(t, 6, 6.8)))
        return

    # ---------- Scene 5: recap (23.3 - 27)
    p = lambda a: back(prog(t, a, a + 0.5))
    text(cr, "Resumindo", W / 2, 230, 64, WHT, clamp(p(23.4)), "center")
    rrect(cr, 90, 300, 900, 170, 30); cr.set_source_rgba(*YEL, 0.15 * clamp(p(23.8))); cr.fill()
    text(cr, "INNER JOIN", 130, 370, 44, YEL, clamp(p(23.8)))
    text(cr, "só os registros que combinam", 130, 430, 36, WHT, clamp(p(23.9)), bold=False)
    rrect(cr, 90, 500, 900, 170, 30); cr.set_source_rgba(*PNK, 0.15 * clamp(p(24.3))); cr.fill()
    text(cr, "LEFT JOIN", 130, 570, 44, PNK, clamp(p(24.3)))
    text(cr, "tudo da esquerda + o que combinar", 130, 630, 36, WHT, clamp(p(24.4)), bold=False)
    mascot(cr, W / 2, 870, 1.2, t, clamp(p(24.6)))
    text(cr, "Salve para revisar depois!", W / 2, 1130, 44, CYA, clamp(p(25.2)), "center")


def main(out, only=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cr = cairo.Context(surf)
    if only is not None:
        for tt in only:
            frame(cr, tt); surf.write_to_png(f"/home/claude/video/check_{tt:.1f}.png")
        return
    n = int(DUR * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        frame(cr, i / FPS); surf.flush()
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close()
    if ff.wait() == 0:
        import os; os.replace(out + ".tmp.mp4", out)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        main(None, [2.8, 8.0, 13.0, 19.0, 26.0])
    else:
        main("/home/claude/video/INNER_JOIN_vs_LEFT_JOIN.mp4")
