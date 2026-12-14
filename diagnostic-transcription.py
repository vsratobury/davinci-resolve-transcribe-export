#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Диагностический скрипт для проверки структуры транскрипции в DaVinci Resolve 21.2+
Запускать из консоли DaVinci Resolve (Edit > Console или Ctrl+Shift+C)
"""

import sys

# --- Инициализация Resolve API ---
try:
    # Пытаемся получить глобальную переменную resolve (используется в некоторых средах)
    resolve = resolve
except NameError:
    import DaVinciResolveScript as dvr
    resolve = dvr.scriptapp("Resolve")

project_manager = resolve.GetProjectManager()
project = project_manager.GetCurrentProject()
media_pool = project.GetMediaPool()

# --- Проверка выбранных клипов ---
selected_clips = media_pool.GetSelectedClips()
if not selected_clips:
    print("❌ Нет выбранных клипов в Media Pool")
    print("Выберите один или несколько клипов и запустите снова.")
    sys.exit(1)

print(f"✅ Найдено {len(selected_clips)} выбранного(-х) клип(-ов)")
print()

# --- Анализ структуры транскрипции ---
for idx, clip in enumerate(selected_clips, 1):
    print("=" * 70)
    print(f"Клип #{idx}: {clip.GetName()}")
    print("=" * 70)

    # Получаем транскрипцию
    transcription = clip.GetTranscription()

    if not transcription:
        print("⚠️  Транскрипция не найдена для этого клипа")
        continue

    print("\n📋 Ключи транскрипции:")
    for key in sorted(transcription.keys()):
        val = transcription[key]
        if isinstance(val, list):
            print(f"  • {key}: список ({len(val)} элементов)")
        elif isinstance(val, dict):
            print(f"  • {key}: словарь с ключами {list(val.keys())}")
        else:
            print(f"  • {key}: {val}")

    # Анализ сегментов
    segments = transcription.get("segments", [])
    if not segments:
        print("\n⚠️  Сегменты транскрипции пусты")
        continue

    print("\n📊 Первый сегмент (ключи):")
    first_seg = segments[0]
    for key in sorted(first_seg.keys()):
        val = first_seg[key]
        if isinstance(val, (list, dict)):
            print(f"  • {key}: {type(val).__name__}")
        else:
            # Отображаем значения с ограничением длины
            display_val = str(val)[:100] + "..." if len(str(val)) > 100 else str(val)
            print(f"  • {key}: {display_val}")

    print("\n📊 Пример данных из сегмента:")
    for key in sorted(first_seg.keys()):
        val = first_seg[key]
        if isinstance(val, (list, dict)):
            continue
        print(f"  {key:15} = {val}")

print("\n" + "=" * 70)
print("✅ Диагностика завершена!")
print("Проверьте наличие ключей startTC и endTC в сегментах.")
