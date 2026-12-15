import ctypes
import sys
from pathlib import Path
from lupa.luajit21 import LuaRuntime

root = Path(__file__).resolve().parents[1]
modules = Path(sys.argv[1]).resolve()
lib = Path(sys.argv[2]).resolve()
if lib.name.lower() != "competition.dll":
    sys.exit("Expected the test library competition.dll")
lua = LuaRuntime()
for path in sorted(modules.glob("*.lua")):
    lua.compile(path.read_text(encoding="utf-8-sig"))
join = ctypes.CDLL(str(modules/"fl26join.dll"))
native = ctypes.CDLL(str(lib))
import os
os.chdir(modules)
lua.globals().arg = lua.table_from(["brasil_config.lua", "native"])
lua.execute((root/"loader/test_loader.lua").read_text(encoding="utf8"))
