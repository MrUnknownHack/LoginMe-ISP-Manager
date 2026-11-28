@echo off
cd /d D:\MH_ISP_Manager
if exist wa_server.js (
    where node >nul 2>nul && start /min "LoginMe WhatsApp Bridge" cmd /c "node wa_server.js"
)
start "" http://127.0.0.1:5000
python app.py
