# Godot MCP Server

A Model Context Protocol (MCP) server that allows Claude to programmatically create and control Godot game projects.

## 🎮 Features

- **Project Management**: Create, open, and inspect Godot projects
- **Scene Creation**: Build game scenes with nodes programmatically
- **Script Management**: Create and attach GDScript files to nodes
- **Asset Import**: Import images, sounds, and other assets
- **Game Control**: Run and stop games directly from Claude
- **Asset Library**: Integration with your godot-assets directory

## 📋 Prerequisites

- **Python 3.9+**: Required for running the MCP server
- **Godot 4.x**: Game engine (installed at `/Applications/Godot.app/Contents/MacOS/Godot`)
- **Claude Desktop**: For using the MCP server

## 🚀 Installation

1. **Run the setup script:**
   ```bash
   cd /path/to/godot-mcp
   chmod +x setup.sh
   ./setup.sh
   ```

2. **Configure Claude Desktop:**
   
   Edit your Claude Desktop config file:
   - **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
   
   Add the Godot MCP server:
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

3. **Restart Claude Desktop**

## 🛠️ Available Tools

### Project Management

#### `create_project`
Create a new Godot project with folder structure.

**Parameters:**
- `name` (required): Project name
- `location` (optional): Project location (default: `~/Desktop/`)

**Example:**
```
Create a new Godot project called "MyGame"
```

#### `open_project`
Set the active project for subsequent operations.

**Parameters:**
- `path` (required): Full path to project directory

**Example:**
```
Open the Godot project at ~/Desktop/MyGame
```

#### `get_project_structure`
View the file/folder structure of a project.

**Parameters:**
- `path` (optional): Project path (uses current project if not specified)

**Example:**
```
Show me the structure of my current Godot project
```

### Scene Management

#### `create_scene`
Create a new `.tscn` scene file.

**Parameters:**
- `scene_name` (required): Scene file name (without .tscn)
- `root_node_type` (optional): Root node type (default: "Node2D")
- `folder` (optional): Subfolder (default: "scenes")

**Supported node types:**
- `Node2D` - 2D games
- `Node3D` - 3D games
- `Control` - UI elements
- `Node` - Generic node

**Example:**
```
Create a new scene called "MainMenu" with a Control root node
```

#### `add_node`
Add a child node to an existing scene.

**Parameters:**
- `scene_path` (required): Path to scene file (e.g., "scenes/main.tscn")
- `node_type` (required): Type of node to add
- `node_name` (required): Name for the new node
- `parent` (optional): Parent node path (default: "." for root)
- `properties` (optional): Dictionary of node properties

**Common node types:**
- **2D**: Sprite2D, AnimatedSprite2D, CharacterBody2D, Area2D, CollisionShape2D
- **UI**: Label, Button, TextureRect, Panel, VBoxContainer
- **Other**: Camera2D, AudioStreamPlayer2D, Timer

**Example:**
```
Add a Sprite2D node named "Player" to scenes/main.tscn with position property set to Vector2(100, 100)
```

### Script Management

#### `create_script`
Create a new GDScript file.

**Parameters:**
- `script_name` (required): Script name (without .gd)
- `extends_class` (optional): Class to extend (default: "Node")
- `code` (optional): Script code content
- `folder` (optional): Subfolder (default: "scripts")

**Example:**
```
Create a script called "player_controller" that extends CharacterBody2D
```

#### `attach_script`
Attach a script to a node in a scene.

**Parameters:**
- `scene_path` (required): Path to scene file
- `node_name` (required): Name of node to attach script to
- `script_path` (required): Path to script file

**Example:**
```
Attach scripts/player_controller.gd to the Player node in scenes/main.tscn
```

### Asset Management

#### `import_asset`
Copy an asset file into the project.

**Parameters:**
- `source_path` (required): Full path to source file
- `dest_path` (required): Destination path within project

**Example:**
```
Import the file ~/Desktop/godot-assets/player.png to assets/sprites/player.png
```

#### `list_asset_library`
List available assets from the godot-assets directory.

**Parameters:**
- `filter` (optional): Filter by file extension (e.g., "png", "mp3")

**Example:**
```
List all PNG files in my asset library
```

### Game Control

#### `run_game`
Launch the Godot game.

**Example:**
```
Run my game
```

#### `stop_game`
Stop the running Godot game.

**Example:**
```
Stop the game
```

#### `export_game`
Export the game for a specific platform.

**Parameters:**
- `preset` (required): Export preset name (e.g., "Windows Desktop", "macOS", "Linux/X11")
- `output_path` (required): Full path for exported game

**Example:**
```
Export my game for macOS to ~/Desktop/MyGame.app
```

## 📝 Workflow Example

Here's a typical workflow for creating a simple game:

```
1. Create a new project called "PlatformerGame"

2. Create a scene called "main" with a Node2D root

3. Add a Sprite2D node named "Player" to scenes/main.tscn

4. Create a script called "player" that extends CharacterBody2D with this code:
   extends CharacterBody2D
   
   var speed = 200
   
   func _physics_process(delta):
       var direction = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
       velocity = direction * speed
       move_and_slide()

5. Attach scripts/player.gd to the Player node in scenes/main.tscn

6. Import my player sprite from the asset library to assets/sprites/player.png

7. Run the game
```

## 🎨 Integration with Image Generation MCP

This MCP works seamlessly with the godot-image-gen MCP:

1. **Generate sprites** using the image gen MCP:
   ```
   Generate a sprite of a robot character with blue armor
   ```

2. **Import into your project**:
   ```
   Import the generated robot sprite to assets/sprites/robot.png
   ```

3. **Use in your scene**:
   ```
   Add a Sprite2D node and set its texture to res://assets/sprites/robot.png
   ```

## 🗂️ Project Structure

When you create a project, this structure is automatically created:

```
MyGame/
├── project.godot          # Project configuration
├── scenes/                # Scene files (.tscn)
├── scripts/               # GDScript files (.gd)
└── assets/
    ├── sprites/           # Image assets
    └── sounds/            # Audio assets
```

## 🔧 Configuration

### Godot Executable Path

If Godot is installed in a different location, edit `godot_mcp_server.py`:

```python
GODOT_EXECUTABLE = "/your/path/to/Godot"
```

### Default Project Location

To change where projects are created by default:

```python
DEFAULT_PROJECT_LOCATION = Path("/your/preferred/path")
```

### Asset Library Path

To change the asset library directory:

```python
ASSET_LIBRARY_PATH = Path("/your/assets/path")
```

## 🐛 Troubleshooting

### "Godot executable not found"
- Check that Godot is installed at `/Applications/Godot.app/Contents/MacOS/Godot`
- Update `GODOT_EXECUTABLE` in `godot_mcp_server.py` if needed

### "No active project"
- Use `open_project` to set an active project before other operations
- Or create a new project with `create_project`

### "Failed to create scene/script"
- Ensure you have an active project
- Check that the target directory exists
- Verify file permissions

### MCP server not showing in Claude
- Check that the config path is correct in `claude_desktop_config.json`
- Ensure the virtual environment was created successfully
- Restart Claude Desktop after config changes
- Check Claude Desktop logs at: `~/Library/Logs/Claude/`

## 📚 Advanced Usage

### Custom Node Properties

You can set custom properties when adding nodes:

```
Add a Camera2D node named "MainCamera" to scenes/main.tscn with properties:
- position: Vector2(320, 240)
- zoom: Vector2(2, 2)
- enabled: true
```

### Multi-line Scripts

For complex scripts, provide the full code:

```
Create a script called "enemy_ai" that extends CharacterBody2D with this code:

extends CharacterBody2D

var speed = 100
var player = null

func _ready():
    player = get_node("/root/Main/Player")

func _physics_process(delta):
    if player:
        var direction = (player.position - position).normalized()
        velocity = direction * speed
        move_and_slide()
```

### Scene Hierarchies

Build complex scene hierarchies:

```
1. Create a scene called "player" with CharacterBody2D root
2. Add a Sprite2D node named "Sprite" with parent "."
3. Add a CollisionShape2D node named "Collision" with parent "."
4. Add an Area2D node named "HitBox" with parent "."
5. Add a CollisionShape2D node named "HitBoxShape" with parent "HitBox"
```

## 🤝 Contributing

This is a personal MCP server, but feel free to fork and customize for your needs!

## 📄 License

MIT License - Feel free to use and modify as needed.

## 🔗 Related

- [Godot Image Generation MCP](../godot-image-gen/) - Generate game assets with AI
- [Godot Documentation](https://docs.godotengine.org/)
- [MCP Documentation](https://modelcontextprotocol.io/)

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Godot documentation
3. Check MCP server logs

---

**Happy Game Development! 🎮✨**
