#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
DaVinci Resolve Transcription Export Script with Timestamps
Экспортирует текстовые расшифровки с таймкодами для выбранных файлов Media Pool

Для DaVinci Resolve Studio 21.2+
Установить в: %PROGRAMDATA%/Blackmagic Design/DaVinci Resolve/Fusion/Scripts/Utility/
Запускать через: Workspace > Scripts > transcribe-export-menu.py
"""

import os
import sys
from datetime import datetime

# --- Настройки ---
# Динамическое определение пути к папке документов пользователя
USER_DOCS = os.path.join(os.path.expanduser("~"), "Documents")
OUTPUT_FOLDER = os.path.join(USER_DOCS, "DaVinci_Transcripts")
LANGUAGE = "ru"  # Язык транскрипции
SHOW_DIALOG = True  # Показывать диалог при завершении

# --- Инициализация Resolve API ---
try:
    # Если resolve уже импортирован глобально (в некоторых средах)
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
    print("⚠️  Нет выбранных клипов в Media Pool")
    print("Выберите один или несколько клипов (Ctrl+клик для множественного выбора)")
    sys.exit(1)

print(f"✅ Найдено {len(selected_clips)} выбранного(-х) клип(-ов)")

# --- Создание папки для экспорта ---
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
project_name = project.GetName() if project else "Unknown"
export_folder = os.path.join(
    OUTPUT_FOLDER,
    f"{project_name}",
    f"Export_{timestamp}"
)
os.makedirs(export_folder, exist_ok=True)
print(f"📁 Папка экспорта: {export_folder}")

# --- Форматирование таймкодов (Markdown: текст — главное) ---
def parse_timecode_to_seconds(timecode_str):
    """Парсит таймкод из UI Resolve (формат HH:MM:SS;FF) в секунды."""
    if timecode_str is None:
        return 0.0
    
    if isinstance(timecode_str, (int, float)):
        return float(timecode_str)
    
    if isinstance(timecode_str, str):
        try:
            parts = timecode_str.split(';')
            if len(parts) == 2:
                hms_part, frames_part = parts
                hms_parts = hms_part.split(':')
                if len(hms_parts) == 3:
                    hours = int(hms_parts[0])
                    minutes = int(hms_parts[1])
                    seconds = int(hms_parts[2])
                    frames = int(frames_part.strip())
                    total_seconds = hours * 3600 + minutes * 60 + seconds + frames / 25.0
                    return total_seconds
        except (ValueError, IndexError):
            pass
    
    return 0.0

def format_timecode(seconds):
    """Преобращает секунды в формат таймкода HH:MM:SS;FF (как в UI Resolve)."""
    if seconds is None or seconds < 0:
        return "00:00:00;00"
    
    frames = int(round((seconds % 1) * 25))
    frames = max(0, min(24, frames))
    
    total_seconds = int(seconds)
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    secs = total_seconds % 60
    
    return f"{hours:02d}:{minutes:02d}:{secs:02d};{frames:02d}"

def format_timecode_display(seconds):
    """Форматирует таймкод для отображения (с дробными секундами)"""
    if seconds is None:
        return "--:--:--.---"
    
    total_seconds = float(seconds)
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    secs = int(total_seconds % 60)
    ms = int(round((total_seconds - int(total_seconds)) * 1000))
    
    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{ms:03d}"

# --- Экспорт транскрипций ---
total_segments = 0

for idx, clip in enumerate(selected_clips, 1):
    print(f"\n[{idx}/{len(selected_clips)}] Обработка: {clip.GetName()}")
    
    transcription = clip.GetTranscription()
    
    if not transcription:
        print("  ⚠️  Транскрипция не найдена")
        continue
    
    segments = transcription.get("segments", [])
    if not segments:
        print("  ⚠️  Сегменты транскрипции пусты")
        continue
    
    total_segments += len(segments)
    
    lines = []
    clip_name = clip.GetName()
    
    for seg in segments:
        start_time_raw = seg.get("startTC", 0)
        end_time_raw = seg.get("endTC", 0)
        text = seg.get("text", "")
        speaker = seg.get("speaker", "Unknown")
        
        start_seconds = parse_timecode_to_seconds(start_time_raw)
        end_seconds = parse_timecode_to_seconds(end_time_raw)
        
        start_tc = format_timecode(start_seconds)
        end_tc = format_timecode(end_seconds)
        
        if speaker and speaker.strip():
            lines.append(f"[{start_tc} - {end_tc}] [{speaker}]")
            lines.append(text)
        else:
            lines.append(f"[{start_tc} - {end_tc}] {text}")
    
    output_filename = f"{clip_name.replace(' ', '_').replace('.','_')}_transcript.md"
    output_path = os.path.join(export_folder, output_filename)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"# 🎬 {clip_name}\n\n")
        f.write(f"**Exported:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        for line in lines:
            if line.startswith('[') and ']' in line and '] [' in line:
                f.write("---\n")
                f.write(line + "\n\n")
            else:
                # Это текст — пишем как обычный параграф
                f.write(line + "\n")
        
        f.write("\n---\n\n")
        f.write(f"**Total segments:** {len(lines)}\n")
        f.write("**Format:** Markdown (text-focused, timestamps as headers)\n")
    
    print(f"  ✓ Экспортировано: {output_filename} (Markdown)\n")

print("\n" + "=" * 60)
print("📊 ИТОГОВЫЙ ОТЧЁТ")
print("=" * 60)
print(f"Клипов обработано: {len(selected_clips)}")
print(f"Всего сегментов: {total_segments}")
print(f"Папка экспорта: {export_folder}")

if SHOW_DIALOG:
    import webbrowser
    if os.path.exists(export_folder):
        webbrowser.open(f"file://{export_folder}")
        print("\n🌐 Браузер открыл папку с экспортом")
    else:
        print("\n⚠️  Папка экспорта не создана")
