# Changelog

All notable changes to the Godot MCP Server will be documented in this file.

## [1.0.0] - 2025-10-16

### Added
- Initial release of Godot MCP Server
- Project management tools (create, open, get structure)
- Scene management (create scenes, add nodes)
- Script management (create scripts, attach to nodes)
- Asset management (import assets, list asset library)
- Game control (run, stop, export)
- Integration with godot-image-gen MCP
- Comprehensive documentation and examples
- Support for Godot 4.x
- Python 3.9+ compatibility

### Features
- **12 MCP Tools** for complete Godot control
- **Hybrid approach** combining file manipulation and CLI calls
- **Scene parsing** for .tscn files
- **GDScript generation** for .gd files
- **Asset library integration** with godot-assets directory
- **Process management** for running games
- **Rich error messages** and user feedback

### Documentation
- README.md with installation and usage
- examples.md with 10 complete game examples
- QUICK_REFERENCE.md for node types and patterns
- setup.sh for easy installation
- claude_desktop_config_example.json

### Supported Operations
- Create Godot projects with folder structure
- Create and modify .tscn scene files
- Create and attach .gd script files
- Add nodes with custom properties
- Import external assets
- Run and stop Godot games
- Export games for different platforms
- List and search asset library

### Node Support
- 2D nodes (Sprite2D, CharacterBody2D, Area2D, etc.)
- 3D nodes (Node3D and derivatives)
- UI nodes (Control, Label, Button, etc.)
- Audio nodes (AudioStreamPlayer)
- Utility nodes (Timer, Path2D, etc.)

## [Upcoming]

### Planned Features
- Hot reload support
- Scene template system
- Advanced node property editing
- Visual debugging integration
- Plugin management
- Automated testing support
- Scene merging tools
- Git integration for scenes
- Performance profiling
- Asset optimization tools

### Potential Improvements
- Better .tscn parsing (handle complex scenes)
- Support for .tres resource files
- GDScript validation
- Autocomplete suggestions
- Scene preview generation
- Dependency tracking
- Batch operations
- Custom export templates

---

## Version History

- **1.0.0** (2025-10-16) - Initial release
