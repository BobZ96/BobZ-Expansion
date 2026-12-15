"""Build against the pinned FL Mod Studio source. No game input."""
import argparse
import hashlib
from pathlib import Path
import subprocess

PIN = '7189e862338248c8d3a18011d640317cb21ca581'
here = Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__)
for name in ('studio', 'zig', 'output'):
    p.add_argument(name, type=lambda x: Path(x).resolve())
args = p.parse_args()
out = args.output
if out.is_relative_to(here.parent) or out.is_relative_to(args.studio):
    p.error('Choose a fresh output directory outside the source trees')
if subprocess.check_output([args.zig, 'version']).strip() != b'0.16.0':
    p.error('Expected Zig 0.16.0')
out.mkdir()


def run(*cmd):
    subprocess.run(cmd, cwd=out, check=True)


for name in ('fl26chain.c', 'fl26layout.h'):
    blob = subprocess.check_output(['git', '-C', args.studio, 'show', PIN + ':tools/native/' + name])
    (out/name).write_bytes(blob.replace(b'\r\n', b'\n'))
for name in ('ascenso_chain.h', 'ascenso_chain_movimentos.h', 'test_chain.c'):
    (out/name).write_bytes((here/name).read_bytes())
run('git', 'init', '--quiet')
run('git', '-c', 'core.autocrlf=false', 'apply', '--unidiff-zero', here/'chain.patch')
zig = [args.zig, 'cc', '-target', 'x86_64-windows-gnu']
run(*zig, '-shared', '-O2', '-s', '-o', 'fl26chain.dll', 'fl26chain.c', '-lkernel32')
print('SHA256', hashlib.sha256((out/'fl26chain.dll').read_bytes()).hexdigest(), flush=True)
src = (out/'fl26chain.c').read_text(encoding='utf8')
moves = (out/'ascenso_chain_movimentos.h').read_text(encoding='utf8')
a = src.index('static int same_club(uint32_t a, uint32_t c)\n{')
b = src.index('\n', src.index('static int in_list(', a))
c = src.index('static void poff_total(')
d = src.index('\n}', c) + 2
(out/'test_rules.h').write_text(src[a:b] + '\n' + moves.split('static void ch_chain_apply')[0] + src[c:d], encoding='utf8')
run(*zig, '-O1', 'test_chain.c', '-o', 'test_chain.exe')
run(out/'test_chain.exe')
