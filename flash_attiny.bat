@echo off
rem Program the UltimateFlasher ATtiny412 via the jtag2updi Nano (10-100 uF on Nano RST-GND).
cd /d "%~dp0"
set PIO=%USERPROFILE%\.platformio\penv\Scripts\pio.exe
if not exist "%PIO%" set PIO=pio
set PORT=%1
if "%PORT%"=="" set PORT=COM24
"%PIO%" run -e ATtiny412 -t upload --upload-port %PORT% > flash_log.txt 2>&1
if %errorlevel%==0 (echo SUCCESS>> flash_log.txt) else (echo FAILED>> flash_log.txt)
type flash_log.txt
pause
