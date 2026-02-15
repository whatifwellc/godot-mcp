# Troubleshooting Guide

Common issues and solutions for the Godot MCP Server.

## 🔍 Installation Issues

### Issue: "Python 3 is not installed"

**Symptoms:**
- Setup script fails with Python not found error

**Solution:**
```bash
# Install Python 3 using Homebrew (macOS)
brew install python3

# Verify installation
python3 --version
```

### Issue: "Failed to create virtual environment"

**Symptoms:**
- `python3 -m venv venv` fails

**Solution:**
```bash
# Make sure venv module is available
python3 -m pip install --user virtualenv

# Or use virtualenv directly
pip3 install virtualenv
virtualenv venv
```

### Issue: "Godot executable not found"

**Symptoms:**
- Warning during setup about Godot not found
- "Godot executable not found" when running games

**Solution:**
1. Check if Godot is installed:
   ```bash
   ls -la /Applications/Godot.app/Contents/MacOS/Godot
   ```

2. If Godot is elsewhere, update `godot_mcp_server.py`:
   ```python
   GODOT_EXECUTABLE = "/your/path/to/Godot"
   ```

3. Download Godot from https://godotengine.org/download/macos/ if needed

## 🔌 Claude Desktop Integration

### Issue: MCP server not appearing in Claude

**Symptoms:**
- Tools not available in Claude Desktop
- No Godot MCP tools visible

**Solution:**

1. **Check config file location:**
   ```bash
   # macOS
   open ~/Library/Application\ Support/Claude/
   ```

2. **Verify config syntax:**
   ```bash
   # Check for JSON errors
   cat ~/Library/Application\ Support/Claude/claude_desktop_config.json | python3 -m json.tool
   ```

3. **Check paths are absolute:**
   ```json
   {
     "mcpServers": {
       "godot-mcp": {
         "command": "/path/to/godot-mcp/venv/bin/python",
         "args": ["/path/to/godot-mcp/godot_mcp_server.py"]
       }
     }
   }
   ```

4. **Restart Claude Desktop completely:**
   - Cmd+Q to quit
   - Relaunch from Applications

5. **Check Claude Desktop logs:**
   ```bash
   # View logs
   tail -f ~/Library/Logs/Claude/mcp*.log
   ```

### Issue: "Permission denied" errors

**Symptoms:**
- MCP server fails to start
- Permission errors in logs

**Solution:**
```bash
# Make scripts executable
chmod +x /path/to/godot-mcp/godot_mcp_server.py
chmod +x /path/to/godot-mcp/setup.sh

# Check virtual environment permissions
chmod -R u+rwx /path/to/godot-mcp/venv/
```

## 🎮 Project Issues

### Issue: "No active project"

**Symptoms:**
- Tools return "No active project" error
- Can't create scenes or scripts

**Solution:**
```
# First create or open a project
Create a new project called "MyGame"

# OR
Open the project at ~/Desktop/MyGame
```

### Issue: "Failed to create project"

**Symptoms:**
- Project creation fails
- Directory already exists error

**Solution:**
1. Check if directory already exists:
   ```bash
   ls -la ~/Desktop/MyGame
   ```

2. Remove existing directory if needed:
   ```bash
   rm -rf ~/Desktop/MyGame
   ```

3. Or use a different project name/location

### Issue: "Project structure is empty"

**Symptoms:**
- `get_project_structure` returns empty or minimal structure

**Solution:**
- Project might be too new
- Run the game once to let Godot generate files:
  ```
  Run my game
  ```

## 🎬 Scene Issues

### Issue: "Failed to create scene"

**Symptoms:**
- Scene creation fails
- File not found errors

**Solution:**
1. Make sure project is active
2. Check folder exists:
   ```
   Get project structure
   ```
3. Verify scene name has no special characters:
   ```
   # Good
   Create a scene called "main_menu"
   
   # Bad
   Create a scene called "main/menu"
   ```

### Issue: "Failed to add node"

**Symptoms:**
- Can't add nodes to scene
- Scene appears corrupted

**Solution:**
1. Check scene file exists:
   ```
   Get project structure
   ```

2. Verify node type is valid (see QUICK_REFERENCE.md)

3. Check parent path:
   ```
   # For root node
   parent: "."
   
   # For child of specific node
   parent: "Player"
   ```

4. Recreate scene if corrupted:
   ```bash
   # Backup and remove
   mv scenes/broken.tscn scenes/broken.tscn.backup
   
   # Then recreate in Claude
   Create a scene called "broken"
   ```

## 📝 Script Issues

### Issue: "Failed to attach script"

**Symptoms:**
- Script won't attach to node
- Node not found errors

**Solution:**
1. Verify node exists in scene:
   ```
   Show me the contents of scenes/main.tscn
   ```

2. Check exact node name (case-sensitive):
   ```
   # If node is named "Player"
   Attach script to Player (not "player")
   ```

3. Verify script exists:
   ```
   Get project structure
   ```

### Issue: Script has syntax errors

**Symptoms:**
- Game crashes on run
- Godot shows script errors

**Solution:**
1. Check script content:
   ```bash
   cat scripts/player.gd
   ```

2. Common GDScript errors:
   - Indentation (use tabs, not spaces)
   - Missing colons after function definitions
   - Wrong extends class

3. Recreate script with correct code:
   ```
   Create a script called "player" that extends CharacterBody2D with this code:
   [paste correct code]
   ```

## 🎨 Asset Issues

### Issue: "Failed to import asset"

**Symptoms:**
- Asset import fails
- File not found

**Solution:**
1. Check source file exists:
   ```bash
   ls -la /path/to/source/file.png
   ```

2. Use absolute paths:
   ```
   Import ~/Desktop/godot-assets/sprite.png to assets/sprites/sprite.png
   ```

3. Check destination folder exists or will be created

### Issue: Assets not showing in Godot

**Symptoms:**
- Imported assets don't appear
- Textures not loading

**Solution:**
1. Close and reopen the project in Godot
2. Let Godot reimport assets
3. Check file permissions:
   ```bash
   ls -la MyGame/assets/sprites/
   ```

## 🚀 Game Running Issues

### Issue: "Failed to run game"

**Symptoms:**
- Game won't start
- Godot executable error

**Solution:**
1. Verify Godot path:
   ```bash
   /Applications/Godot.app/Contents/MacOS/Godot --version
   ```

2. Check if Godot is already running:
   ```bash
   ps aux | grep Godot
   ```

3. Kill existing processes if needed:
   ```bash
   killall Godot
   ```

4. Try running manually to see errors:
   ```bash
   /Applications/Godot.app/Contents/MacOS/Godot --path ~/Desktop/MyGame
   ```

### Issue: Game crashes immediately

**Symptoms:**
- Game starts then crashes
- Black screen

**Solution:**
1. Check Godot console for errors
2. Verify main scene is set in project.godot
3. Check for script errors:
   - Missing nodes referenced in code
   - Wrong node paths
   - Syntax errors

4. Start with minimal scene:
   ```
   Create a simple scene with just a Node2D and test
   ```

### Issue: "No running process found" when stopping

**Symptoms:**
- Can't stop game
- Process already terminated

**Solution:**
- Game probably crashed or was closed manually
- This is not an error, just informational
- You can start a new game normally

## 📦 Export Issues

### Issue: "Export failed"

**Symptoms:**
- Can't export game
- Missing export template

**Solution:**
1. Export templates must be installed in Godot:
   - Open Godot
   - Go to Editor → Manage Export Templates
   - Install templates for your Godot version

2. Create export preset:
   - Open project in Godot
   - Go to Project → Export
   - Add export preset for your platform
   - Save and close

3. Then try exporting again via MCP

## 🔗 Integration Issues

### Issue: Can't find generated images from image-gen MCP

**Symptoms:**
- Generated images not in expected location

**Solution:**
1. Check image gen MCP asset library path:
   ```bash
   ls -la ~/Desktop/godot-assets/
   ```

2. List available assets:
   ```
   List all assets in the library
   ```

3. Import with full path:
   ```
   Import ~/Desktop/godot-assets/sprites/generated_sprite.png to assets/sprites/player.png
   ```

## 🐛 General Debugging

### Enable detailed logging

Edit `godot_mcp_server.py`:
```python
# Change logging level
logging.basicConfig(level=logging.DEBUG)
```

### Check MCP communication

```bash
# Monitor MCP server logs
tail -f ~/Library/Logs/Claude/mcp*.log
```

### Test MCP server directly

```bash
# Activate virtual environment
source /path/to/godot-mcp/venv/bin/activate

# Run server (will wait for input)
python godot_mcp_server.py
```

### Reset everything

If all else fails:
```bash
# 1. Remove virtual environment
rm -rf /path/to/godot-mcp/venv

# 2. Remove test projects
rm -rf ~/Desktop/TestGame

# 3. Run setup again
cd /path/to/godot-mcp
./setup.sh

# 4. Restart Claude Desktop
```

## 📞 Still Having Issues?

1. **Check the logs:**
   ```bash
   tail -n 100 ~/Library/Logs/Claude/mcp*.log
   ```

2. **Verify all paths:**
   - Python executable
   - MCP server script
   - Godot executable
   - Project directories

3. **Test components individually:**
   - Can you run Python scripts?
   - Can you run Godot manually?
   - Can you create files in the target directories?

4. **Check system requirements:**
   - macOS 10.15 or later
   - Python 3.9 or later
   - Godot 4.x
   - Sufficient disk space

## ✅ Quick Diagnostic Checklist

Run through this checklist:

- [ ] Python 3.9+ installed: `python3 --version`
- [ ] Virtual environment created: `ls venv/`
- [ ] MCP package installed: `venv/bin/pip list | grep mcp`
- [ ] Godot installed: `ls /Applications/Godot.app`
- [ ] Config file exists: `ls ~/Library/Application\ Support/Claude/claude_desktop_config.json`
- [ ] Config has correct paths (absolute paths)
- [ ] Scripts are executable: `ls -la *.py *.sh`
- [ ] Claude Desktop restarted after config changes
- [ ] Project directory is writable: `touch ~/Desktop/test.txt && rm ~/Desktop/test.txt`

If all checks pass and it still doesn't work, review the logs in detail.

---

**Most issues are related to paths or permissions. Double-check your configuration! 🔧**
