<div align="center">

![BobZ MegaPack CONMEBOL](bobz-conmebol.png)

# BobZ Expansion

**PES 2021 · Football Life · Powered by FL ModStudio**

![Native C](https://img.shields.io/badge/Native-C-166534) ![Football Life](https://img.shields.io/badge/Football_Life-2027-164e63) [![Discord](https://img.shields.io/badge/Discord-FL_Mod_Studio-5865F2)](https://discord.gg/StQqtk3G3M)

[English](README.md) · [Português do Brasil](README.pt-BR.md) · [Español](README.es.md)

**[▶ Play the MegaPack](https://discord.gg/StQqtk3G3M)　·　[⌘ Build your own leagues](WORLD.md)　·　[First league · offline tutorial](LAB.md)**

[Build seven DLLs with local inputs](host/NATIVE.md) · [Calendar](calendar/README.md) · [Cup saves](persistence/README.md)

[State leagues and Copa Verde](native/BRAZIL.md) · [Host internals](native/HOST.md) · [Compile the competition host offline](host/README.md) · [Season rollover](calendar/SEASON.md)

</div>

[Component matrix and validation](COMPONENTS.md) · [Studio 0.5.0 source port](studio050/README.md) · [Studio 0.5.0 compatibility](runtime/COMPATIBILITY.md) · [Season replay](calendar/REPLAY.md)

## From state leagues to the continental stage

How can a state champion enter a national division next season if a higher division already claimed its place? Questions like this shaped MegaPack CONMEBOL. BobZ Expansion shares the rules and code behind those decisions so patchmakers can build their own football systems.

| Competitions worldwide | BobZ CONMEBOL clubs | Countries in the expansion | Brazilian state systems |
|---:|---:|---:|---:|
| **478** | **2,593** | 10 | 27 |

The full world has **7,494 clubs**. BobZ MegaPack CONMEBOL contributes **2,593** across ten countries. The other **4,901** come from **[Matozanato](https://github.com/Matozanato) and his GigaPack**.

**Argentina · Bolivia · Brazil · Chile · Colombia · Ecuador · Paraguay · Peru · Uruguay · Venezuela**

## Start here

| I want to | Guide | First task |
|---|---|---|
| Build a playable country | [World](WORLD.md) | Connect clubs to a league and introduce a lower division. |
| Run the C rules | [Native](native/README.md) | Compile season.c and trace how 27 state lists feed a 96-club Série D. |
| Compare national formats | [CONMEBOL](countries/README.md) | Follow qualification and seasonal renewal across ten countries. |
| Expand capacity | [IDs](capacity/README.md) · [Engine](ENGINE.md) | Check identifier widths, growth profiles, record counts and career limits. |
| Compare exports and inspect containers | [Offline tools](utilities/README.md) | Review ambiguous identities and test texture conversion with synthetic inputs. |
| Performance and squad lookup | [FL26Perf](performance/README.md) · [LoadingFix](loading/README.md) · [PK32Fix](pk32/README.md) | [Menu audio](utilities/audio/README.md) |
| Career | [Promotion](chain/README.md) · [Menus](career/README.md) | [Display year](year/README.md) · [Body parts](body/README.md) |
| Explore transfers | [Realistic Master League Market](https://github.com/BobZ96/Realistic-Master-League-Market) | Study experimental budgets, valuations and recruitment. |

## From FL Mod Studio to BobZ Expansion

[Matozanato and the FL Mod Studio team](https://github.com/Matozanato/FootballLife-new-leagues) built the editor, world builder and runtime foundation for adding leagues to Football Life. [BobZ96](https://github.com/BobZ96) started with the Brazilian pyramid, then extended the work across South America. Our principle is to share the mechanism so each community can supply its own sporting rules and data.

### What changed

| System | FL Mod Studio foundation | BobZ extension |
|---|---|---|
| National pyramid | League builder, world recipe and division links | Parallel state systems feeding a 96-club Série D |
| Cup draws | Regulation templates and runtime dispatch | 128-club national cup, regional filters and replacement rules |
| Seasonal qualification | League and cup access lists | Opening fields, duplicate handling and alternate routes into continental cups |
| Capacity | The pinned builder supports 1024 competition keys in wide mode | 4096-key design, wider sorting and 262144 growth profiles keyed by player ID |

**[Competition rules](native/README.md#reproduce-the-pyramid) · [National cup](native/README.md#build-the-nine-round-cup) · [Continental access](countries/README.md#libertadores-and-sudamericana) · [Season rollover](countries/README.md#installation-and-season-acceptance)**

[Validate a database](capacity/AUDIT.md) · [World tournaments](countries/WORLD_CUPS.md) · [Conference League](runtime/SWISS.md)

~~~mermaid
flowchart TD
 A["State standings"] --> B["Eligible clubs"]
 B --> C["Série D"]
 B --> D["Regional cups"]
 B --> E["Copa do Brasil"]
 F["National ranking"] --> G["Continental places"]
 G --> H["Libertadores"]
 G --> I["Sudamericana"]
~~~

The Brazilian example combines state qualifiers, a 128-club Copa do Brasil and regional exclusions. Continental places depend on the applicable country and season. The C modules run independently. Installing them as replacements for full game DLLs is unsupported. Check each guide for remaining integration work.

## Realistic Master League Market

A promotion can change what a club can afford. The [market project](https://github.com/BobZ96/Realistic-Master-League-Market) explores how wages, reputation and playing time influence recruitment and renewals. Six native modules are available as experimental source. Financial balance and multi-season behavior still need testing.

## Downloads and support

For the **MegaPack CONMEBOL**, open [Discord](https://discord.gg/StQqtk3G3M) and find the latest announcement for Football Life 2027. Check the required base, all parts of the package and the order of any updates before installing. GitHub's Download ZIP contains developer sources only.

Choose one of the first three editions. Save data is optional in each. Check the current Discord announcement for availability and matching versions.

| Package | When to choose it |
|---|---|
| **01 · All-in-One** | Standalone Football Life 2027 with all included mods, faces and stadiums. |
| **02 · Essential Pack** | For a compatible Football Life 2027 installation. Includes the database, essential modules, logos, crests and kits. |
| **03 · All-in-One Lite** | Standalone edition without the additional faces and stadiums. |
| **04 · Face Pack** | Optional faces for edition 03. Install Lite first. |
| **05 · Stadium Pack** | Optional stadiums for edition 03. Install Lite first. |
| **06 · SAVE EDIT** | EDIT and its .fl26x companion only. Requires the matching MegaPack database. Back up existing edits first. |

For a code issue, include a synthetic reproduction in the [contribution guide](CONTRIBUTING.md).

## Credits and terms

| Contributor | Work and influence |
| --- | --- |
| [BobZ96](https://github.com/BobZ96) | Architecture and integration |
| [Matozanato](https://github.com/Matozanato) · FL Mod Studio | Editor, world builder and runtime |
| [Nissin / nissindiaz](https://github.com/nissindiaz) | Single-regulation cups, Série C/D, brackets and phase panels |
| [Pedro Mendes](https://github.com/Pmendes38) | Contributions and project support · [FL26PK32Fix](pk32/README.md) |
| juce · nesa24 | Sider 7 |
| Crow / KonEllin | Fast-forward research |
| SmokePatch | Football Life |
| GigaPack | FL Mod Studio · GigaPack 1.0 |

Keep credits and branding. FL Mod Studio and modified versions must remain free. Independent community project with no official affiliation to KONAMI or CONMEBOL.

[FL Mod Studio License](LICENSE) · [MIT](LICENSE-MIT) · [NOTICE](NOTICE.md)
