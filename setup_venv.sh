#!/bin/bash
# Setup script for virtual environment
# Run this once to set up your environment: bash setup_venv.sh

echo "Setting up virtual environment..."

# Remove old venv if it exists
if [ -d "venv" ]; then
    echo "Removing old virtual environment..."
    rm -rf venv
fi

# Create new virtual environment
echo "Creating new virtual environment..."
python3 -m venv venv

# Activate and upgrade pip
echo "Activating virtual environment and upgrading pip..."
source venv/bin/activate
pip install --upgrade pip

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

echo ""
echo "✓ Setup complete! To activate the environment, run:"
echo "  source venv/bin/activate"

