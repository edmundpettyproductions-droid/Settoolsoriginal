#!/bin/bash
cd "$(dirname "$0")"

echo ""
echo " =========================================="
echo "   SET TOOLS  --  starting local server"
echo " =========================================="
echo ""

if [ ! -f .env ]; then
    echo " [!] No .env file found."
    echo "     Copy .env.example to .env and add your ANTHROPIC_API_KEY."
    echo ""
fi

echo " Installing / verifying dependencies..."
pip3 install -r requirements.txt --quiet 2>/dev/null || pip install -r requirements.txt --quiet

echo ""
echo " Server starting at http://localhost:5000"
echo " Opening browser in 2 seconds..."
echo ""

sleep 2 && open "http://localhost:5000" &

python3 app.py || python app.py
