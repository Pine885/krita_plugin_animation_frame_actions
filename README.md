# Animation Frame Actions

Krita actions for editing animation frames without leaving the canvas.

* **Compatibility:** Krita 5.3+ and Krita 6.0+

## Install

1. Download `animation_frame_actions.zip`.
2. In Krita, go to **Tools > Scripts > Import Python Plugin from File...** and select the zip file.
3. Restart Krita, then enable **Animation Frame Actions** in **Settings > Configure Krita > Python Plugin Manager** if needed.

All actions appear under **Tools > Scripts** with no default shortcuts. Assign shortcuts in **Settings > Configure Krita > Keyboard Shortcuts**.

## Actions

Place the playhead on the frame you want to change before running an action.

* **Create Duplicate Frame:** Copies the current frame to the next frame and moves the playhead there. Later keyframes shift right if needed. On a hold frame, turns it into its own keyframe.
* **Create Linked Duplicate Frame:** Same as **Create Duplicate Frame**, but the new frame stays linked to the original frame.
* **Create Blank Frame:** Adds a blank frame after the current keyframe (or at the current hold frame) and moves the playhead there. At the clip end, extends the clip by one frame.
* **Insert Hold Frame:** Adds a hold frame after the current frame and moves the playhead onto it. At the clip end, extends the clip by one frame.
* **Remove Frame:** Removes the current frame in stages: a linked clone first becomes an independent keyframe; pressing again removes the keyframe so the previous drawing holds through it; pressing again pulls the hold and later keyframes left. A regular keyframe skips the first step, and a hold skips the first two.
* **Move Frame Forward / Move Frame Backward:** Moves the current keyframe one frame in that direction. If the destination has a keyframe, the two swap; otherwise the source becomes a hold of the moved drawing.
* **Frame Action Settings:** Opens the settings dialog.

## Settings

Found under **Tools > Scripts > Frame Action Settings**.

* **Clip End: -1** *(off by default)*: Shortens the document clip by one frame when **Remove Frame** pulls frames left or removes the last hold frame.
* **Loop to start at copy/duplicate** *(off by default)*: At the clip end, **Create Duplicate Frame** wraps to the first frame instead of extending the clip.
* **Loop move at clip ends** *(on by default)*: At the clip edges, **Move Frame Forward** and **Move Frame Backward** wrap to the other end.

## Notes

* Works on paint layers with one frame column selected on one layer. Actions do nothing when multiple frames or layers are selected.
* On a static paint layer, **Create Duplicate Frame**, **Create Linked Duplicate Frame**, **Create Blank Frame**, and **Insert Hold Frame** convert it to an animated layer first while keeping its drawing. This conversion cannot be undone; duplicate the layer or reopen an earlier saved version to get a static layer back.
* Duplicating or cloning replaces the system clipboard.
* Undo with **Ctrl+Z** works for these actions, including clip range changes.
* Krita can add a redundant **Update Animation Settings** undo entry when the clip range changes, which may crash the **Undo History** docker. This plugin suppresses it for its own actions, but other scripts or manual timeline edits can still trigger it; use **Ctrl+Z** instead of **Undo History** if it happens.
