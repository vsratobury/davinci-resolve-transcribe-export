# DaVinci Resolve Transcription Export Utility

> Экспорт текстовых расшифровок с таймкодами для выбранных файлов Media Pool в DaVinci Resolve Studio 21.2+

## 📁 Структура проекта

```
davinci-resolve-transcribe-export/
├── scripts/              # Python скрипты
│   ├── transcribe-export-menu.py    # Основной скрипт экспорта
│   └── diagnostic-transcription.py  # Диагностический инструмент
├── docs/                 # Документация
│   ├── README.md                    # Этот файл
│   ├── INSTALLATION-INSTRUCTIONS.md # Пошаговая установка
│   ├── QUICK-REFERENCE.md           # Быстрый справочник
│   └── ...
└── .gitignore            # Игнорирование временных файлов
```

## 🚀 Быстрый старт

### 1. Установка скриптов в DaVinci Resolve

Скопируйте файл `scripts/diagnostic-transcription.py` в:
```
%PROGRAMDATA%/Blackmagic Design/DaVinci Resolve/Fusion/Scripts/Utility/
```

### 2. Использование

#### Экспорт транскрипций:
1. Откройте проект в DaVinci Resolve Studio 21.2+
2. Выберите один или несколько клипов в Media Pool (Ctrl+клик для множественного выбора)
3. Перейдите: **Workspace > Scripts > transcribe-export-menu.py**
4. Транскрипции будут сохранены в:
   ```
   Documents/DaVinci_Transcripts/<ProjectName>/Export_<timestamp>/
   ```

#### Диагностика API:
1. Откройте консоль: **Edit > Console** (или Ctrl+Shift+C)
2. Вставьте содержимое `diagnostic-transcription.py`
3. Выберите клип в Media Pool и запустите скрипт
4. Проверьте структуру транскрипции

## 📖 Документация

| Файл | Описание |
|------|----------|
| [`INSTALLATION-INSTRUCTIONS.md`](docs/INSTALLATION-INSTRUCTIONS.md) | Подробная пошаговая инструкция установки |
| [`QUICK-REFERENCE.md`](docs/QUICK-REFERENCE.md) | Быстрый справочник по использованию |
| [`README-MASTER.md`](docs/README-MASTER.md) | Полное руководство (если доступно) |

## ⚙️ Настройки

Основные параметры находятся в `scripts/transcribe-export-menu.py`:

```python
USER_DOCS = os.path.join(os.path.expanduser("~"), "Documents")
OUTPUT_FOLDER = os.path.join(USER_DOCS, "DaVinci_Transcripts")
LANGUAGE = "ru"  # Язык транскрипции
SHOW_DIALOG = True  # Показывать диалог при завершении
```

## 🛠️ Требования

- DaVinci Resolve Studio **21.2+** (AI Transcription поддерживается)
- Windows OS
- Python API для DaVinci Resolve (встроен в Resolve)

## 📝 Формат вывода

Транскрипции сохраняются в формате Markdown с таймкодами как заголовки:

```
# 🎬 Название клипа

**Exported:** 2026-12-14 15:30:00

**[00:00:00;00 - 00:00:15;12] (Спикер 1)**

Текст первой фразы...

---

**Total segments:** 45
```

## 🐛 Отладка

Если возникают проблемы с экспортом:

1. Запустите диагностический скрипт для проверки структуры транскрипции
2. Проверьте, что выбранные клипы имеют AI Transcription
3. Убедитесь, что версия Resolve поддерживает `GetTranscription()` API

## 📄 Лицензия

Скрипты предоставляются "как есть" без каких-либо гарантий.

---

**Версия:** 1.0  
**Последнее обновление:** 2026-12-14
