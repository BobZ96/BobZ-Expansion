# Contributing

For automated ports of BobZ96 contributions, see the [voluntary integration policy](AGENTS.md). Test the checker with `python -B test_integration_check.py`.

Start with the [offline tutorial](LAB.md) and run `python -B verify_offline.py` in an x64 developer shell. Create a branch from engine. Describe the football rule, an input that fails and the expected outcome. Include source attribution and an independent test using fictitious identifiers.

- Run the [C build](native/README.md) and [qualification examples](countries/README.md) for competition changes.
- For generator changes follow the [capacity build](capacity/README.md) and report counts and checks without uploading generated patches.
- For the optional JSON adapter and module planner run python -B test_tools.py at the root.
- Open [an issue](https://github.com/BobZ96/BobZ-Expansion/issues) with your toolchain, game version and reproduction. Mark offline evidence and game observations separately.

Keep game files, databases, generated game code, player records, saves, private paths and archives out of every commit and attachment. Review the entire branch before submission. Add only individually reviewed source paths to the allowlist.

Run `python -B audit_index.py` after staging each change. It reads the Git index, including forced additions. Review new allowlist entries and text manually for private data, ownership and licensing. This check cannot recognize every secret or audit earlier commits.
