#!/bin/bash

# Godot MCP Server Setup Script
echo "🎮 Setting up Godot MCP Server..."

# Get the directory where the script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Check Python version
echo "Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.9 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Found Python $PYTHON_VERSION"

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install mcp

# Check Godot installation
GODOT_PATH="${GODOT_EXECUTABLE:-/Applications/Godot.app/Contents/MacOS/Godot}"
if [ -f "$GODOT_PATH" ]; then
    echo "✅ Godot found at $GODOT_PATH"
else
    echo "⚠️  Godot not found at $GODOT_PATH"
    echo "   Please update GODOT_EXECUTABLE in godot_mcp_server.py if Godot is installed elsewhere"
fi

# Create asset library directory if it doesn't exist
ASSET_DIR="${GODOT_ASSET_LIBRARY:-$HOME/Desktop/godot-assets}"
if [ ! -d "$ASSET_DIR" ]; then
    echo "Creating asset library directory at $ASSET_DIR..."
    mkdir -p "$ASSET_DIR"
fi

# Make the server executable
chmod +x godot_mcp_server.py

echo ""
echo "✅ Setup complete!"
echo ""
echo "📝 Next steps:"
echo "1. Add the following to your Claude Desktop config:"
echo ""
echo '   "godot-mcp": {'
echo "     \"command\": \"$SCRIPT_DIR/venv/bin/python\","
echo "     \"args\": [\"$SCRIPT_DIR/godot_mcp_server.py\"]"
echo '   }'
echo ""
echo "2. Restart Claude Desktop"
echo "3. Start creating Godot games!"
echo ""
echo "💡 Tip: Check out the examples in examples.md"
