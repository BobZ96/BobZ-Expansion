# BobZ Expansion

Powered by FL ModStudio

Developer preview for PES 2021 and Football Life. This branch contains standalone tools for testing competition rules before integrating a world. The MegaPack CONMEBOL motivated the work. No game, database or playable pack is included. Use [upstream](https://github.com/Matozanato/FootballLife-new-leagues) separately for the editor.

## First experiment

Use Python 3.10+ from the repository root. All examples work offline with the standard library. No installation or administrator privileges are needed.

1. Run `python -B test_tools.py` to check the adapter and module selection policy.
2. In PowerShell run `Get-Content rules/example.json | python -IB rules/rules.py`. In a POSIX shell run `python3 -IB rules/rules.py < rules/example.json`.
3. Inspect the expected upper and lower lists. Change the promoted participant to a member of the upper list. The adapter must reject the origin before emitting any schedule. Restore the example and remove flag 512 to test the return-leg rule.
4. For the separate capacity test use a C11 compiler with assertions enabled. In an x64 Developer PowerShell run `cl /std:c11 /W4 check.c` then `.\check.exe`. Expect 65536 keys checked and 31 pairs.

See [configuration and ABI](rules/README.md), [capacity and compatibility](ENGINE.md), [scope and attribution](NOTICE.md), [roadmap](ROADMAP.md) and [contributing](CONTRIBUTING.md). The research notes describe prior builds. This preview cannot load a save or install patches.

## Português brasileiro

Prévia para desenvolvedores. Execute os testes acima em uma pasta separada. O exemplo troca participantes entre duas divisões e valida jogos de ida e volta. A prova em C verifica a codificação de regulamentos. O planejador descrito em ENGINE.md filtra módulos conflitantes em uma lista nova. Nenhuma dessas ferramentas modifica o jogo.
