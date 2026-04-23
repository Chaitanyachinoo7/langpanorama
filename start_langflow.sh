#!/bin/bash

echo "========================================="
echo "🌊 Starting Langflow Visual Builder... 🌊"
echo "========================================="
echo "Langflow provides a UI to build LangChain and LangGraph workflows visually."
echo ""
echo "Note: If you haven't installed dependencies yet, press Ctrl+C and run:"
echo "pip install -r requirements.txt"
echo ""
echo "Once the server starts, access the UI in your web browser (usually at http://127.0.0.1:7860)."
echo "========================================="

python -m langflow run
