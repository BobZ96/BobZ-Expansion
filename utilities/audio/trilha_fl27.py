"""Build a private FL27 soundtrack from local templates and authorized tracks."""
import hashlib, pathlib, re, struct, subprocess, sys
from xml.sax.saxutils import quoteattr

import cri_utf

FFMPEG = "ffmpeg"
RATE = 48000


def adx(src, dst):
    if not dst.exists():
        tmp = dst.with_suffix('.tmp.adx')
        subprocess.run([FFMPEG, '-v', 'error', '-y', '-i', str(src), '-vn', '-ar', str(RATE), '-ac', '2',
                        '-c:a', 'adpcm_adx', '-f', 'adx', str(tmp)], check=True)
        tmp.replace(dst)
    b = bytearray(dst.read_bytes())
    assert b[:2] == b'\x80\x00' and b[4:8] == b'\x03\x12\x04\x02', 'ADX inesperado: ' + b[:16].hex()
    off = struct.unpack_from('>H', b, 2)[0] + 4
    n = struct.unpack_from('>I', b, 12)[0]
    if not n:  # ffmpeg antigo não grava o total de amostras
        n = (len(b) - off) // 36 * 32
        struct.pack_into('>I', b, 12, n)
    return bytes(b), n


def awb(files, align=32):
    n = len(files)
    hdr = struct.pack('<4sBBHIHH', b'AFS2', 1, 4, 2, n, align, 0) + struct.pack('<%dH' % n, *range(n))
    pos = len(hdr) + 4 * (n + 1)
    offs, body = [pos], bytearray()
    for f in files:
        pad = -pos % align
        body += b'\0' * pad + f
        pos += pad + len(f)
        offs.append(pos)
    hdr += struct.pack('<%dI' % (n + 1), *offs)
    return hdr, hdr + bytes(body)


def sub(u, nome):
    return cri_utf.parse(u.rows[0][nome])


def acb(ref, samples, n_awb, awb_hdr, awb_md5):
    """ACB nativo do FL27 (v1.30) como base: os cues BGM0_LIC_MENU_NN existentes são reapontados e os
    que faltam são clonados do último. _SNA e req_playgo_link ficam como estão (onda _SNA -> id n_awb-1)."""
    u = cri_utf.parse(ref)
    nomes_t = ('CueTable', 'CueNameTable', 'WaveformTable', 'SynthTable', 'TrackEventTable', 'TrackTable',
               'SequenceTable', 'GlobalAisacReferenceTable')
    cues, names, wav, syn, evt, trk, seq, gar = (sub(u, t) for t in nomes_t)

    def cadeia(nome):
        cue = cues.rows[next(r['CueIndex'] for r in names.rows if r['CueName'] == nome)]
        s = seq.rows[cue['ReferenceIndex']]
        t = trk.rows[struct.unpack('>H', s['TrackIndex'])[0]]
        op, ln, tipo, si = struct.unpack_from('>HBHH', evt.rows[t['EventIndex']]['Command'])
        assert (op, tipo) == (2000, 2)  # noteOn -> synth
        rt, w = struct.unpack('>HH', syn.rows[si]['ReferenceItems'])
        assert rt == 1
        return cue, s, wav.rows[w]

    wav_sna = cadeia('BGM0_LIC_MENU_SNA')[2]
    wav_sna['StreamAwbId'] = n_awb - 1
    for k, n in enumerate(samples):
        nome = 'BGM0_LIC_MENU_%02d' % (k + 1)
        if not any(r['CueName'] == nome for r in names.rows):
            mc, ms, mw = cadeia('BGM0_LIC_MENU_%02d' % k)  # modelo: o cue anterior
            i = len(syn.rows)
            assert i == len(trk.rows) == len(evt.rows) == len(seq.rows) == len(cues.rows)
            wav.rows.append(dict(mw))
            syn.rows.append(dict(syn.rows[-1], ReferenceItems=struct.pack('>HH', 1, len(wav.rows) - 1),
                                 ControlWorkArea1=i, ControlWorkArea2=i))
            evt.rows.append({'Command': struct.pack('>HBHH', 2000, 4, 2, i) + bytes(3)})  # + terminador
            trk.rows.append(dict(trk.rows[-1], EventIndex=i))
            gar.rows.append({})
            seq.rows.append(dict(ms, TrackIndex=struct.pack('>H', i), GlobalAisacStartIndex=len(gar.rows) - 1,
                                 ControlWorkArea1=i, ControlWorkArea2=i))
            cues.rows.append(dict(mc, CueId=max(r['CueId'] for r in cues.rows) + 1, ReferenceIndex=i))
            names.rows.append({'CueName': nome, 'CueIndex': i})
        cue, s, w = cadeia(nome)
        assert w is not wav_sna
        w['StreamAwbId'], w['NumSamples'] = k, n
        cue['Length'] = n * 1000 // RATE
    names.rows.sort(key=lambda r: r['CueName'])  # a busca por nome é binária
    assert all(r['StreamAwbId'] < n_awb for r in wav.rows)
    for nome, t in zip(nomes_t, (cues, names, wav, syn, evt, trk, seq, gar)):
        u.rows[0][nome] = cri_utf.build(t)
    h = sub(u, 'StreamAwbAfs2Header'); h.rows[0]['Header'] = awb_hdr
    m = sub(u, 'StreamAwbHash'); m.rows[0]['Hash'] = awb_md5
    u.rows[0]['StreamAwbAfs2Header'], u.rows[0]['StreamAwbHash'] = cri_utf.build(h), cri_utf.build(m)
    return cri_utf.build(u)


def awb_arquivos(blob):
    n, align = struct.unpack_from('<I', blob, 8)[0], struct.unpack_from('<H', blob, 12)[0]
    ids = struct.unpack_from('<%dH' % n, blob, 16)
    offs = struct.unpack_from('<%dI' % (n + 1), blob, 16 + 2 * n)
    return {i: blob[-(-offs[j] // align) * align: offs[j + 1]] for j, i in enumerate(ids)}


def cabe(s, lim=63):
    """O jogo copia CueName/Title/Artist com strcpy_s para buffers de 64 bytes: passou disso, cai no boot
    (0xC0000409, dump rtchi 11/12). Corta em UTF-8 sem partir caractere."""
    if len(s.encode('utf-8')) <= lim:
        return s
    return s.encode('utf-8')[:lim - 3].decode('utf-8', 'ignore').rstrip() + '...'


assert len(cabe('é' * 40).encode('utf-8')) <= 63 and cabe('abc') == 'abc'


def playlist(ref_xml, faixas):
    faixas = [(cabe(a), cabe(t)) for a, t in faixas]
    m = re.search(r'Offset="\d+" RemainTimeForFadeoutStart="\d+" FadeoutTime="\d+" FadeoutWaitTime="\d+"', ref_xml)
    id0 = int(re.search(r'Id="(\d+)"', ref_xml).group(1))
    labels = ''.join('\t\t<Label CueName="BGM0_LIC_MENU_%02d" Id="%d" Title=%s Artist=%s %s/>\n'
                     % (i + 1, id0 + i, quoteattr(t), quoteattr(a), m.group(0)) for i, (a, t) in enumerate(faixas))
    ids = ''.join('\t\t\t<Label Id="%d"/>\n' % (id0 + i) for i in range(len(faixas)))
    n = len(faixas)
    head = ref_xml[:ref_xml.index('<CueList')]
    tail = ref_xml[ref_xml.index('<RegionTopBgm'):]
    return (head + '<CueList Num="%d">\n%s\t</CueList>\n\n\t<DefaultPlayList Num="2">\n'
            '\t\t<List ListName="Menu" NumContents="%d">\n%s\t\t</List>\n\n'
            '\t\t<List ListName="Highlight" OffsetStart="1" NumContents="%d">\n%s\t\t</List>\n'
            '\t</DefaultPlayList>\n\n\t' % (n, labels, n, ids, n, ids) + tail)


def main(src, ref, out, tmp):
    src, ref, out, tmp = map(pathlib.Path, (src, ref, out, tmp))
    musicas = sorted((p for p in src.iterdir() if p.suffix.lower() in ('.mp3', '.flac', '.wav', '.m4a', '.ogg')),
                     key=lambda p: p.name.lower())
    assert 0 < len(musicas) <= 32, len(musicas)
    if out.exists() or tmp.exists():
        raise FileExistsError("Use fresh output and scratch paths")
    tmp.mkdir(parents=True)
    dados, samples, faixas = [], [], []
    for i, m in enumerate(musicas):
        d, n = adx(m, tmp / ('%02d.adx' % (i + 1)))
        dados.append(d); samples.append(n)
        a, _, t = m.stem.partition(' - ')
        faixas.append((a.strip(), t.strip()) if t else (' ', a.strip()))
        print('%02d %6.1fs  %s' % (i + 1, n / RATE, m.stem))
    ref_acb = (ref / 'acb' / 'BGM_P2P.acb').read_bytes()
    nat = awb_arquivos((ref / 'awb' / 'BGM_P2P.awb').read_bytes())
    r = cri_utf.parse(ref_acb)
    sna = next(x['CueIndex'] for x in sub(r, 'CueNameTable').rows if x['CueName'] == 'BGM0_LIC_MENU_SNA')
    sna_w = struct.unpack('>HH', sub(r, 'SynthTable').rows[sna]['ReferenceItems'])[1]
    dados.append(nat[sub(r, 'WaveformTable').rows[sna_w]['StreamAwbId']])  # faixa nativa do cue _SNA, intacta
    hdr, blob = awb(dados)
    saida = out / 'common' / 'sound' / 'menu'
    for d in ('acb', 'awb', 'playlist'):
        (saida / d).mkdir(parents=True, exist_ok=True)
    (saida / 'awb' / 'BGM_P2P.awb').write_bytes(blob)
    (saida / 'acb' / 'BGM_P2P.acb').write_bytes(
        acb(ref_acb, samples, len(dados), hdr, hashlib.md5(blob).digest()))
    xml = playlist((ref / 'playlist' / 'Playlist.xml').read_text(encoding='utf-8'), faixas)
    (saida / 'playlist' / 'Playlist.xml').write_text(xml, encoding='utf-8', newline='\r\n')
    print('ok', saida, len(blob))


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without optimization')
    a = sys.argv[1:]
    tmp = a[a.index('--tmp') + 1] if '--tmp' in a else str(pathlib.Path(a[2]) / '_adx_tmp')
    main(a[0], a[1], a[2], tmp)
