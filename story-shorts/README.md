# Story Shorts

Анімовані Shorts англійською: 2D-персонажі в 3D-сцені (Three.js), голос Kokoro (безкоштовний), субтитри по слову.
Ціль стилю: `passport/STYLE_PASSPORT.md`.

## Short 4: Why Escaping Prison Isn't a Crime in Germany (19.5 s)
Файл: `../Short4_Why_Escaping_Prison_Isnt_A_Crime_In_Germany.mp4` (1080x1920, 30 fps, -14 LUFS).

- **Title:** Why Escaping Prison Isn't a Crime in Germany
- **Alt title:** The Prison Break That's Legal in Germany
- **Hashtags:** #germany #funfacts #shorts
- **Description:** In Germany, breaking out of prison isn't a crime by itself: the law treats the urge to be
  free as human nature. Whatever you break or take on the way out still is.
  Source: German Criminal Code (StGB) §120 (helping an escape is punishable), §242 theft, §303 property damage.
- **Fact check:** escape itself is not an offence in Germany; helpers are punished (§120 StGB); crimes during the
  escape are charged; escapees can still be caught, returned and disciplined.

### Pipeline (`germany_prison/`)
1. `tts.py am_michael 1.25` -> `vo_am_michael.wav` (Kokoro model files in `m/`: kokoro-v1.0.int8.onnx, voices-v1.0.bin
   from github.com/thewh1teagle/kokoro-onnx releases `model-files-v1.0`). Rename to `vo.wav`.
2. `align.py vo.wav` -> `words.json` (faster-whisper small.en, aligned to `script.txt`).
3. `tex.py` -> procedural textures (needs `fonts/Montserrat.ttf`, Google Fonts OFL).
4. `index.html` = night prison scene: red-brick JVA, wall + wire, watchtower + searchlight, German flag,
   Fachwerk town + church, bus-stop "H" sign, moon, bloom. `npm i` (three@0.170).
5. `comp.py stills 0.5 3 ...` for a contact sheet; full render in parallel parts:
   `comp.py part 0 195 8780 part0.mp4` (x3), concat. ~3 min on 4 CPUs (swiftshader).
   Characters (`chars.py`): prisoner 4711 (stripes, beanie), guard (cap, moustache), guard's bike, § stamps.
6. `audio.py` -> mix.wav (sneaky pizzicato bed, crickets, whooshes, stamp thumps, bike bell, German two-tone siren);
   mastering commands at the end of the file.

Setup: `pip install playwright kokoro-onnx soundfile cairocffi opencv-python-headless faster-whisper`, Chrome/Chromium.
