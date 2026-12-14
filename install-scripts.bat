@echo off
REM Installation script for DaVinci Resolve Transcription Export scripts
echo Installing transcribe-export scripts...
mkdir "%PROGRAMDATA%\Blackmagic Design\DaVinci Resolve\Fusion\Scripts\Utility" 2>nul
copy *.py "%PROGRAMDATA%\Blackmagic Design\DaVinci Resolve\Fusion\Scripts\Utility"
echo Installation complete! Please restart DaVinci Resolve.