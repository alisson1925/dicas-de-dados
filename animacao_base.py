"""
Dicas de Dados - modelo visual dos posts (versao 2, 24/12/2026)

IDENTIDADE ATUAL, definida por Alisson em 24/12/2026. Substitui a anterior
(fundo azul-marinho + mascote), que ficou repetitiva:
  - SEM mascote e sem personagem. mascot() continua existindo, mas nao desenha nada.
  - O visual muda a cada post: 7 estilos (ESTILOS) e 6 formatos (FORMATOS).
    A escolha e automatica pela data e pelo horario; nao fixe cores a mao.
  - O que se mantem: 1080x1350, rodape "Dicas de Dados · Alisson Rodrigues", conteudo correto.

COMO USAR
  1. python animacao_base.py qual            -> mostra estilo e formato de agora
  2. Preencha CONTEUDO[<formato>] com o tema do dia (mesmas chaves do exemplo).
     Se o tema nao couber no formato sorteado, use outro que NAO seja o do post anterior:
     FORMATO=grafico python animacao_base.py ...
  3. python animacao_base.py check           -> quadros de conferencia (check_*.png)
  4. python animacao_base.py video saida.mp4 -> video de 24 s
     python animacao_base.py imagem saida    -> saida-1.png, saida-2.png, saida-3.png
  Limites: gancho ate 3 linhas; codigo ate 4 linhas; tabela e opcoes ate 3; registro ate 6.
  Pode criar cenas novas com as funcoes abaixo. Varie tambem a frase final (FINAIS).
"""
try:
    import cairocffi as cairo
except ImportError:
    import cairo
import datetime, math, os, subprocess, sys

W, H, FPS, DUR = 1080, 1350, 30, 24.0
MX = 80  # margem


def _hex(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


# fundo, texto, apoio, cartao, cor1 (destaque), cor2 (certo), cor3 (erro), fonte do titulo, textura
ESTILOS = {
    "caderno":   ("FBF6E9", "22304A", "7A8194", "FFFFFF", "2F5FD0", "1E8E5A", "D6403A", "DejaVu Serif", "pauta"),
    "terminal":  ("0B0F0C", "D7F5DC", "6F8F78", "141C16", "F2C14E", "4BE37A", "FF6B5E", "DejaVu Sans Mono", "varredura"),
    "editorial": ("FFFFFF", "111111", "777777", "F1F1EF", "E4002B", "0A7D4F", "E4002B", "DejaVu Serif", "faixa"),
    "lousa":     ("234B3C", "F4F1E6", "A9C2B5", "2D5B4A", "FFD96A", "9BE8B0", "FFA08F", "DejaVu Sans", "giz"),
    "painel":    ("E9EDF2", "1C2733", "6B7888", "FFFFFF", "5B3FD6", "118A7E", "D9480F", "DejaVu Sans", "painel"),
    "planta":    ("1D4E89", "FFFFFF", "A9C6E8", "28609F", "FFC857", "8CF0C6", "FFB3A7", "DejaVu Sans Mono", "grade"),
    "cartaz":    ("FF7A2F", "1B1B1B", "5E2A0C", "FFF3E6", "1B1B1B", "0B6B4B", "B3141B", "DejaVu Sans", "raios"),
}
FORMATOS = ["erro", "digitando", "grafico", "antes_depois", "chamado", "quiz"]
FINAIS = {
    "erro": ["Já caiu nessa?", "Onde isso já te pegou?"],
    "digitando": ["Faria de outro jeito?", "Guarde para a próxima consulta."],
    "grafico": ["O que você olharia primeiro?", "Que gráfico você usaria?"],
    "antes_depois": ["Como você padroniza?", "Qual formato aparece mais por aí?"],
    "chamado": ["O que você investigaria agora?", "Teste com os seus registros."],
    "quiz": ["Qual foi a sua resposta?", "Acertou de primeira?"],
}


def _vez():
    agora = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)  # horario de Brasilia
    return agora.date().toordinal() * 2 + (1 if agora.hour >= 15 else 0)


VEZ = int(os.environ.get("VEZ", _vez()))
ESTILO = os.environ.get("ESTILO") or list(ESTILOS)[VEZ % 7]
FORMATO = os.environ.get("FORMATO") or FORMATOS[VEZ % 6]
FINAL = FINAIS[FORMATO][VEZ // 6 % 2]
_e = ESTILOS[ESTILO]
BG, TXT, GRY, CARD, C1, OK, ERR = (_hex(c) for c in _e[:7])
FT, TEXTURA = _e[7], _e[8]
YEL, CYA, PNK, WHT = C1, OK, ERR, TXT  # nomes antigos, agora com as cores do estilo do dia

# ------------------------------------------------------------------ conteudo de exemplo (TROQUE pelo tema do dia)
CONTEUDO = {
    "erro": dict(
        gancho=["Sua soma ignorou", "linhas e ninguém", "percebeu"],
        rotulo_errado="Assim falha", errado=["SELECT SUM(preco + frete)", "FROM pedidos;"],
        porque="Se o frete é NULL, a linha some da soma",
        rotulo_certo="Assim funciona", certo=["SELECT SUM(preco", "  + COALESCE(frete, 0))", "FROM pedidos;"],
        resultado=[("sem tratar", "100"), ("tratado", "150")], nota="Dados fictícios: 80+20 e 50+NULL"),
    "digitando": dict(
        gancho=["Uma consulta,", "quatro linhas,", "uma resposta"],
        codigo=["SELECT setor,", "       COUNT(*) AS total", "FROM chamados", "GROUP BY setor;"],
        notas=["o que eu quero ver", "conta as linhas", "de onde vem", "uma linha por setor"],
        cabecalho=["setor", "total"], linhas=[["Rede", "3"], ["Impressora", "2"], ["Acesso", "1"]], nota="Dados fictícios"),
    "grafico": dict(
        gancho=["O gráfico certo", "responde antes", "da legenda"],
        titulo="Chamados por dia", barras=[("seg", 4), ("ter", 5), ("qua", 12), ("qui", 5), ("sex", 4)],
        destaque=2, conclusao="Quarta teve mais que o dobro", acao="A pergunta útil: o que mudou na quarta?", nota="Dados fictícios"),
    "antes_depois": dict(
        gancho=["Mesma tabela.", "Outra leitura."],
        antes_titulo="ANTES", antes=["12/3/26", "2026-03-12", "12 março", "03.12.2026"], antes_nota="quatro jeitos de escrever a data",
        depois_titulo="DEPOIS", depois=["2026-03-12"] * 4, depois_nota="um padrão só: agora dá para ordenar",
        regra="Padronize a data antes de analisar", nota="Dados fictícios"),
    "chamado": dict(
        gancho=["O mesmo erro", "abriu chamado", "três vezes"],
        titulo="registro.log", linhas=["08:02 login ok", "08:15 falha: timeout", "09:40 login ok", "10:03 falha: timeout", "11:27 cópia concluída", "13:51 falha: timeout"],
        marca="timeout", numero="3", legenda="falhas iguais em 6 registros", acao="Contar repetição mostra o que resolver primeiro", nota="Dados fictícios"),
    "quiz": dict(
        gancho=["Quantas linhas", "voltam?"],
        codigo=["SELECT * FROM clientes", "WHERE cidade = NULL;"], opcoes=["Todas sem cidade", "Nenhuma", "Dá erro"], certa=1,
        porque="Nada é igual a NULL. Use IS NULL.", nota="Tabela fictícia: 5 clientes, 2 sem cidade"),
}


# ------------------------------------------------------------------ ferramentas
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


def text(cr, s, x, y, size, col, alpha=1, align="left", bold=True, mono=False, font=None, maxw=None):
    """Escreve e diminui sozinho se passar de maxw (ou da margem da tela)."""
    cr.select_font_face(font or ("DejaVu Sans Mono" if mono else "DejaVu Sans"), 0, 1 if bold else 0)
    cr.set_font_size(size)
    larg = cr.text_extents(s)[4]
    lim = maxw or (W - 2 * 40 if align == "center" else W - 40 - x if align == "left" else x - 40)
    if larg > lim > 0:
        cr.set_font_size(size * lim / larg)
        larg = lim
    if align == "center":
        x -= larg / 2
    elif align == "right":
        x -= larg
    cr.set_source_rgba(*col, alpha)
    cr.move_to(x, y)
    cr.show_text(s)
    return larg


def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cr.close_path()


def mascot(*a, **k):
    """Aposentado em 24/12/2026: os posts nao usam mais personagem."""


def cartao(cr, x, y, w, h, a=1, borda=None):
    r = {"editorial": 1, "terminal": 6, "planta": 1, "cartaz": 1}.get(ESTILO, 18)
    rrect(cr, x, y, w, h, r); cr.set_source_rgba(*CARD, a); cr.fill()
    if borda or ESTILO in ("planta", "lousa", "terminal"):
        rrect(cr, x, y, w, h, r); cr.set_source_rgba(*(borda or GRY), a * (1 if borda else .6)); cr.set_line_width(5 if borda else 2); cr.stroke()


def tcard():
    return _hex("1B1B1B") if ESTILO == "cartaz" else TXT


def riscar(cr, x1, y1, x2, y2, p, col, lw=8):
    """Traco levemente torto, como feito a mao."""
    if p <= 0:
        return
    cr.set_source_rgb(*col); cr.set_line_width(lw); cr.set_line_cap(1); cr.move_to(x1, y1)
    for i in range(1, 25):
        k = min(i / 24, p)
        cr.line_to(x1 + (x2 - x1) * k, y1 + (y2 - y1) * k + math.sin(k * 9) * 4)
    cr.stroke(); cr.set_line_cap(0)


def fundo(cr, t):
    cr.set_source_rgb(*BG); cr.paint()
    if TEXTURA == "pauta":
        cr.set_line_width(2); cr.set_source_rgba(*C1, .13)
        for y in range(90, H, 54):
            cr.move_to(0, y); cr.line_to(W, y); cr.stroke()
        cr.set_source_rgba(*ERR, .35); cr.move_to(50, 0); cr.line_to(50, H); cr.stroke()
    elif TEXTURA == "varredura":
        cr.set_source_rgba(*OK, .035)
        for y in range(0, H, 8):
            cr.rectangle(0, y, W, 3)
        cr.fill(); cr.set_source_rgba(*OK, .05); cr.rectangle(0, (t * 160) % (H + 200) - 200, W, 200); cr.fill()
    elif TEXTURA == "faixa":
        cr.set_source_rgb(*C1); cr.rectangle(0, 0, W, 26); cr.fill()
        cr.set_source_rgb(*TXT); cr.rectangle(MX, 80, W - 2 * MX, 4); cr.fill()
    elif TEXTURA == "giz":
        cr.set_source_rgba(1, 1, 1, .025)
        for i in range(9):
            cr.save(); cr.translate(150 + i * 110, 200 + (i * 397) % 1000); cr.rotate(-.35); cr.rectangle(-320, -34, 640, 68); cr.fill(); cr.restore()
        cr.set_source_rgb(*_hex("8A5A33")); cr.rectangle(0, 0, W, 22); cr.rectangle(0, H - 22, W, 22); cr.rectangle(0, 0, 22, H); cr.rectangle(W - 22, 0, 22, H); cr.fill()
    elif TEXTURA == "painel":
        cr.set_source_rgb(*C1); cr.rectangle(0, 0, 24, H); cr.fill()
        cr.set_source_rgba(1, 1, 1, .75); cr.rectangle(24, 0, W, 74); cr.fill()
        for i, c in enumerate((ERR, C1, OK)):
            cr.set_source_rgb(*c); cr.arc(W - 130 + i * 38, 37, 10, 0, 7); cr.fill()
    elif TEXTURA == "grade":
        for passo, a in ((36, .07), (180, .16)):
            cr.set_line_width(2); cr.set_source_rgba(1, 1, 1, a)
            for v in range(0, H, passo):
                cr.move_to(0, v); cr.line_to(W, v); cr.move_to(v, 0); cr.line_to(v, H)
            cr.stroke()
    elif TEXTURA == "raios":
        cr.set_source_rgba(1, 1, 1, .10)
        for i in range(12):
            a = i * math.pi / 6 + t * .03
            cr.move_to(W, 0); cr.line_to(W + 2200 * math.cos(a), 2200 * math.sin(a)); cr.line_to(W + 2200 * math.cos(a + .26), 2200 * math.sin(a + .26)); cr.close_path()
        cr.fill()


def rodape(cr, t=None):
    text(cr, "Dicas de Dados · Alisson Rodrigues", W / 2, H - 46, 26, GRY, 1, "center", bold=False)
    if t is not None:
        cr.set_source_rgba(*C1, .9); cr.rectangle(0, H - 8, W * clamp(t / DUR), 8); cr.fill()


def gancho(cr, t, linhas, a=1):
    """Abertura: texto grande que ocupa a tela, cada estilo entra de um jeito."""
    n = len(linhas)
    cr.select_font_face(FT, 0, 1); cr.set_font_size(100)
    tam = min(132, 100 * (W - 2 * MX) / max(cr.text_extents(l)[4] for l in linhas))
    alt = tam * 1.22; y0 = H * .46 - alt * (n - 1) / 2
    for i, l in enumerate(linhas):
        p = ease(prog(t, i * .22, i * .22 + .4)); y = y0 + i * alt
        ult = i == n - 1
        cor = C1 if ult and ESTILO != "cartaz" else TXT
        if ESTILO in ("terminal", "planta"):
            text(cr, l[:int(len(l) * prog(t, i * .3, i * .3 + .4) + .5)], MX, y, tam, cor, a, font=FT, maxw=W - 2 * MX)
        elif ESTILO == "cartaz":
            cr.save(); cr.translate((p - 1) * 700, 0); text(cr, l, MX, y, tam, cor, a, font=FT, maxw=W - 2 * MX); cr.restore()
        else:
            text(cr, l, MX, y + (1 - p) * 50, tam, cor, a * p, font=FT, maxw=W - 2 * MX)
    if a > .9:
        riscar(cr, MX, y0 + (n - 1) * alt + 40, MX + 420, y0 + (n - 1) * alt + 34, ease(prog(t, 1.1, 1.7)), ERR if ESTILO != "editorial" else TXT, 12)


def codigo(cr, linhas, x, y, w, t=99, cps=26, borda=None, size=40, a=1):
    """Bloco de codigo que se digita. Devolve a altura."""
    lh = size * 1.55; h = lh * len(linhas) + 56
    cartao(cr, x, y, w, h, a, borda)
    cr.select_font_face("DejaVu Sans Mono", 0, 1); cr.set_font_size(size)
    size *= min(1, (w - 70) / max(cr.text_extents(l)[4] for l in linhas))
    resta = int(max(0, t) * cps)
    for i, l in enumerate(linhas):
        if resta <= 0:
            break
        s = l[:resta]; resta -= len(l); yy = y + 28 + lh * (i + .72)
        cr.select_font_face("DejaVu Sans Mono", 0, 1); cr.set_font_size(size); cx = x + 35
        for pal in _partes(s):
            chave = pal.strip().upper() == pal.strip() and pal.strip().isalpha() and len(pal.strip()) > 1
            cr.set_source_rgba(*(C1 if chave else tcard()), a); cr.move_to(cx, yy); cr.show_text(pal); cx += cr.text_extents(pal)[4]
        if resta <= 0 and (t * 2) % 1 < .6:
            cr.set_source_rgba(*C1, a); cr.rectangle(cx + 4, yy - size * .8, size * .5, size); cr.fill()
    return h


def _partes(s):
    out, cur = [], ""
    for ch in s:
        if cur and (ch.isalpha() or ch == "_") != (cur[-1].isalpha() or cur[-1] == "_"):
            out.append(cur); cur = ""
        cur += ch
    return out + [cur] if cur else out


def table(cr, x, y, w, title, header, rows, appear=1, dims=None, col=None, alpha=1):
    rh = 78; col = col or C1; dims = dims or [1] * len(rows); n = len(header)
    if title:
        text(cr, title, x + w / 2, y - 22, 34, col if ESTILO != "cartaz" else TXT, alpha, "center", maxw=w)
    cartao(cr, x, y, w, rh * (len(rows) + 1) + 10, alpha)
    for i, h_ in enumerate(header):
        text(cr, h_, x + w * (i + .5) / n, y + 52, 32, col, alpha, "center", maxw=w / n - 16)
    cr.set_source_rgba(*col, alpha); cr.rectangle(x + 20, y + rh, w - 40, 4); cr.fill()
    for r, row in enumerate(rows):
        a = alpha * ease(prog(appear, r / (len(rows) + 1), (r + 1.2) / (len(rows) + 1))) * dims[r]
        for i, v in enumerate(row):
            text(cr, v, x + w * (i + .5) / n, y + rh * (r + 1) + 54, 34, ERR if v == "NULL" else tcard(), a, "center", bold=v == "NULL", maxw=w / n - 16)


def rotulo(cr, s, x, y, col, a=1):
    cr.select_font_face("DejaVu Sans", 0, 1); cr.set_font_size(32); w = cr.text_extents(s)[4]
    cr.set_source_rgba(*col, a); cr.rectangle(x, y - 42, w + 44, 58); cr.fill()
    claro = sum(col) / 3 > .55
    text(cr, s, x + 22, y - 2, 32, (.08, .08, .08) if claro else (1, 1, 1), a)


def fecho(cr, t, ini, frase):
    p = back(prog(t, ini, ini + .5))
    text(cr, frase, MX, 1190 + (1 - p) * 40, 50, TXT if ESTILO == "cartaz" else C1, clamp(p), font=FT, maxw=W - 2 * MX)


# ------------------------------------------------------------------ os 6 formatos (t de 0 a 24 s)
def f_erro(cr, t, c):
    if t < 3.2:
        return gancho(cr, t, c["gancho"])
    t -= 3.2
    rotulo(cr, c["rotulo_errado"], MX, 170, ERR, ease(prog(t, 0, .4)))
    h = codigo(cr, c["errado"], MX, 200, W - 2 * MX, t - .2, 24)
    riscar(cr, MX + 20, 200 + h * .5, W - MX - 20, 200 + h * .46, ease(prog(t, 4, 4.7)), ERR, 10)
    text(cr, c["porque"], MX, 200 + h + 62, 36, TXT, ease(prog(t, 4.6, 5.1)), maxw=W - 2 * MX, bold=False)
    if t > 7:
        y = 200 + h + 170; rotulo(cr, c["rotulo_certo"], MX, y, OK, ease(prog(t, 7, 7.4)))
        h2 = codigo(cr, c["certo"], MX, y + 30, W - 2 * MX, t - 7.3, 24, OK)
        y2 = y + 30 + h2 + 40
        for i, (n, v) in enumerate(c["resultado"]):
            p = back(prog(t, 11.5 + i * .5, 12 + i * .5)); x = MX + i * 470; w = 450
            cartao(cr, x, y2, w, 170, clamp(p))
            text(cr, n, x + w / 2, y2 + 48, 30, tcard(), clamp(p), "center", bold=False, maxw=w - 30)
            text(cr, v, x + w / 2, y2 + 134, 78 * max(.3, p), ERR if i == 0 else OK, clamp(p), "center", maxw=w - 30)
    text(cr, c["nota"], MX, 1120, 26, GRY, ease(prog(t, 12.5, 13)), bold=False)
    fecho(cr, t, 14.5, FINAL)


def f_digitando(cr, t, c):
    if t < 2.8:
        return gancho(cr, t, c["gancho"])
    t -= 2.8; ini = 0; lh = 110
    cartao(cr, MX, 150, W - 2 * MX, lh * len(c["codigo"]) + 40)
    for i, l in enumerate(c["codigo"]):
        y = 212 + i * lh
        n = int(max(0, t - ini) * 20); text(cr, l[:n], MX + 36, y, 44, tcard(), 1, mono=True, maxw=W - 2 * MX - 72 if n >= len(l) else None)
        fim = ini + len(l) / 20
        text(cr, "> " + c["notas"][i], MX + 36, y + 44, 30, C1, ease(prog(t, fim + .1, fim + .5)), bold=False, maxw=W - 2 * MX - 72)
        ini = fim + 1.1
    y = 150 + lh * len(c["codigo"]) + 40 + 50
    if t > ini:
        table(cr, MX, y, W - 2 * MX, "", c["cabecalho"], c["linhas"], prog(t, ini, ini + 1.5), alpha=ease(prog(t, ini, ini + .4)))
    text(cr, c["nota"], MX, 1130, 26, GRY, ease(prog(t, ini + 1, ini + 1.5)), bold=False)
    fecho(cr, t, 15.5, FINAL)


def f_grafico(cr, t, c):
    if t < 2.8:
        return gancho(cr, t, c["gancho"])
    t -= 2.8; b = c["barras"]; mx = max(v for _, v in b); base, topo = 850, 300; lw = (W - 2 * MX) / len(b); foco = ease(prog(t, 4.5, 5.3))
    text(cr, c["titulo"], MX, 180, 56, TXT, ease(prog(t, 0, .4)), font=FT, maxw=W - 2 * MX)
    cr.set_source_rgb(*TXT); cr.rectangle(MX, base, (W - 2 * MX) * ease(prog(t, .2, .9)), 5); cr.fill()
    for i, (n, v) in enumerate(b):
        p = back(prog(t, .8 + i * .35, 1.5 + i * .35)); h = (base - topo) * v / mx * p; x = MX + lw * i + lw * .14; d = i == c["destaque"]
        cor = tuple(g + (k - g) * foco for g, k in zip(GRY, ERR)) if d else GRY
        cr.set_source_rgba(*cor, 1 if d else 1 - .45 * foco); cr.rectangle(x, base - h, lw * .72, h); cr.fill()
        text(cr, n, x + lw * .36, base + 50, 34, TXT, clamp(p), "center", bold=False, maxw=lw)
        text(cr, str(v), x + lw * .36, base - h - 18, 46 if d else 36, ERR if d and foco > .5 else TXT, clamp(p), "center", maxw=lw)
    x = MX + lw * (c["destaque"] + .5)
    cr.save(); cr.set_source_rgba(*ERR, foco); cr.set_line_width(8); cr.translate(x, base - (base - topo) - 34); cr.scale(1, .62); cr.new_path(); cr.arc(0, 0, 74, -1.4, -1.4 + 6.5 * max(.01, foco)); cr.restore(); cr.stroke()
    text(cr, c["conclusao"], MX, 990, 46, TXT, ease(prog(t, 6, 6.6)), maxw=W - 2 * MX)
    text(cr, c["acao"], MX, 1056, 36, TXT, ease(prog(t, 8.5, 9.1)), bold=False, maxw=W - 2 * MX)
    text(cr, c["nota"], MX, 1112, 26, GRY, ease(prog(t, 9, 9.5)), bold=False)
    fecho(cr, t, 13, FINAL)


def f_antes_depois(cr, t, c):
    if t < 2.6:
        return gancho(cr, t, c["gancho"])
    t -= 2.6

    def lado(tit, itens, nota, cor, tt):
        rotulo(cr, tit, MX, 190, cor)
        for i, s in enumerate(itens):
            p = ease(prog(tt, .2 + i * .3, .6 + i * .3)); y = 230 + i * 150
            cartao(cr, MX + (1 - p) * 60, y, W - 2 * MX, 126, p, cor if cor == OK else None)
            text(cr, s, MX + 40, y + 82, 54, tcard(), p, mono=True, maxw=W - 2 * MX - 80)
        text(cr, nota, MX, 230 + len(itens) * 150 + 50, 38, TXT, ease(prog(tt, 1.6, 2.1)), bold=False, maxw=W - 2 * MX)
    lado(c["antes_titulo"], c["antes"], c["antes_nota"], ERR, t)
    k = ease(prog(t, 5.5, 7.0)) * W
    if k > 0:
        cr.save(); cr.rectangle(0, 0, k, H - 100); cr.clip(); fundo(cr, t); lado(c["depois_titulo"], c["depois"], c["depois_nota"], OK, 9); cr.restore()
        if k < W - 2:
            cr.set_source_rgb(*C1); cr.rectangle(k - 5, 0, 10, H - 100); cr.fill()
    text(cr, c["regra"], MX, 1040, 44, TXT, ease(prog(t, 8.5, 9.1)), maxw=W - 2 * MX)
    text(cr, c["nota"], MX, 1100, 26, GRY, ease(prog(t, 9, 9.5)), bold=False)
    fecho(cr, t, 13, FINAL)


def f_chamado(cr, t, c):
    if t < 2.8:
        return gancho(cr, t, c["gancho"])
    t -= 2.8; ls = c["linhas"]; h = 100 + 82 * len(ls); foco = prog(t, 5, 6.5)
    cartao(cr, MX, 130, W - 2 * MX, h); cr.set_source_rgba(*GRY, .35); cr.rectangle(MX, 200, W - 2 * MX, 3); cr.fill()
    text(cr, c["titulo"], MX + 36, 180, 32, C1, 1, mono=True); m = 0
    for i, l in enumerate(ls):
        p = ease(prog(t, .3 + i * .45, .7 + i * .45)); y = 262 + i * 82; tem = c["marca"] in l
        if tem:
            k = ease(prog(foco, m * .3, m * .3 + .35)); m += 1
            cr.set_source_rgba(*ERR, .28 * k); cr.rectangle(MX + 20, y - 46, (W - 2 * MX - 40) * k, 66); cr.fill()
        text(cr, l, MX + 36, y, 38, tcard(), p * (1 if tem else 1 - .55 * foco), mono=True, bold=tem, maxw=W - 2 * MX - 72)
    y = 130 + h + 190; p = back(prog(t, 7.5, 8.1))
    w = text(cr, c["numero"], MX, y, 210 * max(.2, p), ERR, clamp(p), font=FT)
    text(cr, c["legenda"], MX + w + 40, y - 60, 40, TXT, ease(prog(t, 8, 8.5)), maxw=W - 2 * MX - w - 40)
    text(cr, c["acao"], MX, y + 72, 36, TXT, ease(prog(t, 10.5, 11)), bold=False, maxw=W - 2 * MX)
    text(cr, c["nota"], MX, y + 122, 26, GRY, ease(prog(t, 11, 11.5)), bold=False)
    fecho(cr, t, 14, FINAL)


def f_quiz(cr, t, c):
    p = ease(prog(t, 0, .5)); y = 220
    for i, l in enumerate(c["gancho"]):
        text(cr, l, MX, y + i * 100 + (1 - p) * 40, 84, C1 if i and ESTILO != "cartaz" else TXT, p, font=FT, maxw=W - 2 * MX)
    y += 100 * len(c["gancho"]) - 20; h = codigo(cr, c["codigo"], MX, y, W - 2 * MX, t - .8, 26); y += h + 50; rev = prog(t, 12, 12.6)
    for i, o in enumerate(c["opcoes"]):
        a = ease(prog(t, 3.6 + i * .4, 4 + i * .4)); yy = y + i * 120; certa = i == c["certa"]
        cartao(cr, MX, yy, W - 2 * MX, 100, a * (1 if certa else 1 - .6 * rev), OK if certa and rev > 0 else None)
        cr.set_source_rgba(*(OK if certa and rev > 0 else C1), a * (1 if certa else 1 - .6 * rev)); cr.arc(MX + 60, yy + 50, 30, 0, 7); cr.fill()
        cor = OK if certa and rev > 0 else C1
        text(cr, "ABC"[i], MX + 60, yy + 62, 34, (.08, .08, .08) if sum(cor) / 3 > .55 else (1, 1, 1), a, "center")
        text(cr, o, MX + 120, yy + 64, 40, tcard(), a * (1 if certa else 1 - .6 * rev), maxw=W - 2 * MX - 160)
    y += 120 * len(c["opcoes"]) + 30
    if 5 < t < 12:
        cr.set_source_rgba(*GRY, .4); cr.rectangle(MX, y, W - 2 * MX, 16); cr.fill(); cr.set_source_rgb(*C1); cr.rectangle(MX, y, (W - 2 * MX) * (1 - prog(t, 5, 12)), 16); cr.fill()
    text(cr, c["porque"], MX, y + 30, 42, TXT, ease(prog(t, 12.8, 13.3)), maxw=W - 2 * MX)
    text(cr, c["nota"], MX, y + 80, 26, GRY, ease(prog(t, 3, 3.5)), bold=False)
    fecho(cr, t, 17, FINAL)


CENAS = dict(erro=f_erro, digitando=f_digitando, grafico=f_grafico, antes_depois=f_antes_depois, chamado=f_chamado, quiz=f_quiz)


def frame(cr, t):
    fundo(cr, t)
    CENAS[FORMATO](cr, t, CONTEUDO[FORMATO])
    rodape(cr, t)


def main(modo="check", saida="saida"):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    print("estilo:", ESTILO, "| formato:", FORMATO, "| final:", FINAL)
    if modo == "qual":
        return
    if modo in ("check", "imagem"):
        tempos = [1.9, 7.0, 11.5, 16.0, 23.0] if modo == "check" else [5.5, 10.0, 23.9] if FORMATO == "quiz" else [2.4, 8.0, 23.9]
        for i, tt in enumerate(tempos):
            frame(cr, tt); surf.write_to_png(f"check_{i + 1}.png" if modo == "check" else f"{saida}-{i + 1}.png")
        return
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        frame(cr, i / FPS); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close()
    if ff.wait():
        sys.exit("ffmpeg falhou")


if __name__ == "__main__":
    main(*sys.argv[1:])
