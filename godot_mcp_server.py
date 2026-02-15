#!/usr/bin/env python3
"""
Godot MCP Server
Allows Claude to programmatically create and control Godot games.
"""

import asyncio
import json
import logging
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any, Optional

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("godot-mcp")

# Godot configuration
GODOT_EXECUTABLE = os.environ.get("GODOT_EXECUTABLE", "/Applications/Godot.app/Contents/MacOS/Godot")
DEFAULT_PROJECT_LOCATION = Path(os.environ.get("GODOT_PROJECT_LOCATION", Path.home() / "Desktop"))
ASSET_LIBRARY_PATH = Path(os.environ.get("GODOT_ASSET_LIBRARY", Path.home() / "Desktop" / "godot-assets"))

# Global state
current_project: Optional[Path] = None
running_processes = {}


class GodotProject:
    """Manages Godot project operations."""
    
    def __init__(self, project_path: Path):
        self.path = project_path
        self.project_file = project_path / "project.godot"
    
    def exists(self) -> bool:
        return self.project_file.exists()
    
    def create(self, project_name: str) -> bool:
        """Create a new Godot project."""
        try:
            self.path.mkdir(parents=True, exist_ok=True)
            
            # Create basic project.godot file
            project_config = f"""config_version=5

[application]

config/name="{project_name}"
config/features=PackedStringArray("4.3", "Forward Plus")
config/icon="res://icon.svg"

[rendering]

renderer/rendering_method="forward_plus"
"""
            self.project_file.write_text(project_config)
            
            # Create default folders
            (self.path / "scenes").mkdir(exist_ok=True)
            (self.path / "scripts").mkdir(exist_ok=True)
            (self.path / "assets").mkdir(exist_ok=True)
            (self.path / "assets" / "sprites").mkdir(exist_ok=True)
            (self.path / "assets" / "sounds").mkdir(exist_ok=True)
            
            logger.info(f"Created project: {project_name} at {self.path}")
            return True
        except Exception as e:
            logger.error(f"Failed to create project: {e}")
            return False
    
    def get_structure(self) -> dict:
        """Get project file structure."""
        def scan_dir(path: Path, max_depth: int = 3, current_depth: int = 0) -> dict:
            if current_depth >= max_depth:
                return {}
            
            structure = {}
            try:
                for item in sorted(path.iterdir()):
                    if item.name.startswith('.'):
                        continue
                    
                    if item.is_file():
                        structure[item.name] = {
                            "type": "file",
                            "size": item.stat().st_size,
                            "extension": item.suffix
                        }
                    elif item.is_dir():
                        structure[item.name] = {
                            "type": "directory",
                            "contents": scan_dir(item, max_depth, current_depth + 1)
                        }
            except PermissionError:
                pass
            
            return structure
        
        return scan_dir(self.path)


class GodotScene:
    """Manages Godot scene (.tscn) files."""
    
    @staticmethod
    def create(scene_path: Path, root_node_type: str = "Node2D", scene_name: str = "Scene") -> bool:
        """Create a new scene file."""
        try:
            scene_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Basic .tscn structure
            scene_content = f"""[gd_scene load_steps=1 format=3 uid="uid://generated_{scene_path.stem}"]

[node name="{scene_name}" type="{root_node_type}"]
"""
            scene_path.write_text(scene_content)
            logger.info(f"Created scene: {scene_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to create scene: {e}")
            return False
    
    @staticmethod
    def parse(scene_path: Path) -> dict:
        """Parse a .tscn file into a structured format."""
        try:
            content = scene_path.read_text()
            lines = content.split('\n')
            
            parsed = {
                "header": "",
                "nodes": [],
                "resources": []
            }
            
            current_section = None
            current_node = None
            
            for line in lines:
                if line.startswith('[gd_scene'):
                    parsed["header"] = line
                elif line.startswith('[node'):
                    if current_node:
                        parsed["nodes"].append(current_node)
                    current_node = {"definition": line, "properties": []}
                elif line.startswith('[ext_resource') or line.startswith('[sub_resource'):
                    parsed["resources"].append(line)
                elif current_node and line.strip() and not line.startswith('['):
                    current_node["properties"].append(line)
            
            if current_node:
                parsed["nodes"].append(current_node)
            
            return parsed
        except Exception as e:
            logger.error(f"Failed to parse scene: {e}")
            return {}
    
    @staticmethod
    def add_node(scene_path: Path, node_type: str, node_name: str, 
                 parent: str = ".", properties: dict = None) -> bool:
        """Add a node to an existing scene."""
        try:
            parsed = GodotScene.parse(scene_path)
            if not parsed:
                return False
            
            # Create node definition
            node_def = f'[node name="{node_name}" type="{node_type}" parent="{parent}"]'
            new_node = {"definition": node_def, "properties": []}
            
            # Add properties
            if properties:
                for key, value in properties.items():
                    if isinstance(value, str):
                        new_node["properties"].append(f'{key} = "{value}"')
                    else:
                        new_node["properties"].append(f'{key} = {value}')
            
            parsed["nodes"].append(new_node)
            
            # Rebuild scene file
            lines = [parsed["header"], ""]
            
            for resource in parsed["resources"]:
                lines.append(resource)
            
            if parsed["resources"]:
                lines.append("")
            
            for node in parsed["nodes"]:
                lines.append(node["definition"])
                lines.extend(node["properties"])
                lines.append("")
            
            scene_path.write_text('\n'.join(lines))
            logger.info(f"Added node {node_name} to {scene_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to add node: {e}")
            return False


class GodotScript:
    """Manages GDScript (.gd) files."""
    
    @staticmethod
    def create(script_path: Path, extends_class: str = "Node", 
               code: str = "", include_ready: bool = True) -> bool:
        """Create a new GDScript file."""
        try:
            script_path.parent.mkdir(parents=True, exist_ok=True)
            
            script_content = f"extends {extends_class}\n\n"
            
            if include_ready and not code:
                script_content += """# Called when the node enters the scene tree for the first time.
func _ready():
\tpass


# Called every frame. 'delta' is the elapsed time since the previous frame.
func _process(delta):
\tpass
"""
            elif code:
                script_content += code
            
            script_path.write_text(script_content)
            logger.info(f"Created script: {script_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to create script: {e}")
            return False
    
    @staticmethod
    def attach_to_node(scene_path: Path, node_name: str, script_path: Path) -> bool:
        """Attach a script to a node in a scene."""
        try:
            parsed = GodotScene.parse(scene_path)
            if not parsed:
                return False
            
            # Find the node and add script property
            relative_script_path = f"res://{script_path.relative_to(scene_path.parent.parent)}"
            
            for node in parsed["nodes"]:
                if f'name="{node_name}"' in node["definition"]:
                    # Add or update script property
                    script_prop = f'script = ExtResource("{relative_script_path}")'
                    node["properties"] = [p for p in node["properties"] if not p.startswith('script =')]
                    node["properties"].insert(0, script_prop)
                    break
            
            # Rebuild scene file
            lines = [parsed["header"], ""]
            
            # Add external resource for script
            script_resource = f'[ext_resource type="Script" path="{relative_script_path}" id="script_{node_name}"]'
            if script_resource not in parsed["resources"]:
                parsed["resources"].append(script_resource)
            
            for resource in parsed["resources"]:
                lines.append(resource)
            
            lines.append("")
            
            for node in parsed["nodes"]:
                lines.append(node["definition"])
                lines.extend(node["properties"])
                lines.append("")
            
            scene_path.write_text('\n'.join(lines))
            logger.info(f"Attached script {script_path} to {node_name}")
            return True
        except Exception as e:
            logger.error(f"Failed to attach script: {e}")
            return False


class GodotCLI:
    """Manages Godot CLI operations."""
    
    @staticmethod
    async def run_project(project_path: Path) -> tuple[bool, str]:
        """Run a Godot project."""
        try:
            if not Path(GODOT_EXECUTABLE).exists():
                return False, f"Godot executable not found at {GODOT_EXECUTABLE}"
            
            cmd = [GODOT_EXECUTABLE, "--path", str(project_path)]
            
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            running_processes[str(project_path)] = process
            logger.info(f"Started Godot project: {project_path}")
            return True, f"Started project with PID {process.pid}"
        except Exception as e:
            logger.error(f"Failed to run project: {e}")
            return False, str(e)
    
    @staticmethod
    async def stop_project(project_path: Path) -> tuple[bool, str]:
        """Stop a running Godot project."""
        try:
            process = running_processes.get(str(project_path))
            if process:
                process.terminate()
                await process.wait()
                del running_processes[str(project_path)]
                return True, "Project stopped"
            return False, "No running process found"
        except Exception as e:
            return False, str(e)
    
    @staticmethod
    async def export_project(project_path: Path, preset: str, output_path: Path) -> tuple[bool, str]:
        """Export a Godot project."""
        try:
            if not Path(GODOT_EXECUTABLE).exists():
                return False, f"Godot executable not found at {GODOT_EXECUTABLE}"
            
            cmd = [
                GODOT_EXECUTABLE,
                "--headless",
                "--path", str(project_path),
                "--export-release", preset, str(output_path)
            ]
            
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            stdout, stderr = await process.communicate()
            
            if process.returncode == 0:
                return True, f"Exported to {output_path}"
            else:
                return False, f"Export failed: {stderr.decode()}"
        except Exception as e:
            return False, str(e)


# Initialize MCP server
app = Server("godot-mcp")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available Godot MCP tools."""
    return [
        Tool(
            name="create_project",
            description="Create a new Godot project with basic folder structure",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Name of the project"
                    },
                    "location": {
                        "type": "string",
                        "description": f"Optional: Project location (default: {DEFAULT_PROJECT_LOCATION})"
                    }
                },
                "required": ["name"]
            }
        ),
        Tool(
            name="open_project",
            description="Set the active Godot project for subsequent operations",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Full path to the project directory"
                    }
                },
                "required": ["path"]
            }
        ),
        Tool(
            name="get_project_structure",
            description="Get the file/folder structure of a Godot project",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Optional: Project path (uses current project if not specified)"
                    }
                }
            }
        ),
        Tool(
            name="create_scene",
            description="Create a new Godot scene (.tscn file)",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_name": {
                        "type": "string",
                        "description": "Name of the scene file (without .tscn extension)"
                    },
                    "root_node_type": {
                        "type": "string",
                        "description": "Type of root node (e.g., Node2D, Node3D, Control, Node)",
                        "default": "Node2D"
                    },
                    "folder": {
                        "type": "string",
                        "description": "Subfolder within project (default: 'scenes')",
                        "default": "scenes"
                    }
                },
                "required": ["scene_name"]
            }
        ),
        Tool(
            name="add_node",
            description="Add a node to an existing scene",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_path": {
                        "type": "string",
                        "description": "Relative path to scene file (e.g., 'scenes/main.tscn')"
                    },
                    "node_type": {
                        "type": "string",
                        "description": "Type of node to add (e.g., Sprite2D, CharacterBody2D, Label)"
                    },
                    "node_name": {
                        "type": "string",
                        "description": "Name for the new node"
                    },
                    "parent": {
                        "type": "string",
                        "description": "Parent node path (default: '.' for root)",
                        "default": "."
                    },
                    "properties": {
                        "type": "object",
                        "description": "Optional: Node properties as key-value pairs"
                    }
                },
                "required": ["scene_path", "node_type", "node_name"]
            }
        ),
        Tool(
            name="create_script",
            description="Create a new GDScript file",
            inputSchema={
                "type": "object",
                "properties": {
                    "script_name": {
                        "type": "string",
                        "description": "Name of the script file (without .gd extension)"
                    },
                    "extends_class": {
                        "type": "string",
                        "description": "Class to extend (e.g., Node2D, CharacterBody2D)",
                        "default": "Node"
                    },
                    "code": {
                        "type": "string",
                        "description": "Optional: Script code content"
                    },
                    "folder": {
                        "type": "string",
                        "description": "Subfolder within project (default: 'scripts')",
                        "default": "scripts"
                    }
                },
                "required": ["script_name"]
            }
        ),
        Tool(
            name="attach_script",
            description="Attach a script to a node in a scene",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_path": {
                        "type": "string",
                        "description": "Relative path to scene file"
                    },
                    "node_name": {
                        "type": "string",
                        "description": "Name of the node to attach script to"
                    },
                    "script_path": {
                        "type": "string",
                        "description": "Relative path to script file"
                    }
                },
                "required": ["scene_path", "node_name", "script_path"]
            }
        ),
        Tool(
            name="import_asset",
            description="Copy an asset file into the project",
            inputSchema={
                "type": "object",
                "properties": {
                    "source_path": {
                        "type": "string",
                        "description": "Full path to source asset file"
                    },
                    "dest_path": {
                        "type": "string",
                        "description": "Destination path within project (e.g., 'assets/sprites/player.png')"
                    }
                },
                "required": ["source_path", "dest_path"]
            }
        ),
        Tool(
            name="run_game",
            description="Launch the Godot game for the current project",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="stop_game",
            description="Stop the running Godot game",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="export_game",
            description="Export the game for a specific platform",
            inputSchema={
                "type": "object",
                "properties": {
                    "preset": {
                        "type": "string",
                        "description": "Export preset name (e.g., 'Windows Desktop', 'macOS', 'Linux/X11')"
                    },
                    "output_path": {
                        "type": "string",
                        "description": "Full path for exported game"
                    }
                },
                "required": ["preset", "output_path"]
            }
        ),
        Tool(
            name="list_asset_library",
            description="List available assets from the godot-assets directory",
            inputSchema={
                "type": "object",
                "properties": {
                    "filter": {
                        "type": "string",
                        "description": "Optional: Filter by file extension (e.g., 'png', 'mp3')"
                    }
                }
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls."""
    global current_project
    
    try:
        if name == "create_project":
            project_name = arguments["name"]
            location = Path(arguments.get("location", DEFAULT_PROJECT_LOCATION))
            project_path = location / project_name
            
            project = GodotProject(project_path)
            if project.create(project_name):
                current_project = project_path
                return [TextContent(
                    type="text",
                    text=f"✅ Created project '{project_name}' at {project_path}\n\nDefault folders created:\n- scenes/\n- scripts/\n- assets/sprites/\n- assets/sounds/\n\nProject is now active for subsequent operations."
                )]
            else:
                return [TextContent(type="text", text="❌ Failed to create project")]
        
        elif name == "open_project":
            project_path = Path(arguments["path"])
            project = GodotProject(project_path)
            
            if project.exists():
                current_project = project_path
                return [TextContent(
                    type="text",
                    text=f"✅ Opened project at {project_path}\n\nProject is now active for subsequent operations."
                )]
            else:
                return [TextContent(
                    type="text",
                    text=f"❌ Project not found at {project_path}\n\nMake sure the path contains a project.godot file."
                )]
        
        elif name == "get_project_structure":
            project_path = Path(arguments.get("path", current_project or ""))
            if not project_path:
                return [TextContent(type="text", text="❌ No project specified or active")]
            
            project = GodotProject(project_path)
            structure = project.get_structure()
            
            return [TextContent(
                type="text",
                text=f"📁 Project structure for {project_path.name}:\n\n```json\n{json.dumps(structure, indent=2)}\n```"
            )]
        
        elif name == "create_scene":
            if not current_project:
                return [TextContent(type="text", text="❌ No active project. Use 'open_project' first.")]
            
            scene_name = arguments["scene_name"]
            root_node_type = arguments.get("root_node_type", "Node2D")
            folder = arguments.get("folder", "scenes")
            
            scene_path = current_project / folder / f"{scene_name}.tscn"
            
            if GodotScene.create(scene_path, root_node_type, scene_name):
                return [TextContent(
                    type="text",
                    text=f"✅ Created scene: {folder}/{scene_name}.tscn\n\nRoot node type: {root_node_type}\n\nYou can now add nodes to this scene using 'add_node'."
                )]
            else:
                return [TextContent(type="text", text="❌ Failed to create scene")]
        
        elif name == "add_node":
            if not current_project:
                return [TextContent(type="text", text="❌ No active project. Use 'open_project' first.")]
            
            scene_path = current_project / arguments["scene_path"]
            node_type = arguments["node_type"]
            node_name = arguments["node_name"]
            parent = arguments.get("parent", ".")
            properties = arguments.get("properties", {})
            
            if GodotScene.add_node(scene_path, node_type, node_name, parent, properties):
                props_str = "\n".join([f"  - {k}: {v}" for k, v in properties.items()]) if properties else "  (none)"
                return [TextContent(
                    type="text",
                    text=f"✅ Added node to scene\n\nNode: {node_name}\nType: {node_type}\nParent: {parent}\nProperties:\n{props_str}"
                )]
            else:
                return [TextContent(type="text", text="❌ Failed to add node")]
        
        elif name == "create_script":
            if not current_project:
                return [TextContent(type="text", text="❌ No active project. Use 'open_project' first.")]
            
            script_name = arguments["script_name"]
            extends_class = arguments.get("extends_class", "Node")
            code = arguments.get("code", "")
            folder = arguments.get("folder", "scripts")
            
            script_path = current_project / folder / f"{script_name}.gd"
            
            if GodotScript.create(script_path, extends_class, code):
                return [TextContent(
                    type="text",
                    text=f"✅ Created script: {folder}/{script_name}.gd\n\nExtends: {extends_class}\n\nYou can attach this script to nodes using 'attach_script'."
                )]
            else:
                return [TextContent(type="text", text="❌ Failed to create script")]
        
        elif name == "attach_script":
            if not current_project:
                return [TextContent(type="text", text="❌ No active project. Use 'open_project' first.")]
            
            scene_path = current_project / arguments["scene_path"]
            node_name = arguments["node_name"]
            script_path = current_project / arguments["script_path"]
            
            if GodotScript.attach_to_node(scene_path, node_name, script_path):
                return [TextContent(
                    type="text",
                    text=f"✅ Attached script to node\n\nScript: {arguments['script_path']}\nNode: {node_name}\nScene: {arguments['scene_path']}"
                )]
            else:
                return [TextContent(type="text", text="❌ Failed to attach script")]
        
        elif name == "import_asset":
            if not current_project:
                return [TextContent(type="text", text="❌ No active project. Use 'open_project' first.")]
            
            source_path = Path(arguments["source_path"])
            dest_path = current_project / arguments["dest_path"]
            
            try:
                dest_path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source_path, dest_path)
                
                return [TextContent(
                    type="text",
                    text=f"✅ Imported asset\n\nFrom: {source_path}\nTo: {arguments['dest_path']}\n\nFile size: {dest_path.stat().st_size} bytes"
                )]
            except Exception as e:
                return [TextContent(type="text", text=f"❌ Failed to import asset: {e}")]
        
        elif name == "run_game":
            if not current_project:
                return [TextContent(type="text", text="❌ No active project. Use 'open_project' first.")]
            
            success, message = await GodotCLI.run_project(current_project)
            
            if success:
                return [TextContent(
                    type="text",
                    text=f"✅ Started Godot game\n\n{message}\n\nProject: {current_project.name}\n\nUse 'stop_game' to close the game."
                )]
            else:
                return [TextContent(type="text", text=f"❌ Failed to run game: {message}")]
        
        elif name == "stop_game":
            if not current_project:
                return [TextContent(type="text", text="❌ No active project. Use 'open_project' first.")]
            
            success, message = await GodotCLI.stop_project(current_project)
            
            return [TextContent(
                type="text",
                text=f"{'✅' if success else '❌'} {message}"
            )]
        
        elif name == "export_game":
            if not current_project:
                return [TextContent(type="text", text="❌ No active project. Use 'open_project' first.")]
            
            preset = arguments["preset"]
            output_path = Path(arguments["output_path"])
            
            success, message = await GodotCLI.export_project(current_project, preset, output_path)
            
            return [TextContent(type="text", text=f"{'✅' if success else '❌'} {message}")]
        
        elif name == "list_asset_library":
            if not ASSET_LIBRARY_PATH.exists():
                return [TextContent(
                    type="text",
                    text=f"❌ Asset library not found at {ASSET_LIBRARY_PATH}"
                )]
            
            filter_ext = arguments.get("filter", "").lower()
            assets = []
            
            for file in ASSET_LIBRARY_PATH.rglob("*"):
                if file.is_file():
                    if not filter_ext or file.suffix.lower() == f".{filter_ext}":
                        rel_path = file.relative_to(ASSET_LIBRARY_PATH)
                        assets.append({
                            "path": str(rel_path),
                            "size": file.stat().st_size,
                            "type": file.suffix
                        })
            
            assets_text = "\n".join([f"- {a['path']} ({a['size']} bytes, {a['type']})" for a in assets[:50]])
            
            return [TextContent(
                type="text",
                text=f"📦 Asset Library ({len(assets)} total assets)\n\n{assets_text}\n\n{'... (showing first 50)' if len(assets) > 50 else ''}\n\nUse 'import_asset' to copy these into your project."
            )]
        
        else:
            return [TextContent(type="text", text=f"❌ Unknown tool: {name}")]
    
    except Exception as e:
        logger.error(f"Error in tool {name}: {e}")
        return [TextContent(type="text", text=f"❌ Error: {str(e)}")]


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        logger.info("Godot MCP Server started")
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
