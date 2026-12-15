"""Leitor/gravador mínimo de tabelas CRI @UTF (ACB). Usado por trilha_fl27.py."""
import struct

_FMT = {0: 'B', 1: 'b', 2: 'H', 3: 'h', 4: 'I', 5: 'i', 6: 'Q', 7: 'q', 8: 'f', 9: 'd'}


class Utf:
    def __init__(self, name, cols, rows, enc=0):
        self.name, self.cols, self.rows, self.enc = name, cols, rows, enc  # cols: [nome, tipo, flag, const]

    def col(self, nome):
        return next(c for c in self.cols if c[0] == nome)

    def get(self, i, nome):
        c = self.col(nome)
        return self.rows[i][nome] if c[2] & 0x40 else c[3]


def parse(b):
    assert b[:4] == b'@UTF', b[:4]
    enc, rows_off, str_off, data_off, tname, ncols, rowlen, nrows = struct.unpack('>xBHIIIHHI', b[8:32])
    base = 8

    def s(o):
        p = base + str_off + o
        return b[p:b.index(b'\0', p)].decode('utf-8', 'replace')

    def val(t, p):
        if t in _FMT:
            f = '>' + _FMT[t]
            return struct.unpack_from(f, b, p)[0], struct.calcsize(f)
        if t == 0xA:
            return s(struct.unpack_from('>I', b, p)[0]), 4
        if t == 0xB:
            o, n = struct.unpack_from('>II', b, p)
            return bytes(b[base + data_off + o: base + data_off + o + n]), 8
        raise ValueError(t)

    p = 32
    cols = []
    for _ in range(ncols):
        flag = b[p]; p += 1
        t = flag & 0xF
        nome = None
        if flag & 0x10:
            nome = s(struct.unpack_from('>I', b, p)[0]); p += 4
        const = None
        if flag & 0x20:
            const, n = val(t, p); p += n
        cols.append([nome, t, flag, const])
    rows = []
    for r in range(nrows):
        p = base + rows_off + r * rowlen
        row = {}
        for nome, t, flag, _ in cols:
            if flag & 0x40:
                row[nome], n = val(t, p); p += n
        rows.append(row)
    return Utf(s(tname), cols, rows, enc)


def build(u):
    strs = bytearray(); smap = {}
    data = bytearray()

    def s(x):
        if x not in smap:
            smap[x] = len(strs); strs.extend(x.encode('utf-8') + b'\0')
        return smap[x]

    def val(t, v):
        if t in _FMT:
            return struct.pack('>' + _FMT[t], v)
        if t == 0xA:
            return struct.pack('>I', s(v))
        if not v:
            return struct.pack('>II', 0, 0)
        data.extend(b'\0' * (-len(data) % 32))  # tabelas aninhadas e o cabeçalho AFS2 ficam alinhados
        o = len(data); data.extend(v)
        return struct.pack('>II', o, len(v))

    s('<NULL>'); tname = s(u.name)
    schema = bytearray()
    for nome, t, flag, const in u.cols:
        schema.append(flag)
        if flag & 0x10:
            schema += struct.pack('>I', s(nome))
        if flag & 0x20:
            schema += val(t, const)
    body = bytearray(); rowlen = 0
    for row in u.rows:
        r = b''.join(val(t, row[nome]) for nome, t, flag, _ in u.cols if flag & 0x40)
        rowlen = len(r); body += r
    rows_off = 24 + len(schema)
    str_off = rows_off + len(body)
    data_off = str_off + len(strs)
    pad = -(8 + data_off) % 32
    strs.extend(b'\0' * pad); data_off += pad
    hdr = struct.pack('>xBHIIIHHI', u.enc, rows_off, str_off, data_off, tname, len(u.cols), rowlen, len(u.rows))
    out = hdr + schema + body + strs + data
    return b'@UTF' + struct.pack('>I', len(out)) + out
