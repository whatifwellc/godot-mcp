# Godot MCP Server - Project Structure

```
godot-mcp/
├── godot_mcp_server.py              # Main MCP server implementation
├── setup.sh                         # Setup script for installation
├── test_installation.py             # Test script to verify setup
├── requirements.txt                 # Python dependencies
├── README.md                        # Main documentation
├── QUICK_REFERENCE.md               # Quick reference for common operations
├── TROUBLESHOOTING.md               # Troubleshooting guide
├── CHANGELOG.md                     # Version history
├── examples.md                      # Complete game examples
├── claude_desktop_config_example.json  # Example Claude config
├── .gitignore                       # Git ignore file
└── venv/                            # Python virtual environment (created by setup)
    ├── bin/
    │   └── python                   # Python interpreter
    └── lib/
        └── python3.x/
            └── site-packages/
                └── mcp/             # MCP package
```

## File Descriptions

### Core Files

#### `godot_mcp_server.py`
The main MCP server implementation. Contains:
- **GodotProject class**: Project management operations
- **GodotScene class**: Scene file parsing and manipulation
- **GodotScript class**: GDScript file creation and management
- **GodotCLI class**: Godot command-line interface operations
- **12 MCP tools**: All the tools available to Claude
- **Server initialization**: MCP server setup and communication

Key features:
- Parses and generates .tscn (scene) files
- Creates and manages .gd (script) files
- Handles Godot CLI for running/exporting games
- Manages file system operations
- Provides rich error messages

#### `setup.sh`
Automated setup script that:
- Checks Python version
- Creates virtual environment
- Installs dependencies
- Verifies Godot installation
- Creates asset library directory
- Provides configuration instructions

#### `requirements.txt`
Python package dependencies:
- `mcp>=1.0.0` - Model Context Protocol library

### Documentation Files

#### `README.md`
Main documentation covering:
- Installation instructions
- All 12 tools with parameters and examples
- Workflow examples
- Integration with image-gen MCP
- Configuration options
- Troubleshooting basics

#### `QUICK_REFERENCE.md`
Quick reference guide with:
- Common commands
- Node types and properties
- Script patterns
- GDScript examples
- File path conventions
- Best practices

#### `examples.md`
10 complete game examples:
1. Simple clicker game
2. Top-down character controller
3. Platformer base
4. Enemy AI with chase behavior
5. Menu system
6. Health system
7. Shooting mechanic
8. Score persistence
9. Sound effects
10. Complete mini-game

#### `TROUBLESHOOTING.md`
Comprehensive troubleshooting covering:
- Installation issues
- Claude Desktop integration
- Project issues
- Scene and script issues
- Asset issues
- Game running issues
- Export issues
- Debugging techniques

#### `CHANGELOG.md`
Version history and feature list.

### Configuration Files

#### `claude_desktop_config_example.json`
Example configuration showing:
- How to configure Godot MCP
- How to configure alongside image-gen MCP
- Correct path format

#### `.gitignore`
Excludes from version control:
- Python cache files
- Virtual environment
- IDE files
- OS files
- Test projects

### Test Files

#### `test_installation.py`
Comprehensive test script that checks:
- Python version
- MCP package installation
- Godot executable
- Directory structure
- File permissions
- Server structure
- Claude Desktop configuration

## Key Classes and Functions

### GodotProject
```python
Methods:
- exists() -> bool
- create(project_name: str) -> bool
- get_structure() -> dict
```

### GodotScene
```python
Methods:
- create(scene_path, root_node_type, scene_name) -> bool
- parse(scene_path) -> dict
- add_node(scene_path, node_type, node_name, parent, properties) -> bool
```

### GodotScript
```python
Methods:
- create(script_path, extends_class, code) -> bool
- attach_to_node(scene_path, node_name, script_path) -> bool
```

### GodotCLI
```python
Methods:
- run_project(project_path) -> tuple[bool, str]
- stop_project(project_path) -> tuple[bool, str]
- export_project(project_path, preset, output_path) -> tuple[bool, str]
```

## MCP Tools

1. **create_project** - Create new Godot projects
2. **open_project** - Set active project
3. **get_project_structure** - View project files
4. **create_scene** - Create .tscn files
5. **add_node** - Add nodes to scenes
6. **create_script** - Create .gd files
7. **attach_script** - Link scripts to nodes
8. **import_asset** - Copy assets into project
9. **run_game** - Launch the game
10. **stop_game** - Stop running game
11. **export_game** - Export builds
12. **list_asset_library** - List available assets

## Configuration Variables

Located in `godot_mcp_server.py`:

```python
GODOT_EXECUTABLE = "/Applications/Godot.app/Contents/MacOS/Godot"
DEFAULT_PROJECT_LOCATION = Path(os.environ.get("GODOT_PROJECT_LOCATION", Path.home() / "Desktop"))
ASSET_LIBRARY_PATH = Path(os.environ.get("GODOT_ASSET_LIBRARY", Path.home() / "Desktop" / "godot-assets"))
```

## Integration Points

### With Godot Engine
- File system manipulation (create/modify .tscn and .gd files)
- CLI execution for running and exporting
- Project configuration via project.godot

### With Image Generation MCP
- Shares asset library directory
- Can import generated images
- Works alongside in Claude Desktop

### With Claude Desktop
- Configured via claude_desktop_config.json
- Runs in separate Python process
- Communicates via MCP protocol

## Development Workflow

1. **User asks Claude to create game**
2. **Claude calls MCP tools** (create_project, create_scene, etc.)
3. **MCP server executes operations** (file creation, Godot CLI calls)
4. **Results returned to Claude**
5. **Claude provides feedback to user**

## File Formats

### .tscn (Scene files)
```
[gd_scene load_steps=1 format=3 uid="uid://..."]

[node name="Node" type="Node2D"]
property = value
```

### .gd (Script files)
```gdscript
extends Node2D

func _ready():
    pass

func _process(delta):
    pass
```

### project.godot (Project config)
```
config_version=5

[application]
config/name="ProjectName"
config/features=PackedStringArray("4.3", "Forward Plus")
```

## Dependencies

### System Requirements
- macOS 10.15+
- Python 3.9+
- Godot 4.x
- Claude Desktop

### Python Packages
- mcp (Model Context Protocol library)

### Optional
- godot-image-gen MCP (for asset generation)

## Error Handling

The server provides detailed error messages for:
- Missing projects
- Invalid file paths
- Godot execution failures
- File permission issues
- Parse errors
- Missing dependencies

All errors include context and suggestions for resolution.

## Logging

Logging configuration in server:
```python
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("godot-mcp")
```

Log locations:
- Server logs: `~/Library/Logs/Claude/mcp*.log`
- Godot output: Captured via subprocess

## Future Enhancements

Potential additions (see CHANGELOG.md):
- Hot reload support
- Scene templates
- Visual debugging
- Plugin management
- Advanced node editing
- Scene merging tools
- Performance profiling
- Asset optimization

---

**This structure enables Claude to have full programmatic control over Godot game development! 🎮**
