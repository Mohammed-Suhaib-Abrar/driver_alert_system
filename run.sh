#!/bin/bash
echo "===================================="
echo " Driver Alert System - Setup & Run"
echo "===================================="
echo

# Create venv if not exists
if [ ! -d "venv" ]; then
    echo "[1/3] Creating virtual environment..."
    python3 -m venv venv
else
    echo "[1/3] Virtual environment already exists, skipping..."
fi

# Activate and install
echo "[2/3] Installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt --quiet

# Run
echo "[3/3] Starting Drowsiness Detector..."
echo
echo ">> Press Q in the camera window to quit <<"
echo
python Drowsiness_detection.py
