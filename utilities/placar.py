#!/usr/bin/env python3
"""BobZ Placar: leitor/gravador dos BINs de placar do PES 2021 / FL27.

  placar.py info    <bin>                 contêiner, texturas e contagem de textos
  placar.py textos  <bin>                 elementos de texto (fonte, escala, alinhamento)
  placar.py extrair <bin> <pasta>         texNNN.dds
  placar.py aplicar <bin> <receita.json> -o <saida.bin>
  placar.py --teste                       autoteste

Formato (conferido nos BINs do FL27, 11/12/2026):
  [WESYS zlib opcional: 3 bytes + "WESYS" + u32 LE comprimido + u32 LE real]
  -> cabeçalho (u32 LE em 0x08 = início do TXP2, 0x30 ou 0x40; u32 LE em 0x0C =
  tamanho do TXP2; nome afp_*.apk em 0x14) -> TXP2 (campos big-endian; nº de
  texturas em +0x18, tabela em +0x1C com nome, tamanho, offset) -> blobs no fim:
  u32 BE tamanho real, u32 BE tamanho comprimido (0 = TXDT cru), LZSS clássico
  (janela 4096, escrita inicial 0xFEE). TXDT: 0x40 de cabeçalho (w em +0x10,
  h em +0x12, formato em +0x17): 0x15 = 32 bpp com bytes A,R,G,B; 0x1A = DXT5 com
  as palavras de 16 bits trocadas. O DDS extraído é BGRA / DXT5 comuns.
  Texto: bytecode AFP `73 45 <objeto> <valor> 40 <propriedade>` (szneto, Evoweb 107580).
  Reimportar textura exige mesma largura, altura e formato da original.

Receita JSON:
  {
   "textos":  [{"n": 12, "fonte": "0C", "alinhamento": 1, "escala": 1}],
   "texturas": {"tex001": "novo.dds"}}
"""
import json, re, struct, sys, zlib
from pathlib import Path

FMT = {0x15: "BGRA8", 0x1A: "DXT5"}


def base(d):
    """Início do TXP2: u32 LE em 0x08 (0x30, ou 0x40 quando o nome afp_*.apk é longo)."""
    return struct.unpack_from("<I", d, 8)[0]


def ler(caminho):
    """Devolve (dados descomprimidos, prefixo WESYS de 3 bytes ou None)."""
    d = Path(caminho).read_bytes()
    prefixo = d[:3] if d[3:8] == b"WESYS" else None  # visto: 00 10 01, 00 01 01, ff 10 01
    if prefixo is not None:
        d = zlib.decompress(d[16:])
    if len(d) < 0x40 or d[base(d):base(d) + 4] != b"TXP2":
        raise SystemExit(f"{caminho}: não é um BIN de menu/placar (sem TXP2)")
    return bytearray(d), prefixo


def gravar(caminho, d, prefixo):
    d = bytes(d)
    if prefixo is not None:
        z = zlib.compress(d, 9)
        d = prefixo + b"WESYS" + struct.pack("<II", len(z), len(d)) + z
    with Path(caminho).open("xb") as output:
        output.write(d)


def unlzss(src, n):
    win, r, out, i = bytearray(4096), 0xFEE, bytearray(), 0
    while len(out) < n:
        flags = src[i]; i += 1
        for b in range(8):
            if len(out) >= n:
                break
            if flags >> b & 1:
                c = src[i]; i += 1
                out.append(c); win[r] = c; r = (r + 1) & 4095
            else:
                p = src[i] | (src[i + 1] & 0xF0) << 4
                for k in range((src[i + 1] & 15) + 3):
                    c = win[(p + k) & 4095]
                    out.append(c); win[r] = c; r = (r + 1) & 4095
                i += 2
    return bytes(out[:n])


def lzss(dados):
    # shortcut: só procura repetição a 4 bytes (pixel igual ao anterior) e a 1 byte;
    # cobre fundo transparente e cor chapada. Trocar por cadeia de hash se a taxa
    # ficar longe da do arquivo original em atlas muito detalhados.
    n, out, i = len(dados), bytearray(), 0
    while i < n:
        flags, grupo = 0, bytearray()
        for b in range(8):
            if i >= n:
                break
            melhor = dist = 0
            for dd in (4, 1):
                if dd > i or dados[i] != dados[i - dd]:
                    continue
                m = min(18, n - i)
                if dados[i:i + m] == dados[i - dd:i - dd + m]:
                    k = m
                else:
                    k = 1
                    while dados[i + k] == dados[i - dd + k]:
                        k += 1
                if k > melhor:
                    melhor, dist = k, dd
                if melhor == 18:
                    break
            if melhor >= 3:
                pos = (0xFEE + i - dist) & 4095
                grupo += bytes((pos & 0xFF, (pos >> 8) << 4 | (melhor - 3)))
                i += melhor
            else:
                flags |= 1 << b
                grupo.append(dados[i])
                i += 1
        out.append(flags)
        out += grupo
    return bytes(out)


def texturas(d):
    """[(nome, pos_da_entrada_na_tabela, offset_absoluto, tamanho_do_blob)]"""
    U = lambda o: struct.unpack_from(">I", d, base(d) + o)[0]
    n, tab = U(0x18), U(0x1C)
    out = []
    for i in range(n):
        e = base(d) + tab + 12 * i
        nome_o, tam, off = struct.unpack_from(">III", d, e)
        fim = d.index(0, base(d) + nome_o)
        out.append((d[base(d) + nome_o:fim].decode("latin1"), e, base(d) + off, tam))
        if base(d) + off + tam > len(d):
            raise SystemExit("textura além do fim do arquivo")
    return out


def _cauda_so_texturas(d, texs):
    """Condição para regravar: do primeiro blob ao fim do arquivo só há blobs (em qualquer
    ordem) e enchimento curto. Assim, deslocar os blobs posteriores não deixa ponteiro velho."""
    pos = min(t[2] for t in texs)
    for _, _, off, tam in sorted(texs, key=lambda t: t[2]):
        if not 0 <= off - pos < 16:
            raise SystemExit("há dados que não são textura depois das texturas; regravação não suportada")
        pos = off + tam
    if len(d) - pos >= 16:
        raise SystemExit("há dados depois da última textura; regravação não suportada")


def txdt(d, off, tam, so_cabecalho=False):
    """Blob: u32 BE tamanho real, u32 BE tamanho comprimido (0 = TXDT cru logo em seguida)."""
    real, comp = struct.unpack_from(">II", d, off)
    if comp == 0 and tam == real + 8:
        t = bytes(d[off + 8:off + 8 + (0x40 if so_cabecalho else real)])
    elif comp == tam - 8:
        t = unlzss(d[off + 8:off + tam], 0x40 if so_cabecalho else real)
    else:
        raise SystemExit("blob de textura com tamanho inconsistente")
    if t[:4] != b"TXDT":
        raise SystemExit("blob não é TXDT")
    return t


def meta(t):
    w, h = struct.unpack_from(">HH", t, 0x10)
    return w, h, t[0x17]


_GRUPO = {0x15: 4, 0x1A: 2}


def _inverte(px, f):
    """O TXDT é big-endian: 0x15 guarda A,R,G,B por pixel (DDS: B,G,R,A) e o DXT5 tem cada
    palavra de 16 bits trocada. Conferido nas imagens extraídas. A operação é a própria inversa."""
    n = _GRUPO[f]
    out = bytearray(len(px))
    for k in range(n):
        out[k::n] = px[n - 1 - k::n]
    return bytes(out)


def dds(t):
    w, h, f = meta(t)
    if f not in _GRUPO:
        raise SystemExit(f"formato de textura 0x{f:02X} ainda não suportado")
    px = _inverte(t[0x40:], f)
    if f == 0x15:
        pf = struct.pack("<II4sIIIII", 32, 0x41, b"\0\0\0\0", 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)
        flags, passo = 0x100F, w * 4
    else:
        pf = struct.pack("<II4sIIIII", 32, 0x4, b"DXT5", 0, 0, 0, 0, 0)
        flags, passo = 0x81007, len(px)
    return (b"DDS " + struct.pack("<IIIIIII", 124, flags, h, w, passo, 0, 0) + bytes(44)
            + pf + struct.pack("<IIIII", 0x1000, 0, 0, 0, 0) + px)


def pixels_do_dds(caminho, t):
    """Pixels de um DDS com a mesma largura, altura e formato da textura original."""
    w, h, f = meta(t)
    s = Path(caminho).read_bytes()
    if s[:4] != b"DDS ":
        raise SystemExit(f"{caminho}: não é DDS")
    sh, sw = struct.unpack_from("<II", s, 12)
    fourcc, bits = s[84:88], struct.unpack_from("<I", s, 88)[0]
    rmask = struct.unpack_from("<I", s, 92)[0]
    if fourcc == b"DX10":
        raise SystemExit(f"{caminho}: salve como DDS clássico (sem cabeçalho DX10)")
    fmt = 0x1A if fourcc == b"DXT5" else 0x15 if (bits == 32 and rmask == 0xFF0000) else None
    if (sw, sh, fmt) != (w, h, f):
        raise SystemExit(f"{caminho}: precisa ser {w}x{h} {FMT.get(f, hex(f))} "
                         f"(veio {sw}x{sh}, {'?' if fmt is None else FMT[fmt]}); BGRA 8.8.8.8 sem mipmaps")
    px = s[128:128 + len(t) - 0x40]
    if len(px) != len(t) - 0x40:
        raise SystemExit(f"{caminho}: dados de pixel incompletos")
    return _inverte(px, f)


def trocar_textura(d, nome, px):
    texs = texturas(d)
    i = next((k for k, x in enumerate(texs) if x[0] == nome), None)
    if i is None:
        raise SystemExit(f"textura {nome} não existe (há: {', '.join(x[0] for x in texs)})")
    _cauda_so_texturas(d, texs)
    _, e, off, tam = texs[i]
    t = txdt(d, off, tam)
    novo = t[:0x40] + px
    cru = struct.unpack_from(">I", d, off + 4)[0] == 0  # mantém o modo do blob original
    z = b"" if cru else lzss(novo)
    blob = struct.pack(">II", len(novo), len(z)) + (novo if cru else z)
    d[off:off + tam] = blob
    delta = len(blob) - tam
    struct.pack_into(">I", d, e + 4, len(blob))
    for _, e2, off2, _ in texs:
        if off2 > off:
            struct.pack_into(">I", d, e2 + 8, off2 - base(d) + delta)
    struct.pack_into("<I", d, 0x0C, struct.unpack_from("<I", d, 0x0C)[0] + delta)
    _cauda_so_texturas(d, texturas(d))  # revalida


_VARINT = rb"[\x00-\x7f]|[\x80-\xff][\x00-\x7f]"
_ATRIB = re.compile(rb"\x73\x45(" + _VARINT + rb")(\x89|\x1f|\x20|\x1d.|[\x1e\x25\x26\x27](?:"
                    + _VARINT + rb"))\x40(" + _VARINT + rb")", re.S)


def _varint(b):
    return b[0] if len(b) == 1 else (b[0] & 0x7F) | b[1] << 7


def textos(d):
    """Elementos de texto: sequências de atribuições ao mesmo objeto.
    Âncora da fonte (F): o valor de opcode 0x26 é a propriedade F+3 (TextID) e o de 0x25 a F+4
    (TextName); conferido contra 23 offsets da tabela do szneto. Escala F-3, cor F-1, alinH F+1, alinV F+2."""
    tx = texturas(d)
    fim = tx[0][2] if tx else len(d)
    grupos, atual, prox = [], [], -1
    for m in _ATRIB.finditer(bytes(d[:fim])):
        a = dict(obj=_varint(m.group(1)), val=m.group(2), val_em=m.start(2), prop=_varint(m.group(3)))
        if atual and (m.start() != prox or a["obj"] != atual[0]["obj"]):
            grupos.append(atual); atual = []
        atual.append(a); prox = m.end()
    if atual:
        grupos.append(atual)
    out = []
    for g in grupos:
        props = {a["prop"]: a for a in g}
        p26 = [a["prop"] for a in g if a["val"][0] == 0x26]
        nome_txt = props.get(p26[0] + 1) if len(p26) == 1 else None
        if nome_txt is None or nome_txt["val"][0] != 0x25:
            continue
        f = p26[0] - 3
        out.append({nome: props.get(f + k) for nome, k in
                    (("escala", -3), ("cor", -1), ("fonte", 0), ("alinhamento", 1), ("alinv", 2))})
    return out


def _mostra(a):
    if a is None:
        return "-".ljust(14)
    v = a["val"]
    txt = {0x89: "0 fixo", 0x1F: "true", 0x20: "false"}.get(v[0]) or \
        (f"{v[1]:02X}" if v[0] == 0x1D else f"D{_varint(v[1:]):02d}" if v[0] == 0x27 else f"I{_varint(v[1:])}")
    return f"{a['val_em'] + (1 if len(v) > 1 else 0):05X}={txt}".ljust(14)


def cmd_info(arq):
    d, comp = ler(arq)
    nome = d[0x14:d.index(0, 0x14)].decode("latin1")
    print(f"{arq}\n  {nome}  {len(d)} bytes  {'WESYS/zlib' if comp is not None else 'sem compressão'}")
    for n, _, off, tam in texturas(d):
        w, h, f = meta(txdt(d, off, tam, so_cabecalho=True))
        print(f"  {n}  {w}x{h}  {FMT.get(f, hex(f))}  blob {tam} bytes em 0x{off:X}")
    print(f"  {len(textos(d))} elementos de texto")


def cmd_textos(arq):
    d, _ = ler(arq)
    print("offsets no arquivo descomprimido; '0 fixo' = instrução de 1 byte, não editável")
    print("  n  fonte          escala         alinhamento    cor")
    for i, t in enumerate(textos(d)):
        print(f"{i:3d}  {_mostra(t['fonte'])} {_mostra(t['escala'])} {_mostra(t['alinhamento'])} {_mostra(t['cor'])}")


def cmd_extrair(arq, pasta):
    d, _ = ler(arq)
    Path(pasta).mkdir(parents=True, exist_ok=False)
    for n, _, off, tam in texturas(d):
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", n):
            raise SystemExit("Invalid texture name")
        with (Path(pasta) / f"{n}.dds").open("xb") as output:
            output.write(dds(txdt(d, off, tam)))
        print(f"{pasta}/{n}.dds")


def aplicar(d, receita, pasta="."):
    for b in receita.get("bytes", []):
        em, de, para = int(b["em"], 16), bytes.fromhex(b["de"]), bytes.fromhex(b["para"])
        if len(de) != len(para):
            raise SystemExit(f"{b['em']}: 'de' e 'para' com tamanhos diferentes (nunca inserir nem apagar bytes)")
        if d[em:em + len(de)] != de:
            raise SystemExit(f"{b['em']}: esperado {de.hex()}, há {d[em:em + len(de)].hex()}; offset de outro arquivo-base?")
        d[em:em + len(para)] = para
    if receita.get("textos"):
        ts = textos(d)
        for t in receita["textos"]:
            for campo in ("fonte", "alinhamento", "escala"):
                if campo not in t:
                    continue
                a = ts[t["n"]][campo]
                v = int(t[campo], 16) if isinstance(t[campo], str) else t[campo]
                if a is None or a["val"][0] not in (0x1D, 0x27) or len(a["val"]) != 2 or not 0 <= v <= 0x7F:
                    raise SystemExit(f"texto {t['n']}: {campo} não é um operando de 1 byte editável; "
                                     "use a receita de reatribuição da tabela do szneto em 'bytes'")
                d[a["val_em"] + 1] = v
    for nome, arq in receita.get("texturas", {}).items():
        _, _, off, tam = next((x for x in texturas(d) if x[0] == nome), (None,) * 4)
        if off is None:
            raise SystemExit(f"textura {nome} não existe")
        trocar_textura(d, nome, pixels_do_dds(Path(pasta) / arq, txdt(d, off, tam)))


def cmd_aplicar(arq, receita, saida):
    if Path(saida).resolve() == Path(arq).resolve():
        raise SystemExit("a saída não pode ser o próprio arquivo de entrada")
    d, comp = ler(arq)
    aplicar(d, json.loads(Path(receita).read_text(encoding="utf-8")), Path(receita).parent)
    gravar(saida, d, comp)
    print(f"gravado {saida}")


def teste():
    import os
    for dados in (b"", b"abc", bytes(5000), os.urandom(3001), b"TXDT" * 999, b"ab" + bytes(40) + b"xyzw" * 9 + b"q"):
        assert unlzss(lzss(dados), len(dados)) == dados
    # janela clássica: referência a 0xFF2 depois de 8 literais relê os 4 últimos
    assert unlzss(b"\xffTXDT\x00\x01\x02\x00\x00\xf2\xf1", 12) == b"TXDT\x00\x01\x02\x00\x00\x01\x02\x00"
    # contêiner sintético com 2 texturas BGRA 2x1
    def tx(px):
        t = bytearray(0x40); t[:4] = b"TXDT"; struct.pack_into(">IHH", t, 0x0C, 0x48, 2, 1); t[0x17] = 0x15
        z = lzss(bytes(t) + px); return struct.pack(">II", 0x48, len(z)) + z
    b0, b1 = tx(b"\1" * 8), tx(b"\2" * 8)
    corpo = bytearray(0x40); corpo[:4] = b"TXP2"
    corpo += b"\x73\x45\x4c\x27\x06\x40\x10" b"\x73\x45\x4c\x1d\x03\x40\x12" b"\x73\x45\x4c\x1d\x15\x40\x13" \
             b"\x73\x45\x4c\x1d\x01\x40\x14" b"\x73\x45\x4c\x89\x40\x15" b"\x73\x45\x4c\x26\x17\x40\x16" b"\x73\x45\x4c\x25\xcb\x02\x40\x17"
    tab = len(corpo); nomes = tab + 24; dados = nomes + 14
    corpo += struct.pack(">IIIIII", nomes, len(b0), dados, nomes + 7, len(b1), dados + len(b0))
    corpo += b"tex000\0tex001\0" + b0 + b1
    struct.pack_into(">II", corpo, 0x18, 2, tab)
    d = bytearray(0x30) + corpo
    struct.pack_into("<I", d, 8, 0x30)
    struct.pack_into("<I", d, 0x0C, len(corpo))
    assert [x[0] for x in texturas(d)] == ["tex000", "tex001"]
    t = textos(d)
    assert len(t) == 1 and t[0]["fonte"]["val"] == b"\x1d\x15" and t[0]["alinhamento"]["val"] == b"\x1d\x01"
    aplicar(d, {"textos": [{"n": 0, "fonte": "0C", "alinhamento": 2}]})
    t = textos(d)
    assert t[0]["fonte"]["val"] == b"\x1d\x0c" and t[0]["alinhamento"]["val"] == b"\x1d\x02"
    trocar_textura(d, "tex000", b"\x09" * 8)
    (_, _, o0, s0), (_, _, o1, s1) = texturas(d)
    assert txdt(d, o0, s0)[0x40:] == b"\x09" * 8 and txdt(d, o1, s1)[0x40:] == b"\2" * 8
    try:
        aplicar(d, {"bytes": [{"em": "70", "de": "FF", "para": "00"}]}); raise AssertionError
    except SystemExit:
        pass
    import tempfile
    for f, px in ((0x15, bytes(range(8))), (0x1A, bytes(range(16)))):
        t = bytearray(0x40); t[:4] = b"TXDT"; t[0x17] = f
        struct.pack_into(">HH", t, 0x10, 2 if f == 0x15 else 4, 1 if f == 0x15 else 4)
        t = bytes(t) + px
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "a.dds").write_bytes(dds(t))
            assert pixels_do_dds(Path(tmp, "a.dds"), t) == px
    assert dds(t)[128:132] == bytes((1, 0, 3, 2))
    print("autoteste ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--teste"]:
        teste()
    elif len(a) == 2 and a[0] == "info":
        cmd_info(a[1])
    elif len(a) == 2 and a[0] == "textos":
        cmd_textos(a[1])
    elif len(a) == 3 and a[0] == "extrair":
        cmd_extrair(a[1], a[2])
    elif len(a) == 5 and a[0] == "aplicar" and a[3] == "-o":
        cmd_aplicar(a[1], a[2], a[4])
    else:
        raise SystemExit(__doc__)
