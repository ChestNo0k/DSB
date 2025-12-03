#!/bin/bash

echo "[1] Создание виртуального окружения..."
python3 -m venv venv

echo "[2] Активация окружения..."
source venv/bin/activate

echo "[3] Установка зависимостей..."
pip install --upgrade pip
pip install -r requirements.txt

echo "[4] Регистрация ядра Jupyter..."
python -m ipykernel install --user --name=venv --display-name "Python (venv)"

echo "✅ Готово! Открывай .ipynb и выбирай ядро 'Python (venv)' в VS Code или Jupyter"
