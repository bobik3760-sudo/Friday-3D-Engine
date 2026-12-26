@echo off
rem Drag a mod folder (or zip) onto this file.
cd /d "%~dp0"
python -m pip install -q pillow
if exist base (python convert.py "%~1" out base) else (python convert.py "%~1" out)
pause
