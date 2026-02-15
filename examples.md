# Godot MCP Examples

Complete examples showing how to build games with the Godot MCP Server.

## 🎯 Example 1: Simple Clicker Game

Create a complete clicker game with score tracking.

### Step-by-Step

```
Claude, help me create a simple clicker game in Godot:

1. Create a new project called "ClickerGame"

2. Create a scene called "main" with a Control root node

3. Add a Label node named "ScoreLabel" to scenes/main.tscn with properties:
   - text: "Score: 0"
   - position: Vector2(20, 20)

4. Add a Button node named "ClickButton" to scenes/main.tscn with properties:
   - text: "Click Me!"
   - position: Vector2(150, 100)
   - size: Vector2(200, 100)

5. Create a script called "game_controller" that extends Control with this code:

extends Control

var score = 0

func _ready():
    $ClickButton.pressed.connect(_on_button_pressed)

func _on_button_pressed():
    score += 1
    $ScoreLabel.text = "Score: " + str(score)

6. Attach scripts/game_controller.gd to the main root node in scenes/main.tscn

7. Run the game
```

## 🏃 Example 2: Top-Down Character Controller

Create a character that can move around with arrow keys.

### Step-by-Step

```
Claude, create a top-down character controller:

1. Create a new project called "TopDownGame"

2. Create a scene called "main" with a Node2D root

3. Add a CharacterBody2D node named "Player" to scenes/main.tscn

4. Add a Sprite2D node named "PlayerSprite" to scenes/main.tscn with parent "Player"

5. Add a CollisionShape2D node named "Collision" to scenes/main.tscn with parent "Player"

6. Create a script called "player_movement" that extends CharacterBody2D with this code:

extends CharacterBody2D

const SPEED = 300.0

func _physics_process(delta):
    var direction = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
    
    if direction:
        velocity = direction * SPEED
    else:
        velocity = velocity.move_toward(Vector2.ZERO, SPEED * delta)
    
    move_and_slide()

7. Attach scripts/player_movement.gd to the Player node in scenes/main.tscn

8. Generate a player sprite using the image gen MCP

9. Import the generated sprite to assets/sprites/player.png

10. Run the game
```

## 🎮 Example 3: Platformer Base

Create the foundation for a 2D platformer game.

### Step-by-Step

```
Claude, help me build a platformer game foundation:

1. Create a new project called "PlatformerGame"

2. Create a scene called "player" with a CharacterBody2D root node

3. Add a Sprite2D node named "Sprite" to scenes/player.tscn with parent "."

4. Add a CollisionShape2D node named "Collision" to scenes/player.tscn with parent "."

5. Create a script called "player_platformer" that extends CharacterBody2D with this code:

extends CharacterBody2D

const SPEED = 200.0
const JUMP_VELOCITY = -400.0
var gravity = ProjectSettings.get_setting("physics/2d/default_gravity")

func _physics_process(delta):
    # Add gravity
    if not is_on_floor():
        velocity.y += gravity * delta
    
    # Handle jump
    if Input.is_action_just_pressed("ui_accept") and is_on_floor():
        velocity.y = JUMP_VELOCITY
    
    # Get input direction
    var direction = Input.get_axis("ui_left", "ui_right")
    if direction:
        velocity.x = direction * SPEED
    else:
        velocity.x = move_toward(velocity.x, 0, SPEED)
    
    move_and_slide()

6. Attach scripts/player_platformer.gd to the root node in scenes/player.tscn

7. Create a scene called "main" with a Node2D root

8. Create a scene called "platform" with a StaticBody2D root

9. Add a CollisionShape2D node to scenes/platform.tscn

10. Add a Sprite2D node to scenes/platform.tscn for visual representation

11. Run the game
```

## 🎲 Example 4: Enemy AI with Chase Behavior

Create an enemy that chases the player.

### Step-by-Step

```
Claude, create an enemy with chase AI:

1. Open my existing game project (assuming you have a player already)

2. Create a scene called "enemy" with a CharacterBody2D root

3. Add a Sprite2D node named "Sprite" to scenes/enemy.tscn

4. Add a CollisionShape2D node named "Collision" to scenes/enemy.tscn

5. Create a script called "enemy_chase" that extends CharacterBody2D with this code:

extends CharacterBody2D

@export var speed = 150.0
@export var chase_range = 300.0

var player = null

func _ready():
    # Find player in the scene
    player = get_tree().get_first_node_in_group("player")

func _physics_process(delta):
    if player:
        var distance = position.distance_to(player.position)
        
        if distance < chase_range:
            var direction = (player.position - position).normalized()
            velocity = direction * speed
        else:
            velocity = velocity.move_toward(Vector2.ZERO, speed * delta)
        
        move_and_slide()

6. Attach scripts/enemy_chase.gd to the root node in scenes/enemy.tscn

7. Make sure your player node is in the "player" group in the scene
```

## 🎨 Example 5: Menu System

Create a main menu with buttons.

### Step-by-Step

```
Claude, create a game menu system:

1. Create a new project called "GameWithMenu"

2. Create a scene called "main_menu" with a Control root

3. Add a VBoxContainer node named "MenuContainer" to scenes/main_menu.tscn with properties:
   - position: Vector2(250, 150)
   - size: Vector2(300, 200)

4. Add a Label node named "Title" to scenes/main_menu.tscn with parent "MenuContainer" and properties:
   - text: "My Awesome Game"

5. Add a Button node named "PlayButton" to scenes/main_menu.tscn with parent "MenuContainer" and properties:
   - text: "Play Game"

6. Add a Button node named "OptionsButton" to scenes/main_menu.tscn with parent "MenuContainer" and properties:
   - text: "Options"

7. Add a Button node named "QuitButton" to scenes/main_menu.tscn with parent "MenuContainer" and properties:
   - text: "Quit"

8. Create a script called "main_menu" that extends Control with this code:

extends Control

func _ready():
    $MenuContainer/PlayButton.pressed.connect(_on_play_pressed)
    $MenuContainer/OptionsButton.pressed.connect(_on_options_pressed)
    $MenuContainer/QuitButton.pressed.connect(_on_quit_pressed)

func _on_play_pressed():
    get_tree().change_scene_to_file("res://scenes/game.tscn")

func _on_options_pressed():
    print("Options menu - to be implemented")

func _on_quit_pressed():
    get_tree().quit()

9. Attach scripts/main_menu.gd to the root node in scenes/main_menu.tscn

10. Create a scene called "game" with a Node2D root for the actual game
```

## 🎯 Example 6: Health System

Add a health system with visual health bar.

### Step-by-Step

```
Claude, add a health system to my game:

1. Create a scene called "health_bar" with a Control root

2. Add a ProgressBar node named "HealthBar" to scenes/health_bar.tscn with properties:
   - size: Vector2(200, 20)
   - max_value: 100
   - value: 100

3. Create a script called "health_system" that extends Node with this code:

extends Node

@export var max_health = 100
var current_health = max_health

signal health_changed(new_health)
signal died

func _ready():
    current_health = max_health

func take_damage(amount):
    current_health = max(0, current_health - amount)
    health_changed.emit(current_health)
    
    if current_health <= 0:
        died.emit()

func heal(amount):
    current_health = min(max_health, current_health + amount)
    health_changed.emit(current_health)

func get_health_percentage():
    return float(current_health) / float(max_health)

4. Create a script called "health_bar_ui" that extends Control with this code:

extends Control

@onready var health_bar = $HealthBar
var health_system = null

func _ready():
    # Connect to the health system
    var player = get_tree().get_first_node_in_group("player")
    if player and player.has_node("HealthSystem"):
        health_system = player.get_node("HealthSystem")
        health_system.health_changed.connect(_on_health_changed)
        _on_health_changed(health_system.current_health)

func _on_health_changed(new_health):
    health_bar.value = new_health

5. Attach scripts/health_bar_ui.gd to the root node in scenes/health_bar.tscn
```

## 💥 Example 7: Shooting Mechanic

Add projectile shooting to your game.

### Step-by-Step

```
Claude, add shooting mechanics:

1. Create a scene called "bullet" with an Area2D root

2. Add a Sprite2D node named "Sprite" to scenes/bullet.tscn

3. Add a CollisionShape2D node named "Collision" to scenes/bullet.tscn

4. Create a script called "bullet" that extends Area2D with this code:

extends Area2D

@export var speed = 500
var direction = Vector2.RIGHT

func _ready():
    body_entered.connect(_on_body_entered)

func _physics_process(delta):
    position += direction * speed * delta

func _on_body_entered(body):
    if body.has_method("take_damage"):
        body.take_damage(10)
    queue_free()

func set_direction(new_direction):
    direction = new_direction.normalized()
    rotation = direction.angle()

5. Attach scripts/bullet.gd to the root node in scenes/bullet.tscn

6. Add this shooting code to your player script:

var bullet_scene = preload("res://scenes/bullet.tscn")

func _input(event):
    if event.is_action_pressed("shoot"):  # You'll need to set this in project settings
        shoot()

func shoot():
    var bullet = bullet_scene.instantiate()
    bullet.position = position
    
    # Shoot in the direction the player is facing
    var mouse_pos = get_global_mouse_position()
    var shoot_direction = (mouse_pos - position).normalized()
    bullet.set_direction(shoot_direction)
    
    get_parent().add_child(bullet)
```

## 🏆 Example 8: Score Persistence

Save and load high scores.

### Step-by-Step

```
Claude, add score persistence:

1. Create a script called "save_system" that extends Node with this code:

extends Node

const SAVE_PATH = "user://save_data.json"

func save_score(score: int) -> void:
    var save_data = {
        "high_score": score,
        "timestamp": Time.get_unix_time_from_system()
    }
    
    var file = FileAccess.open(SAVE_PATH, FileAccess.WRITE)
    if file:
        file.store_string(JSON.stringify(save_data))
        file.close()

func load_score() -> int:
    if not FileAccess.file_exists(SAVE_PATH):
        return 0
    
    var file = FileAccess.open(SAVE_PATH, FileAccess.READ)
    if file:
        var json_string = file.get_as_text()
        file.close()
        
        var json = JSON.new()
        var error = json.parse(json_string)
        
        if error == OK:
            var data = json.data
            return data.get("high_score", 0)
    
    return 0

2. Add this to your game controller to use the save system:

var save_system = preload("res://scripts/save_system.gd").new()
var high_score = 0
var current_score = 0

func _ready():
    add_child(save_system)
    high_score = save_system.load_score()
    update_score_display()

func add_points(points: int):
    current_score += points
    if current_score > high_score:
        high_score = current_score
        save_system.save_score(high_score)
    update_score_display()

func update_score_display():
    $ScoreLabel.text = "Score: " + str(current_score)
    $HighScoreLabel.text = "High Score: " + str(high_score)
```

## 🔊 Example 9: Sound Effects

Add sound effects to your game.

### Step-by-Step

```
Claude, add sound effects:

1. Import sound files to your project:
   - Import jump.mp3 to assets/sounds/jump.mp3
   - Import shoot.mp3 to assets/sounds/shoot.mp3
   - Import hit.mp3 to assets/sounds/hit.mp3

2. Add AudioStreamPlayer nodes to your main scene:
   - Add AudioStreamPlayer node named "JumpSound"
   - Add AudioStreamPlayer node named "ShootSound"
   - Add AudioStreamPlayer node named "HitSound"

3. In your game scripts, play sounds like this:

# When player jumps
func jump():
    velocity.y = JUMP_VELOCITY
    $JumpSound.play()

# When player shoots
func shoot():
    var bullet = bullet_scene.instantiate()
    get_parent().add_child(bullet)
    $ShootSound.play()

# When taking damage
func take_damage(amount):
    health -= amount
    $HitSound.play()

4. For background music, add an AudioStreamPlayer and set it to autoplay in the inspector
```

## 🎪 Example 10: Complete Mini-Game

Put it all together into a complete asteroid shooter game.

### Complete Example

```
Claude, create a complete asteroid shooter game:

1. Create a new project called "AsteroidShooter"

2. Set up the player ship with movement and shooting

3. Create asteroids that spawn randomly

4. Add collision detection and scoring

5. Create a game over screen

6. Add background music and sound effects

Here's the detailed breakdown:
[Follow through with creating each scene, script, and asset as needed]
```

---

## 💡 Tips for Using These Examples

1. **Start Simple**: Begin with Example 1 or 2 before moving to complex examples
2. **Combine Examples**: Mix and match features from different examples
3. **Test Frequently**: Use `run_game` after each major addition
4. **Use Asset Library**: Generate sprites with the image gen MCP before building scenes
5. **Iterate**: Make small changes and test often

## 🔧 Debugging Tips

If something doesn't work:

1. **Check the project structure** with `get_project_structure`
2. **Verify node paths** match what you created
3. **Test scripts independently** before combining
4. **Check Godot output** for error messages
5. **Start fresh** if needed - projects are quick to recreate!

## 📚 Next Steps

After mastering these examples:
- Explore Godot's built-in nodes and features
- Add particle effects and shaders
- Create level systems with multiple scenes
- Implement save/load game functionality
- Build complex AI behaviors
- Add multiplayer capabilities

Happy game development! 🎮✨
