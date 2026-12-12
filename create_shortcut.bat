@echo off
setlocal
set "APP_DIR=%~dp0"
if "%APP_DIR:~-1%"=="\" set "APP_DIR=%APP_DIR:~0,-1%"

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$s = (New-Object -ComObject WScript.Shell).CreateShortcut('%APP_DIR%\Mini Keyboard Typer.lnk');" ^
  "$s.TargetPath = '%APP_DIR%\run.bat';" ^
  "$s.WorkingDirectory = '%APP_DIR%';" ^
  "$s.IconLocation = '%APP_DIR%\assets\app-icon.ico,0';" ^
  "$s.Description = 'Launch Mini Keyboard Typer';" ^
  "$s.WindowStyle = 7;" ^
  "$s.Save()"

if %errorlevel%==0 (
    echo Created "%APP_DIR%\Mini Keyboard Typer.lnk" with custom icon.
) else (
    echo Failed to create shortcut.
    exit /b 1
)
