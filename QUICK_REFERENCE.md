# Godot MCP Quick Reference

Quick reference for common operations and node types.

## 🎯 Common Commands

### Project Setup
```
Create a new project called "MyGame"
Open the project at /path/to/MyGame
Show me the project structure
```

### Scene Creation
```
Create a scene called "main" with a Node2D root
Create a scene called "player" with a CharacterBody2D root
Create a scene called "menu" with a Control root
```

### Adding Nodes
```
Add a Sprite2D node named "PlayerSprite" to scenes/player.tscn
Add a CollisionShape2D node named "Collision" to scenes/player.tscn with parent "Player"
Add a Label node named "ScoreLabel" to scenes/main.tscn with text "Score: 0"
```

### Script Creation
```
Create a script called "player" that extends CharacterBody2D
Create a script called "game_manager" that extends Node
Attach scripts/player.gd to the Player node in scenes/main.tscn
```

### Asset Management
```
List all PNG files in my asset library
Import /path/to/sprite.png to assets/sprites/player.png
```

### Running Games
```
Run my game
Stop the game
```

## 📦 Common Node Types

### 2D Game Nodes

#### CharacterBody2D
For player characters and NPCs with physics
```
Add a CharacterBody2D node named "Player"
```

#### Sprite2D
Display 2D images
```
Add a Sprite2D node named "PlayerSprite"
Properties: texture, position, scale, rotation
```

#### AnimatedSprite2D
Play sprite animations
```
Add an AnimatedSprite2D node named "AnimatedPlayer"
```

#### Area2D
Detect overlaps (triggers, pickups, damage zones)
```
Add an Area2D node named "Hitbox"
```

#### StaticBody2D
Non-moving solid objects (platforms, walls)
```
Add a StaticBody2D node named "Platform"
```

#### RigidBody2D
Physics-driven objects (boxes, projectiles)
```
Add a RigidBody2D node named "Projectile"
```

#### CollisionShape2D
Defines collision boundaries (must be child of physics body)
```
Add a CollisionShape2D node named "Collision" with parent "Player"
```

#### Camera2D
Game camera
```
Add a Camera2D node named "MainCamera"
Properties: enabled, zoom, offset
```

#### TileMap
Grid-based tile system for levels
```
Add a TileMap node named "LevelTiles"
```

### UI Nodes (Control-based)

#### Label
Display text
```
Add a Label node named "ScoreLabel"
Properties: text, position, size
```

#### Button
Clickable button
```
Add a Button node named "StartButton"
Properties: text, position, size
```

#### TextureRect
Display textures in UI
```
Add a TextureRect node named "Icon"
```

#### Panel
Background panel for UI
```
Add a Panel node named "MenuBackground"
```

#### VBoxContainer / HBoxContainer
Organize UI elements vertically/horizontally
```
Add a VBoxContainer node named "MenuContainer"
```

#### ProgressBar
Visual progress indicator (health bars, loading bars)
```
Add a ProgressBar node named "HealthBar"
Properties: max_value, value
```

#### LineEdit
Text input field
```
Add a LineEdit node named "NameInput"
```

### Audio Nodes

#### AudioStreamPlayer2D
2D positional audio (footsteps, gunshots)
```
Add an AudioStreamPlayer2D node named "JumpSound"
```

#### AudioStreamPlayer
Non-positional audio (music, UI sounds)
```
Add an AudioStreamPlayer node named "BackgroundMusic"
```

### Other Useful Nodes

#### Timer
Execute code after a delay
```
Add a Timer node named "SpawnTimer"
Properties: wait_time, autostart, one_shot
```

#### Node
Generic container node
```
Add a Node node named "Enemies"
```

#### Node2D
2D transform node (position, rotation, scale)
```
Add a Node2D node named "LevelObjects"
```

#### Path2D / PathFollow2D
Make objects follow paths
```
Add a Path2D node named "EnemyPath"
Add a PathFollow2D node named "EnemyFollower" with parent "EnemyPath"
```

## 🎨 Common Properties

### Position
```
properties: {"position": "Vector2(100, 100)"}
```

### Scale
```
properties: {"scale": "Vector2(2, 2)"}
```

### Rotation
```
properties: {"rotation": 1.57}  # radians (1.57 ≈ 90 degrees)
```

### Text (Labels/Buttons)
```
properties: {"text": "Click Me!"}
```

### Size (Control nodes)
```
properties: {"size": "Vector2(200, 50)"}
```

### Visible
```
properties: {"visible": true}
```

### Modulate (tint color)
```
properties: {"modulate": "Color(1, 0, 0, 1)"}  # Red tint
```

## 💻 Common Script Patterns

### Basic Node Script
```gdscript
extends Node

func _ready():
    # Called when node enters scene tree
    pass

func _process(delta):
    # Called every frame
    pass
```

### Character Movement (Top-Down)
```gdscript
extends CharacterBody2D

const SPEED = 300.0

func _physics_process(delta):
    var direction = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
    velocity = direction * SPEED
    move_and_slide()
```

### Character Movement (Platformer)
```gdscript
extends CharacterBody2D

const SPEED = 200.0
const JUMP_VELOCITY = -400.0
var gravity = ProjectSettings.get_setting("physics/2d/default_gravity")

func _physics_process(delta):
    if not is_on_floor():
        velocity.y += gravity * delta
    
    if Input.is_action_just_pressed("ui_accept") and is_on_floor():
        velocity.y = JUMP_VELOCITY
    
    var direction = Input.get_axis("ui_left", "ui_right")
    velocity.x = direction * SPEED
    
    move_and_slide()
```

### Button Click Handler
```gdscript
extends Button

func _ready():
    pressed.connect(_on_pressed)

func _on_pressed():
    print("Button clicked!")
```

### Timer Usage
```gdscript
extends Node

func _ready():
    var timer = $Timer
    timer.timeout.connect(_on_timer_timeout)
    timer.start()

func _on_timer_timeout():
    print("Timer finished!")
```

### Collision Detection (Area2D)
```gdscript
extends Area2D

func _ready():
    body_entered.connect(_on_body_entered)

func _on_body_entered(body):
    print("Something entered the area: ", body.name)
```

### Loading Scenes
```gdscript
extends Node

func change_scene(scene_path: String):
    get_tree().change_scene_to_file(scene_path)

# Example: change_scene("res://scenes/game_over.tscn")
```

### Spawning Nodes
```gdscript
extends Node2D

var enemy_scene = preload("res://scenes/enemy.tscn")

func spawn_enemy(pos: Vector2):
    var enemy = enemy_scene.instantiate()
    enemy.position = pos
    add_child(enemy)
```

## 🎮 Input Actions

Default Godot input actions you can use:
- `ui_left` - Left arrow / A
- `ui_right` - Right arrow / D
- `ui_up` - Up arrow / W
- `ui_down` - Down arrow / S
- `ui_accept` - Enter / Space
- `ui_cancel` - Escape

Use in code:
```gdscript
if Input.is_action_pressed("ui_left"):
    # Held down
    
if Input.is_action_just_pressed("ui_accept"):
    # Just pressed this frame
    
if Input.is_action_just_released("ui_right"):
    # Just released this frame
```

## 📁 File Paths

Always use `res://` for resource paths in Godot:
```gdscript
"res://scenes/player.tscn"
"res://scripts/game_manager.gd"
"res://assets/sprites/player.png"
"res://assets/sounds/jump.wav"
```

## 🔢 Common GDScript Types

### Vector2
```gdscript
var pos = Vector2(100, 200)
var direction = Vector2(1, 0).normalized()
```

### Color
```gdscript
var red = Color(1, 0, 0)
var semi_transparent = Color(1, 1, 1, 0.5)
```

### Arrays
```gdscript
var items = ["sword", "shield", "potion"]
items.append("helmet")
```

### Dictionaries
```gdscript
var player_data = {
    "name": "Hero",
    "level": 5,
    "health": 100
}
```

## 🎯 Best Practices

1. **Scene Organization**
   - One scene per game object type
   - Use meaningful names
   - Keep scenes in `scenes/` folder

2. **Script Organization**
   - One script per node type
   - Keep scripts in `scripts/` folder
   - Use clear, descriptive names

3. **Asset Organization**
   ```
   assets/
   ├── sprites/
   ├── sounds/
   ├── music/
   ├── fonts/
   └── shaders/
   ```

4. **Naming Conventions**
   - PascalCase for node names: `PlayerSprite`
   - snake_case for script files: `player_controller.gd`
   - snake_case for variables: `player_health`

5. **Performance**
   - Use `_physics_process()` for physics
   - Use `_process()` for regular updates
   - Avoid creating/destroying nodes every frame
   - Use object pooling for bullets/enemies

## 🚀 Quick Start Workflow

1. **Create project**
   ```
   Create a new project called "MyGame"
   ```

2. **Build main scene**
   ```
   Create a scene called "main" with a Node2D root
   ```

3. **Add player**
   ```
   Create a scene called "player" with a CharacterBody2D root
   Add a Sprite2D node to the player scene
   Add a CollisionShape2D node to the player scene
   Create a player movement script
   ```

4. **Import assets**
   ```
   Generate player sprite using image gen
   Import sprite to project
   ```

5. **Test**
   ```
   Run the game
   ```

## 📚 Resources

- Godot Docs: https://docs.godotengine.org/
- GDScript Reference: https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/
- Node Reference: https://docs.godotengine.org/en/stable/classes/

---

**Keep this reference handy while building your games! 🎮**
