#!/bin/bash
# Run Streamlit app
# Make sure virtual environment is activated

echo "Starting Streamlit app..."
echo "Make sure you've activated the virtual environment:"
echo "  source venv/bin/activate"
echo ""
echo "Starting app on http://localhost:8501"
echo ""

streamlit run streamlit_app/app.py

