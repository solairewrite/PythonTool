@echo off
cd /d "%~dp0..\py\code"
cmd /k py -3 compare_code_progress.py
