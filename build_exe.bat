@echo off
REM Builds FahamSeat.exe (run on Windows with Python 3.9+ installed)
python -m pip install --upgrade pyinstaller || exit /b 1
python -m PyInstaller --noconfirm --onefile --windowed --name FahamSeat ^
  --uac-admin --hidden-import faham_seat.backends.windows ^
  gui_entry.py || exit /b 1
echo.
echo Done: dist\FahamSeat.exe
