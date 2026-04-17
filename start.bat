@echo off
REM Inicia o servidor App Caminhos na porta 8000 (LAN).
REM Acesse: http://<ip-da-maquina>:8000

cd /d "%~dp0backend"
call .venv\Scripts\activate.bat
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
