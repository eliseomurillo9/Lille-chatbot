@echo off
start cmd /k "ollama serve"
timeout /t 3 > nul
start cmd /k "cd /d C:\Users\elise\Downloads\lancer_copilote2 && streamlit run app.py"