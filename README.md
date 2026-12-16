# Animation Frame Actions

Krita actions for animation keyframes: duplicate or clone a keyframe, create a blank or hold frame, remove frames, mirror keyframes, and convert a static paint layer into an animated one. Includes settings for clip-end behavior.

* **Compatibility:** Krita 5.3+ and Krita 6.0+

## Install

1. Download `animation_frame_actions.zip`.
2. In Krita, go to **Tools > Scripts > Import Python Plugin from File...** and select the zip file.
3. Restart Krita, then enable **Animation Frame Actions** in **Settings > Configure Krita > Python Plugin Manager** if needed.

All actions appear under **Tools > Scripts** with no default shortcuts. Assign shortcuts in **Settings > Configure Krita > Keyboard Shortcuts**.

## Actions

Place the playhead on the target keyframe, hold frame, or blank frame before running an action.

* **Create Duplicate Frame:** Copies the current keyframe to the next frame and moves the playhead there. If the next frame already has a keyframe, later keyframes shift right. On a hold frame, converts the hold into a real keyframe without moving the playhead.
* **Create Linked Duplicate Frame:** Works like **Create Duplicate Frame**, but creates a cloned keyframe linked to the source drawing.
* **Create Blank Frame:**
  * **On a keyframe:** Inserts a blank keyframe after it and moves the playhead onto the new frame.
  * **On a hold frame:** Creates a blank keyframe at the current frame.
  * **Clip end:** Extends the clip range by one frame at the clip end.


* **Insert Hold Frame:** Inserts a hold frame after the current keyframe, moves the playhead onto it, and extends the clip range by one frame at the clip end.
* **Remove Frame:**
  * **On a keyframe:** Removes the keyframe so the previous keyframe holds through it.
  * **On a hold frame:** Removes that frame and pulls later keyframes left. If **Clip End: -1** is enabled, the document clip range also shortens by one frame.
  * **On the first keyframe of the clip:** First press removes the keyframe and leaves a blank first frame. A second press on that blank frame pulls later keyframes left and, with **Clip End: -1** enabled, shortens the clip range by one frame.
  * **On the last frame:** Shortens the clip range by one frame when **Clip End: -1** is enabled. Does nothing before the first frame when no later keyframe exists.
  * **On a cloned keyframe:** First press makes the clone unique; press again to remove the now-unique keyframe, and press once more to pull the resulting hold.


* **Move Frame Forward / Move Frame Backward:** Mirrors the current keyframe one frame in that direction and keeps the moved keyframe active. Requires a keyframe on the current frame, except that a hold frame on the last frame can move forward across the clip end when **Loop move at clip ends** is enabled.
  * **Destination has a keyframe:** The two keyframes swap.
  * **Destination is a hold frame or blank frame:** The keyframe moves there and the source frame shows the moved drawing as a hold. Before the first keyframe of the layer, the source is left blank.
  * **Clip edges:** With **Loop move at clip ends** enabled, **Move Frame Forward** on the last frame wraps to the first frame, and **Move Frame Backward** on the first frame wraps to the last frame. With it disabled, moves stop at the clip edges. A wrap involving a hold frame on the other edge turns that hold into a real keyframe first, so both edge frames end up with real keyframes: the first shows the old last drawing and the last shows the moved keyframe.


* **Frame Action Settings:** Opens the settings dialog.

## Settings

Found under **Tools > Scripts > Frame Action Settings** and saved to `<AppDataLocation>/animation_frame_actions/config.json`.

* **Clip End: -1** *(off by default)*: Shortens the document clip range by one frame when **Remove Frame** pulls later keyframes left (on a hold frame or the first keyframe of the clip) or removes a hold frame on the last frame. Other layers do not shift, so their last keyframe can fall outside the clip range. When off, clip length stays unchanged (removing a hold frame on the last frame does nothing). Move actions never change clip length.
* **Loop to start at copy/duplicate** *(off by default)*: Lets **Create Duplicate Frame** on the last frame wrap to the clip's first frame and overwrite what is there instead of extending the clip range.
* **Loop move at clip ends** *(on by default)*: Lets **Move Frame Forward** on the last frame wrap to the first frame and **Move Frame Backward** on the first frame wrap to the last frame. Two keyframes swap when both frames have one. Moving onto a hold frame or blank frame normally leaves the source as a hold of the moved drawing; at the first frame, the source is left blank. A wrapped move involving a hold frame is the exception: the hold becomes a real keyframe first and the two keyframes swap, keeping the old last drawing on the first frame and the moved keyframe as a real keyframe on the last frame. When off, edge moves do nothing.

## Notes

* **Selection & layer requirements:** Works on paint layers. Select a single frame column on one layer. Actions do nothing when multiple frames or multiple layers are selected on the timeline.
* **Static paint layer conversion:** On a static paint layer with no animation, **Create Duplicate Frame**, **Create Linked Duplicate Frame**, **Create Blank Frame**, and **Insert Hold Frame** first convert the layer into an animated one at the current frame while preserving its drawing: the original drawing becomes the first keyframe, and a later frame gets a copy. The layer must be visible and unlocked. Conversion is one-way—undoing the added keyframe or deleting all keyframes does not revert the layer to a static one. Duplicate the layer or reopen an earlier version of the document if you need a static paint layer again.
* **System clipboard:** Duplicating or cloning replaces whatever is currently on your system clipboard.
* **Krita frame clipboard behavior:** Krita's timeline frame clipboard references the source layer and frame column rather than a pixel snapshot. Moving the copied keyframe away from that column before pasting can make the paste do nothing or copy the new column contents, matching native **Copy Keyframes / Paste Keyframes**. Move actions do not touch the clipboard.
* **Cloned keyframe removal steps:** Removing a cloned keyframe takes multiple steps rather than a single press: the first **Remove Frame** makes it unique, the next removes the keyframe, and a further press pulls the hold. Making clones unique creates a separate **Make clones Unique** undo step.
* **Undo support:** Edits support **Ctrl+Z** undo, including clip-range changes when shortening or extending the clip range.
* **Known Krita bug:** Changing the clip range can add a redundant **Update Animation Settings** entry to the undo history. The entry has no visible effect, and stepping through it in the **Undo History** docker can crash Krita. This plugin suppresses those entries for its own actions, though scripts, other plugins, and manual frame-rate or clip-range edits in the timeline title bar remain affected. If you hit this, undo with **Ctrl+Z** instead of the **Undo History** docker until Krita fixes it.
