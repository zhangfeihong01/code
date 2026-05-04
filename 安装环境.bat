@echo on
cd /d "%~dp0"
python -m venv myenv
call myenv\Scripts\activate.bat
pip install -r ins.txt
pause