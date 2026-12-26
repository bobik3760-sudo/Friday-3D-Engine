GITHUB: upload source.zip and cia.zip as they are; build.yml goes in .github/workflows/
BUILD: install devkitPro (3ds-dev), then run: make
CONVERT (on PC, needs Python + ffmpeg):
  python convert.py PsychEngine/assets out
  python convert.py path/to/a_mod.zip out
INSTALL: copy the .zip files in out/psych and out/vslice (keep them zipped) into SD:/3ds/psych3ds/ and psych3ds.3dsx into SD:/3ds/
CONTROLS: D-pad or Y/B/X/A = notes. L/R = switch Psych/V-Slice. START = back/quit.
NOT YET: characters, stages, Lua/HScript, events, custom notes, videos, BPM-based effects.
Audio needs sdmc:/3ds/dspfirm.cdc (dump with DSP1).
