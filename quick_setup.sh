#!/bin/bash
echo "Heart Treatment System - Quick Setup"
echo "===================================="

echo ""
echo "Checking Python environment..."
python3 check_python.py

echo ""
echo "Setting up models..."
python3 minimal_setup.py

echo ""
echo "Starting server..."
python3 minimal_app.py
