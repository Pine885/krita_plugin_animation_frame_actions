# Layer Opacity Control v2.5.0

Krita Python plugin. Active-layer opacity +/- configurable percent.

## Install
1. Tools > Scripts > Import Python Plugin from File... -> `layer_opacity_control.zip`
2. Restart Krita
3. Settings > Configure Krita > Python Plugin Manager -> enable `Layer Opacity Control`
4. Restart Krita
5. Settings > Configure Krita > Keyboard Shortcuts -> search `Layer Opacity Control` -> assign keys

## Actions
| Action | Effect |
|---|---|
| Increase Layer Opacity | `+increment` |
| Decrease Layer Opacity | `-increment` |
| Configure Opacity Increment | dialog: increment + `all_selected_layers` |

## Config
- Path: `<AppDataLocation>/layer_opacity_control/config.json`

| Key | Type | Range/Values | Default |
|---|---|---|---|
| `increment_percent` | int | `1..100` | `5` |
| `all_selected_layers` | bool | `true`/`false` | `false` |

- Legacy `increment` (1..255) -> `increment_percent` on first read.
- Removed hold-jump keys (`hold_jump_enabled`, `hold_jump_ms`) are dropped on next save.
- Invalid root/value types -> defaults.

## Behavior
| Item | Value |
|---|---|
| Krita versions | Krita 5.x (PyQt5) and Krita 6.x (PyQt6) |
| Opacity clamp | `0..100%` |
| Percent snap | whole percent before delta |
| Locked layers | skipped |
| Multi-layer | `all_selected_layers=true` applies to every selected layer; otherwise the active layer |
| Repaint | canvas updates after each change |
| No active layer / error | floating message |

## Troubleshooting
| Symptom | Fix |
|---|---|
| Actions missing | enable plugin, restart Krita |
| Shortcut does nothing | action file not installed, restart Krita |
| No active layer | select layer |
| Locked layer | unlock |
| Group layer no effect | check the group's pass-through and blend settings |
