# Animation Frame Actions

Krita actions for editing animation frames without leaving the canvas.

* **Compatibility:** Krita 5.3+ and Krita 6.0+

## Install

1. Download `animation_frame_actions.zip`.
2. In Krita, go to **Tools > Scripts > Import Python Plugin from File...** and select the zip file.
3. Restart Krita, then enable **Animation Frame Actions** in **Settings > Configure Krita > Python Plugin Manager** if needed.

Assign shortcuts in **Settings > Configure Krita > Keyboard Shortcuts**.

## Actions

```mermaid
flowchart LR
    A[Start] --> B{Valid?}
    B -->|Yes| C[Run]
    B -->|No| D[Fix]
```


Place the playhead on the frame you want to change before running an action.
* **Create Duplicate Frame:** Copies the current frame to the next frame and moves the playhead there.
  * **On a keyframe with an empty or held next frame:** **Copy Keyframes**, step forward, **Paste Keyframes**.
  * **On a keyframe with a keyframe next:** **Insert Hold Frame**, step forward, **Create Duplicate Frame**.
  * **On a hold:** **Create Duplicate Frame**.
  * **On the last frame:** Extends the clip by one frame and pastes there. With **Loop to start at copy/duplicate** enabled, pastes onto the first frame instead.
    
* **Create Linked Duplicate Frame:** Same as **Create Duplicate Frame**, but the new frame is clone.
  * **On a keyframe with a keyframe next:** **Insert Hold Frame**, **Clone Keyframes**, step forward, **Paste Keyframes**.
    
* **Create Blank Frame:** Adds a blank frame and moves the playhead there.
  * **On a keyframe:** **Insert Keyframe Right** adds a blank after it and step forward.
  * **On a hold:** **Create Blank Frame** puts a blank at the current frame.
  * **At the clip end:** Extends the clip by one frame and step forward.
    
* **Insert Hold Frame:** Adds a hold frame after the current frame and moves the playhead onto it.
  * **Inside the clip:** **Insert Hold Frame** and step forward,
  * **At the clip end:** Extends the clip by one frame and step forward.
    
* **Remove Frame:** Removes the current frame.
  * **On a linked clone:** **Make Unique**.
  * **On a keyframe:** **Remove Keyframe** turning the keyframe into a hold frame.
  * **On a hold:** **Remove Frame and Pull**. With **Clip End: -1** enabled, also shortens the clip by one frame.
  * **On a hold at the clip end:** With **Clip End: -1** enabled, **Set End Time** shortens the clip by one frame.
  * **On the first keyframe:** **Remove Keyframe** leaves a blank first frame. Pressing again on that blank uses **Remove Frame and Pull**.
    
* **Move Frame Forward / Move Frame Backward:** Moves the current keyframe one frame in that direction with **Mirror Frames**, keeping the moved keyframe as playhead.
  * **Destination has a keyframe:** The two keyframes swap.
  * **Destination is empty:** The keyframe moves there.
  * **At the clip edges:** With **Loop move at clip ends** enabled, moves wrap to the other end. With it off, edge moves does nothing.

* **Frame Action Settings:** Opens the settings dialog.

## Settings

Found under **Tools > Scripts > Frame Action Settings**.

* **Clip End: -1** *(off by default)*: Shortens the document clip by one frame when **Remove Frame** pulls frames left or removes a hold at the clip end.
* **Loop to start at copy/duplicate** *(off by default)*: At the clip end, **Create Duplicate Frame** wraps to the first frame instead of extending the clip.
* **Loop move at clip ends** *(on by default)*: At the clip edges, **Move Frame Forward** and **Move Frame Backward** wrap to the other end.

## Notes

* Actions do nothing when multiple frames or layers are selected.
* On a static paint layer, **Create Duplicate Frame**, **Create Linked Duplicate Frame**, **Create Blank Frame**, and **Insert Hold Frame** convert it to an animated layer first while keeping its drawing. This conversion cannot be undone, this is just a native krita behavior.
* Duplicating or cloning can replace the system clipboard.
* Undo with **Ctrl+Z** works for these actions, excluding clip range changes.
* Krita can add a redundant **Update Animation Settings** undo entry when the clip range changes, which may crash the **Undo History** docker. This plugin suppresses it for its own actions, but other scripts or manual timeline edits can still trigger it; use **Ctrl+Z** instead of **Undo History** if it happens.
