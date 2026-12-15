# Career menus, squad ratings and ceremonies

Powered by FL ModStudio. BobZ96 extensions for Sider 7 with LuaJIT FFI. Use [the project license](../LICENSE) and preserve [credits](../NOTICE.md).

## Reproduce privately

From the repository root on Windows x64 use Python 3.11 and a detached reference executable. Extract the original modules/fl26guards.lua from your own FL26 Mod Studio 0.4.1b package. The builder verifies both inputs and fills 33 local fields. A mismatch means the revision is wrong. Use a fresh output directory and keep it private.

~~~powershell
python -m pip install lupa==2.8
python -B career/build.py ../reference/FL_2027.exe ../reference/fl26guards.lua ../career-out
python -B career/test_career.py ../career-out
~~~

The test compiles all four scripts and exercises synthetic phase and ceremony decisions. It does not install hooks. For separate native QA enable luajit.ext.enabled = 1 in a disposable Sider profile. Register only the generated modules needed with one lua.module entry per filename. Never load two providers for the same operation.

| Script | Decision | Native acceptance check |
|---|---|---|
| fl26menuliga.lua | MENU_LIGA filters OCULTAR (example 851 and 852). ZONAS (853 and 854) stays visible with ESCONDER_ZONAS false. | Compare the league menu before and after enabling it. Check that the competition still runs. This filter is independent of lphase and lpoculta. |
| fl26bal_fix.lua | Guards the camera against a PK32 sentinel and, with BL_LIGA active, maps child phases to the parent in the Become a Legend selector. | Open the selector and enter a fixture. Check the camera and the parent listing separately. |
| fl26guards.lua | Adds part_squad40 to the original guards. The rating calculation considers at most the first 40 entries. | Compare 39, 40 and 41 entries. Changing entry 41 must leave the rating unchanged. This is a calculation bound, not squad capacity. |
| fl26trofeus.lua | Routes a competition to a ceremony token. | Check a single final and both legs of a two-leg cup. Do not combine with another trophy router such as Studio tmap. |

## Synthetic configuration

In modules/fl26world.txt use the following record. The child 901 maps to 902. The first mapping wins, IDs must be below 65535 and the table holds up to 900 mappings.

~~~text
lphase 901 902 2
~~~

A separate example for modules/fl26trofeus.txt follows.

~~~text
901 1 liga
902 2 copa
~~~

Use unique RIDs from 1 through 65534. Token 217 suppresses the ceremony. Tokens 0 through 216 select a route. A cup skips the first leg and forwards the second or a single final. Create modules/fl26trofeus.off to disable routing. No trophy assets or cinematic packages are included. Visual results remain unverified.
