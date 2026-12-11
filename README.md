# Animation Keyframe Cel Actions

Krita actions for duplicating, cloning, creating, deleting, and moving animation cels, plus a settings dialog for clip-end behavior. Compatible with Krita 5 and Krita 6.

## Install

1. Download `animation_keyframe_cel_actions.zip`.
2. In Krita, open **Tools > Scripts > Import Python Plugin from File...** and select the zip.
3. Restart Krita, then enable **Animation Keyframe Cel Actions** under **Settings > Configure Krita > Python Plugin Manager** if needed.

All seven actions appear under **Tools > Scripts** (with no default shortcuts). To bind keys, open **Settings > Configure Krita > Keyboard Shortcuts** and search for the action name.

## Actions

The plugin drives Krita's built-in timeline actions, so it works even when the **Animation Timeline** docker is closed (as long as Krita's animation docker plugin is enabled). Place the playhead on the target frame before running an action.

- **Duplicate Cel**: Copies the selected cel, steps one frame forward, and pastes it. If the next frame already has a cel, a blank frame is inserted first and later frames shift right. On a held frame, it splits the hold on the current frame instead of advancing.
- **Duplicate Linked Cel**: Same as **Duplicate Cel**, but pastes a linked clone sharing the source drawing (on a held frame, it clones the held drawing onto the current frame).
- **New Cel**: On a cel, inserts a hold frame and moves forward (or extends the clip by one frame and steps forward on the clip's last frame). On a held frame, creates a blank frame on the current frame.
- **Delete Cel**: Removes the selected cel so the previous cel holds through it (or pulls later frames left if it is on the clip's first frame). On a held frame, removes that frame and pulls later frames left—or shortens the clip by one frame on the clip's last frame. Does nothing on blank frames before the first cel.
- **Move Cel Forward / Move Cel Backward**: Moves the cel one frame in that direction, swapping if the destination already has a cel, and leaves the moved cel selected. Requires a keyframe on the current frame and stays within the clip bounds without wrapping.
- **Cel Action Settings**: Opens the options dialog below.

## Settings

Accessible via **Tools > Scripts > Cel Action Settings** and stored per user in `<AppDataLocation>/animation_keyframe_cel_actions/config.json` (reloaded on every action run):

- **Clip End: -1** (`shrink_clip`, default **on**): Shortens the clip by one frame when **Delete Cel** removes a hold on the last frame, or when **Move Cel Backward** leaves the last frame empty. Turning it off leaves the clip end untouched (deleting a hold on the last frame then does nothing).
- **Loop to start at copy/duplicate** (`loop_duplicate`, default **off**): When **Duplicate Cel** runs on the clip's last frame, extends the clip by one frame by default. When enabled, wraps to the clip's first frame and replaces the cel there instead.

## Good to Know

- **Layer & selection scope**: Only paint-layer raster cels are supported. Move actions stop if more than one layer is selected; duplicate, new-cel, and delete work best with a single selected cel on one layer.
- **Clipboard & linked clones**: **Duplicate Cel** and **Duplicate Linked Cel** place a Krita frame payload on the system clipboard, replacing other clipboard contents. Because Krita's Python API does not expose keyframe link state, **Delete Cel** cannot detect or unlink clones—deleting one removes only that frame while shared frames keep their content.
- **Undo steps**: Moves run as a single **Mirror Frames** undo step (plus **Update Animation Settings** if the clip shortens). Pasting is one undo step (two when a frame is inserted first), and clip-range changes record as **Update Animation Settings** without moving the playhead or waiting on image jobs.
