# small-tts-ru · Малый голос

![alt text](image.png)

Offline Russian text-to-speech in a single file. Choose the 24 KiB Python script or the 47.7 KiB browser app. Both include the voice weights. No network, GPU, external packages or system voices are needed for synthesis.

[Python sample](examples/demo-ru.wav) · [Browser sample](examples/small-tts-ru.wav) · [Russian transcript](examples/demo.txt) · [По-русски](README.ru.md)

## Browser

Download [index.html](index.html) and open it locally. Enter up to 2,000 characters, adjust speed and pitch, then press Ctrl+Enter or Cmd+Enter. Seek on the waveform or save a WAV. The interface is in Russian.

## Python 3.9+

Download [small_ru.py](small_ru.py) and run it from a UTF-8 terminal. On Windows, replace `python3` with `py -3`.

```bash
python3 small_ru.py "Привет! Как твои дела?" hello.wav
```

Without an output path the script writes `voice.wav`, replacing any existing file with that name.

```python
import small_ru

small_ru.save('На горе стоит з+амок.', 'castle.wav', speed=0.95, pitch=1.1)
pcm = small_ru.speak('На двери висит зам+ок.')  # raw 16 kHz mono PCM, signed 16-bit LE
```

## Pronunciation

Place `+` before a stressed vowel: `з+амок` (castle) vs `зам+ок` (lock). Write `ё` explicitly. Spell out numbers for natural phrasing: digits are read individually. Latin letters are skipped. This is an experimental robotic voice; stress, consonants and intonation can be inaccurate.

## How it works

Two networks share 17,352 learned weights in total. The first (142 → 15 → 2) predicts duration and pitch. The second (189 → 56 → 48 → 40) estimates 39 spectral bands and voicing every 5 ms. A minimum-phase filter shapes pulses and noise into speech.

The [development directory](dev/) contains unquantized weights, templates, the stress dictionary and training scripts. See [build and training notes in Russian](dev/TRAINING.md). Training requires additional packages and data; neither is needed for playback.

## Credits and voice license

Inspired by [small-tts](https://github.com/rockyfellr/small-tts). The Russian networks were trained on synthetic utterances from [Piper ru_RU-ruslan-medium](https://huggingface.co/rhasspy/piper-voices/tree/main/ru/ru_RU/ruslan/medium), using [FrequencyWords](https://github.com/hermitdave/FrequencyWords) for prompts. Source corpus: Lenar Gabdrakhmanov, Rustem Garaev and Evgenii Razinkov (2019), [RUSLAN: Russian Spoken Language Corpus for Speech Synthesis](https://ruslan-corpus.github.io/).

Voice weights, including embedded copies: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Noncommercial use only; credit the source, indicate changes and share adapted weights under the same license. This notice covers the voice weights, not a separate license for the code.
