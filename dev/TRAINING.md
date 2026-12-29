## Обучение и сборка

Работайте в копии каталога `dev/`. После `python3 pack.py` выполните `python3 build.py` и перенесите `small_ru.py` и `index.html` в корень проекта. Для сборки только HTML скопируйте готовый `small_ru.py` в `dev/` и выполните `python3 build.py`.


В архиве сохранены model.npz (обе сети до квантования), шаблоны front/back,
словарь words и скрипты. Для переупаковки достаточно numpy и python3 pack.py.
Для переобучения использован Linux x86_64, Python 3.10, numpy 2.2.6, scipy 1.15.3,
numba 0.68.1, onnxruntime 1.23.2, onnx 1.17.0, piper-phonemize 1.1.0.
Установите эти пакеты в отдельном окружении. Для генерации учебных примеров
нужны файлы ru.onnx и ru.json, частотный список freq (не входят в архив):

```bash
base=https://huggingface.co/rhasspy/piper-voices/resolve/b35e8d70c72a6e090b48d2886a80bce91d8a9593/ru/ru_RU/ruslan/medium/ru_RU-ruslan-medium.onnx
curl -fL "$base" -o ru.onnx
curl -fL "$base.json" -o ru.json
curl -fL https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/ru/ru_50k.txt -o freq
mkdir -p data
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 gen.py
python3 analyze.py
python3 fit.py
python3 pack.py
```

Скрипты нужно запускать в чистой папке (включая отсутствие al.onnx и старых data).
Сохраните копию исходных весов: при обучении они перезаписываются. Случайность
учителя даёт различия при повторах. Входные материалы для обучения — 380 наборов
из семи частотных слов, произнесённых синтетическим голосом, не живые записи.
При анализе извлекаются спектры и оценки основного тона. В процессе обучения
уточняются фонемные границы динамическим программированием. Не открывайте
чужие файлы infos: это локальный промежуточный файл pickle из analyze.py.

## Источники

Веса голоса — CC BY-NC-SA 4.0, некоммерческое использование с атрибуцией
и сохранением лицензии. https://creativecommons.org/licenses/by-nc-sa/4.0/
Адаптация через обучение на синтезированных записях, исходный голос:
https://huggingface.co/rhasspy/piper-voices/tree/main/ru/ru_RU/ruslan/medium
RUSLAN: Lenar Gabdrakhmanov, Rustem Garaev, Evgenii Razinkov (2019),
Russian Spoken Language Corpus for Speech Synthesis. https://ruslan-corpus.github.io/
Частотный список для генерации фраз: https://github.com/hermitdave/FrequencyWords
