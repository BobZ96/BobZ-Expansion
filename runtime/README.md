# Rebuild six runtime modules

[Compile the source edition offline](../host/README.md) · [Export reference](../host/EXPORTS.md)

[Verify the Conference League draw without any game files](SWISS.md)

Powered by FL ModStudio · [Changes and credits](../NOTICE.md)

Use [the native build guide](../host/NATIVE.md) to add the seventh DLL and apply a shared participant mapping. The default developer build produces six DLLs and eight Lua files in a new private directory. It stops before installation. The full fl26brasil host, a compatible world and capacity settings are still required to play. Keep generated files out of Git.

## Reproduce the build

On Windows x64 use 64-bit Python 3.10+, Git and both Zig versions below. Start in the repository root with an isolated Python environment. Replace the example input paths. Extract the original FL Mod Studio 0.4.1b pack yourself. Point the second argument at its untouched pack/modules directory. A shallow clone may lack the required Studio revision.

~~~powershell
python -m pip install pefile==2024.8.26 keystone-engine==0.9.2 lupa==2.8
git clone https://github.com/Matozanato/FootballLife-new-leagues.git ../studio
python -B runtime/build.py ../game/FL_2027.exe ../pack/modules ../studio ../zig-0.15.2/zig.exe ../zig-0.16.0/zig.exe ../trial
~~~

The driver checks the game, match and Swiss hashes before writing. A mismatch means you need the corresponding original input. Never bypass the check. Use a fresh output directory on each run.

| Stage | Result | What to inspect |
|---|---|---|
| Match allocation | fl26match | Resolve collisions between IDs that share their low 16 bits. Post-match lookups must charge the correct competition for ticket sales. |
| Swiss draw | fl26swiss | Pairings and home/away orientation across 108 games. |
| [Registration](../join/README.md) | fl26join | Division exchange and late entries. Example team IDs are synthetic. Legacy Grão-Pará migration is disabled. |
| [New players](../regen/README.md) | fl26regen | Generation flags and private inputs. |
| [Selectors](../clubs/README.md) | fl26clubs and fl26confgroups | Division selection, labels and career menus. |
| [Lua bridge](../loader/README.md) | brasil_config and module scripts | Registration and fixture calls. Six Lua patches use Studio revision 1da8ac5a5afe6b4e8514bfa8ef13d61715163bb3. |

## Test without starting Football Life

From the root in an x64 Visual Studio developer shell, load only libraries you built or trust.

~~~powershell
cl /nologo /std:c11 /utf-8 /LD native/competition.c /Fe:../trial/competition.dll
python -B runtime/verify_bridge.py ../trial/modules ../trial/competition.dll
cl /nologo /std:c11 /utf-8 runtime/teste_alocador.c /Fe:../trial/test.exe
../trial/test.exe ../pack/modules/fl26match.dll original
../trial/test.exe ../trial/modules/fl26match.dll
~~~

The bridge compiles Lua and checks the synthetic draw and registration calls against the test DLLs. The allocator compares the two lookup policies. Neither test exercises the game UI or save reload.

For a future isolated game test, prepare a clean matching Sider 7 and Studio installation, generate the [world](../WORLD.md) and [capacity profile](../capacity/README.md), then integrate a matching host and register the corresponding scripts once. Keep the original module order and a disposable career. Check a high-ID fixture, ticket revenue, season rollover and reload. Do not copy this subset into a live installation or substitute competition.dll for the host.
