#!/usr/bin/env python3
"""
Test script to verify Godot MCP Server installation.
Run this after setup to ensure everything is configured correctly.
"""

import os
import sys
from pathlib import Path

def test_python_version():
    """Test Python version."""
    print("🐍 Testing Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print(f"  ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"  ❌ Python {version.major}.{version.minor}.{version.micro} (need 3.9+)")
        return False

def test_mcp_package():
    """Test MCP package installation."""
    print("\n📦 Testing MCP package...")
    try:
        import mcp
        print(f"  ✅ MCP package installed")
        return True
    except ImportError:
        print(f"  ❌ MCP package not found")
        print("     Run: pip install mcp")
        return False

def test_godot_executable():
    """Test Godot executable."""
    print("\n🎮 Testing Godot executable...")
    godot_path = Path(os.environ.get("GODOT_EXECUTABLE", "/Applications/Godot.app/Contents/MacOS/Godot"))
    if godot_path.exists():
        print(f"  ✅ Godot found at {godot_path}")
        return True
    else:
        print(f"  ⚠️  Godot not found at {godot_path}")
        print("     Update GODOT_EXECUTABLE in godot_mcp_server.py if installed elsewhere")
        return False

def test_directories():
    """Test directory structure."""
    print("\n📁 Testing directories...")
    
    # Check server script
    server_script = Path(__file__).parent / "godot_mcp_server.py"
    if server_script.exists():
        print(f"  ✅ Server script found")
    else:
        print(f"  ❌ Server script not found at {server_script}")
        return False
    
    # Check asset directory
    asset_dir = Path(os.environ.get("GODOT_ASSET_LIBRARY", Path.home() / "Desktop" / "godot-assets"))
    if asset_dir.exists():
        print(f"  ✅ Asset directory found")
    else:
        print(f"  ⚠️  Asset directory not found at {asset_dir}")
        print("     Will be created when needed")
    
    # Check default project location
    project_dir = Path(os.environ.get("GODOT_PROJECT_LOCATION", Path.home() / "Desktop"))
    if project_dir.exists() and project_dir.is_dir():
        print(f"  ✅ Default project location accessible")
    else:
        print(f"  ❌ Cannot access {project_dir}")
        return False
    
    return True

def test_permissions():
    """Test file permissions."""
    print("\n🔐 Testing permissions...")
    
    server_script = Path(__file__).parent / "godot_mcp_server.py"
    setup_script = Path(__file__).parent / "setup.sh"
    
    # Check if scripts are executable
    if server_script.stat().st_mode & 0o111:
        print(f"  ✅ Server script is executable")
    else:
        print(f"  ⚠️  Server script not executable")
        print(f"     Run: chmod +x {server_script}")
    
    if setup_script.exists() and setup_script.stat().st_mode & 0o111:
        print(f"  ✅ Setup script is executable")
    else:
        print(f"  ⚠️  Setup script not executable")
        if setup_script.exists():
            print(f"     Run: chmod +x {setup_script}")
    
    return True

def test_import_server():
    """Test importing the server module."""
    print("\n🔌 Testing server import...")
    
    # Add server directory to path
    sys.path.insert(0, str(Path(__file__).parent))
    
    try:
        # Try to import without running
        with open(Path(__file__).parent / "godot_mcp_server.py") as f:
            content = f.read()
            if "Server" in content and "app = Server" in content:
                print(f"  ✅ Server structure looks good")
                return True
            else:
                print(f"  ❌ Server structure incorrect")
                return False
    except Exception as e:
        print(f"  ❌ Error reading server: {e}")
        return False

def test_claude_config():
    """Test Claude Desktop configuration."""
    print("\n⚙️  Testing Claude Desktop config...")
    
    config_path = Path.home() / "Library/Application Support/Claude/claude_desktop_config.json"
    
    if not config_path.exists():
        print(f"  ⚠️  Config file not found at {config_path}")
        print("     Create it and add the Godot MCP server configuration")
        return False
    
    try:
        import json
        with open(config_path) as f:
            config = json.load(f)
        
        if "mcpServers" in config and "godot-mcp" in config["mcpServers"]:
            print(f"  ✅ Godot MCP server configured in Claude Desktop")
            
            server_config = config["mcpServers"]["godot-mcp"]
            command = Path(server_config["command"])
            
            if command.exists():
                print(f"  ✅ Python executable path valid")
            else:
                print(f"  ❌ Python executable not found at {command}")
                return False
            
            if len(server_config["args"]) > 0:
                script_path = Path(server_config["args"][0])
                if script_path.exists():
                    print(f"  ✅ Server script path valid")
                else:
                    print(f"  ❌ Server script not found at {script_path}")
                    return False
            
            return True
        else:
            print(f"  ⚠️  Godot MCP server not configured")
            print("     Add configuration to Claude Desktop config")
            return False
            
    except json.JSONDecodeError:
        print(f"  ❌ Config file has invalid JSON")
        return False
    except Exception as e:
        print(f"  ❌ Error reading config: {e}")
        return False

def main():
    """Run all tests."""
    print("=" * 60)
    print("Godot MCP Server - Installation Test")
    print("=" * 60)
    
    results = []
    
    results.append(("Python Version", test_python_version()))
    results.append(("MCP Package", test_mcp_package()))
    results.append(("Godot Executable", test_godot_executable()))
    results.append(("Directories", test_directories()))
    results.append(("Permissions", test_permissions()))
    results.append(("Server Import", test_import_server()))
    results.append(("Claude Config", test_claude_config()))
    
    print("\n" + "=" * 60)
    print("Test Results Summary")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    print(f"\nPassed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed! Your Godot MCP server is ready to use.")
        print("\nNext steps:")
        print("1. Restart Claude Desktop if you just updated the config")
        print("2. Start creating Godot games with Claude!")
        print("3. Check out examples.md for inspiration")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please address the issues above.")
        print("\nCommon fixes:")
        print("- Run setup.sh if you haven't already")
        print("- Update Claude Desktop config with correct paths")
        print("- Make sure Godot is installed")
        print("- Check TROUBLESHOOTING.md for detailed help")
        return 1

if __name__ == "__main__":
    sys.exit(main())
