# Menu bank and playlist tools

BobZ96 wrote the UTF table reader and menu builder. Powered by FL ModStudio.

Historical FL27 diagnostics associated a startup failure with an incompatible menu override. Use the matching native template set together. A successful conversion alone cannot establish startup compatibility.

## Offline checks

Run Python 3.11 or 3.12 without optimization from this directory. No external packages or audio required.

~~~powershell
python -B test_audio.py
~~~

The tests rebuild a synthetic UTF cue graph, verify a cloned cue and the reserved stream, round-trip two text placeholders through an aligned bank, and check XML escaping and a 63-byte UTF-8 display field. They do not encode audio, rebuild a native cue graph or launch the game.

## Private workflow

Use only trusted, authorized offline inputs. Never point these tools at an installation. Use fresh output and scratch directories. Keep the generated files private. The output bank retains an original reference cue.

~~~powershell
python -B trilha_fl27.py ../tracks ../reference/common/sound/menu ../output --tmp ../scratch
~~~

Supply your own matching reference folder. A failed run may leave partial output.

The builder expects acb/BGM_P2P.acb, awb/BGM_P2P.awb and playlist/Playlist.xml under the reference folder. Supply FFmpeg with the adpcm_adx encoder on PATH separately. Provide 1 to 32 authorized files in MP3, FLAC, WAV, M4A or OGG format. Filenames use Artist - Title and sort by lowercase name. Conversion targets 48 kHz stereo. The generator follows the FL27 v1.30 cue layout and requires the first numbered cue and the SNA cue. It clones missing slots, rebuilds the aligned bank and updates the cue lengths, bank hash and menu lists. A different cue graph or XML layout may fail. Keep the bank, cue table and playlist together. Do not distribute templates or generated content.
