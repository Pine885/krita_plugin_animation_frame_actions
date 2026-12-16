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

* **Create Duplicate Frame:** Copies the current frame to the next frame and moves the playhead there.
  * **On a keyframe with an empty or held next frame:** **Copy Keyframes**, step forward, **Paste Keyframes**.
  * **On a keyframe with a keyframe next:** **Copy Keyframes**, **Insert Keyframe Right**, **Paste Keyframes**. Later keyframes shift right.
  * **On a hold:** **Create Duplicate Frame** splits the hold into its own keyframe without moving the playhead.
  * **On the last frame:** Extends the clip by one frame and pastes there. With **Loop to start at copy/duplicate** enabled, pastes onto the first frame instead.
* **Create Linked Duplicate Frame:** Same as **Create Duplicate Frame**, but uses **Clone Keyframes** so the new frame stays linked to the source drawing.
* **Create Blank Frame:** Adds a blank frame and moves the playhead there.
  * **On a keyframe:** **Insert Keyframe Right** adds a blank after it and shifts later keyframes right.
  * **On a hold:** **Create Blank Frame** puts a blank at the current frame.
  * **At the clip end:** Extends the clip by one frame.
* **Insert Hold Frame:** Adds a hold frame after the current frame and moves the playhead onto it.
  * **Inside the clip:** **Insert Hold Frame** shifts later keyframes right.
  * **At the clip end:** Extends the clip by one frame first, then moves onto the new frame.
* **Remove Frame:** Removes the current frame.
  * **On a linked clone:** **Make Unique** makes it an independent keyframe.
  * **On a keyframe:** **Remove Keyframe** removes it; the previous drawing holds through it.
  * **On a hold:** **Remove Frame and Pull** removes the hold and pulls later keyframes left. With **Clip End: -1** enabled, also shortens the clip by one frame.
  * **On a hold at the clip end:** With **Clip End: -1** enabled, **Set End Time** shortens the clip by one frame.
  * **On the first keyframe:** **Remove Keyframe** leaves a blank first frame. Pressing again on that blank uses **Remove Frame and Pull** to pull later keyframes left.
* **Move Frame Forward / Move Frame Backward:** Moves the current keyframe one frame in that direction with **Mirror Frames**, keeping the moved keyframe active.
  * **Destination has a keyframe:** The two keyframes swap.
  * **Destination is empty:** The keyframe moves there; the source becomes a hold of the moved drawing, or stays blank before the first keyframe.
  * **At the clip edges:** With **Loop move at clip ends** enabled, moves wrap to the other end. With it off, edge moves do nothing.
* **Frame Action Settings:** Opens the settings dialog.

## Settings

Found under **Tools > Scripts > Frame Action Settings**.

* **Clip End: -1** *(off by default)*: Shortens the document clip by one frame when **Remove Frame** pulls frames left or removes a hold at the clip end.
* **Loop to start at copy/duplicate** *(off by default)*: At the clip end, **Create Duplicate Frame** wraps to the first frame instead of extending the clip.
* **Loop move at clip ends** *(on by default)*: At the clip edges, **Move Frame Forward** and **Move Frame Backward** wrap to the other end.

## Notes

* Works on paint layers with one frame column selected on one layer. Actions do nothing when multiple frames or layers are selected.
* On a static paint layer, **Create Duplicate Frame**, **Create Linked Duplicate Frame**, **Create Blank Frame**, and **Insert Hold Frame** convert it to an animated layer first while keeping its drawing. This conversion cannot be undone; duplicate the layer or reopen an earlier saved version to get a static layer back.
* Duplicating or cloning replaces the system clipboard.
* Undo with **Ctrl+Z** works for these actions, including clip range changes.
* Krita can add a redundant **Update Animation Settings** undo entry when the clip range changes, which may crash the **Undo History** docker. This plugin suppresses it for its own actions, but other scripts or manual timeline edits can still trigger it; use **Ctrl+Z** instead of **Undo History** if it happens.
