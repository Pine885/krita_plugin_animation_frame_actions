import filecmp
import os
import shutil

from . import celconfig
from .celops import delete_cel, duplicate_cel, move_cel, new_cel
from .qt_compat import APP_DATA_LOCATION, QApplication, QStandardPaths
from .settingsdialog import SettingsDialog

DUPLICATE_CEL_ID = "animation_keyframe_cel_actions_duplicate_cel"
DUPLICATE_LINKED_CEL_ID = "animation_keyframe_cel_actions_duplicate_linked_cel"
DELETE_CEL_ID = "animation_keyframe_cel_actions_delete_cel"
MOVE_CEL_FORWARD_ID = "animation_keyframe_cel_actions_move_cel_forward"
MOVE_CEL_BACKWARD_ID = "animation_keyframe_cel_actions_move_cel_backward"
NEW_CEL_ID = "animation_keyframe_cel_actions_new_cel"
SETTINGS_CEL_ID = "animation_keyframe_cel_actions_settings"
CATEGORY = "tools/scripts"

ACTION_SPECS = (
    (DUPLICATE_CEL_ID, "Duplicate Cel",
     "Copy the selected cel to the next frame"),
    (DUPLICATE_LINKED_CEL_ID, "Duplicate Linked Cel",
     "Clone the selected cel to the next frame"),
    (NEW_CEL_ID, "New Cel",
     "Insert a hold frame and move forward, or make a blank frame on a hold"),
    (DELETE_CEL_ID, "Delete Cel",
     "Remove the selected cel, or pull the held frame"),
    (MOVE_CEL_FORWARD_ID, "Move Cel Forward",
     "Swap the selected cel with the next frame"),
    (MOVE_CEL_BACKWARD_ID, "Move Cel Backward",
     "Swap the selected cel with the previous frame"),
    (SETTINGS_CEL_ID, "Cel Action Settings",
     "Choose how the cel actions treat the clip end"),
)

ACTION_FILES = tuple(action_id + ".action" for action_id, _, _ in ACTION_SPECS)


def install_action_files(plugin_dir=None):
    try:
        actions_dir = os.path.join(
            QStandardPaths.writableLocation(APP_DATA_LOCATION), "actions")
        os.makedirs(actions_dir, exist_ok=True)
        source_dir = plugin_dir or os.path.dirname(__file__)
        for name in ACTION_FILES:
            src = os.path.join(source_dir, name)
            dst = os.path.join(actions_dir, name)
            if not os.path.exists(src):
                continue
            if not os.path.exists(dst) or not filecmp.cmp(src, dst, shallow=False):
                shutil.copyfile(src, dst)
    except Exception:
        pass


def create_actions(window, lookup, frame_state, cel_kind, settle, seek=None,
                   mirror=None, clip_end=None, fix_clip=None, clip_to=None):
    handlers = {
        DUPLICATE_CEL_ID: lambda: run_duplicate(
            False, lookup, frame_state, settle, clip_end, clip_to, seek,
            cel_kind),
        DUPLICATE_LINKED_CEL_ID: lambda: run_duplicate(
            True, lookup, frame_state, settle, clip_end, clip_to, seek,
            cel_kind),
        NEW_CEL_ID: lambda: run_new_cel(
            lookup, frame_state, cel_kind, settle, seek, clip_end, clip_to),
        DELETE_CEL_ID: lambda: run_delete(
            lookup, cel_kind, settle, clip_end, clip_to, seek),
        MOVE_CEL_FORWARD_ID: lambda: run_move(
            1, mirror, frame_state, settle, clip_end, fix_clip),
        MOVE_CEL_BACKWARD_ID: lambda: run_move(
            -1, mirror, frame_state, settle, clip_end, fix_clip),
        SETTINGS_CEL_ID: open_settings,
    }
    for action_id, text, tooltip in ACTION_SPECS:
        action = window.createAction(action_id, text, CATEGORY)
        action.setToolTip(tooltip)
        action.triggered.connect(handlers[action_id])


def open_settings():
    options = celconfig.load()
    dialog = SettingsDialog(options, QApplication.activeWindow())
    if dialog.exec():
        celconfig.save(dialog.values())


def run_duplicate(linked, lookup, frame_state, settle,
                  clip_end=None, clip_to=None, seek=None, cel_kind=None):
    if settle is not None:
        settle()
    options = celconfig.load()
    grow = None
    if (not options["loop_duplicate"] and clip_end is not None
            and clip_to is not None):
        end_before = clip_end()
        if end_before is not None:
            grow = lambda: clip_to(end_before + 1)
    return duplicate_cel(
        linked, lookup, frame_state, settle,
        options["loop_duplicate"], grow, seek, cel_kind)


def run_new_cel(lookup, frame_state, cel_kind, settle, seek=None,
                clip_end=None, clip_to=None):
    if settle is not None:
        settle()
    grow = None
    if clip_end is not None and clip_to is not None:
        end_before = clip_end()
        if end_before is not None:
            grow = lambda: clip_to(end_before + 1)
    return new_cel(lookup, cel_kind, settle, seek, frame_state, grow)


def run_move(direction, mirror, frame_state, settle,
             clip_end=None, fix_clip=None):
    if settle is not None:
        settle()
    options = celconfig.load()
    end_before = None
    if options["shrink_clip"] and clip_end is not None and fix_clip is not None:
        end_before = clip_end()
    adjust = None
    if end_before is not None:
        adjust = lambda move_direction, at_end, vacated: fix_clip(
            move_direction, at_end, vacated, end_before)
    return move_cel(direction, mirror, frame_state, settle, adjust)


def run_delete(lookup, cel_kind, settle, clip_end=None, clip_to=None,
               seek=None):
    if settle is not None:
        settle()
    options = celconfig.load()
    reduce_clip = None
    if options["shrink_clip"] and clip_end is not None and clip_to is not None:
        end_before = clip_end()
        if end_before is not None:
            reduce_clip = lambda: clip_to(end_before - 1)
    return delete_cel(
        lookup, cel_kind, settle, options["shrink_clip"], reduce_clip, seek)
