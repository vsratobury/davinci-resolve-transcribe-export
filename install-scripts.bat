@echo off
REM Быстрая установка скриптов DaVinci Resolve Transcription Export
REM Запускать от имени обычного пользователя (не администратора)

echo ============================================
echo  Установка скриптов DaVinci Resolve
echo ============================================
echo.

REM Путь к папке Scripts Resolve
set SCRIPTS_PATH=%PROGRAMDATA%\Blackmagic Design\DaVinci Resolve\Fusion\Scripts\Utility

REM Проверка существования папки
if not exist "%SCRIPTS_PATH%" (
    echo ❌ Папка Scripts не найдена!
    echo Путь: %SCRIPTS_PATH%
    echo.
    echo Возможные причины:
    echo   1. DaVinci Resolve не установлен
    echo   2. Неправильный путь к папке
    echo   3. Нет прав доступа
    pause
    exit /b 1
)

echo ✅ Папка Scripts найдена: %SCRIPTS_PATH%
echo.

REM Список файлов для копирования
echo 📁 Файлы для установки:
echo   - transcribe-export-menu.py (основной скрипт)
echo   - diagnostic-transcription.py (диагностика)
pause

echo.
echo 🚀 Копирование файлов...
echo.

REM Используем for /f для надёжного копирования с путями
for %%F in (transcribe-export-menu.py diagnostic-transcription.py) do (
    if exist "%%F" (
        copy /Y "%%F" "%SCRIPTS_PATH%"
        if %ERRORLEVEL% EQU 0 (
            echo ✅ %%F скопировано
        ) else (
            echo ❌ Ошибка копирования %%F
        )
    ) else (
        echo ⚠️  Файл %%F не найден в текущей директории
    )
)

echo.
echo ============================================
echo  Установка завершена!
echo ============================================
echo.
echo 📝 Следующие шаги:
echo   1. Перезапустите DaVinci Resolve
echo   2. Проверьте меню Workspace > Scripts
echo   3. Выберите клипы в Media Pool и запустите скрипт
echo.
pause