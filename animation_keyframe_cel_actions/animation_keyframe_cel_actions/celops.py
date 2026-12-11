COPY_FRAMES = "copy_frames"
COPY_FRAMES_AS_CLONES = "copy_frames_as_clones"
PASTE_FRAMES = "paste_frames"
MIRROR_FRAMES = "mirror_frames"
INSERT_KEYFRAME_RIGHT = "insert_keyframe_right"
REMOVE_FRAMES = "remove_frames"
REMOVE_FRAMES_AND_PULL = "remove_frames_and_pull"
SET_END_TIME = "set_end_time"
ADD_BLANK_FRAME = "add_blank_frame"
ADD_DUPLICATE_FRAME = "add_duplicate_frame"
INSERT_HOLD_FRAME = "insert_hold_frame"


def copy_action_id(linked):
    return COPY_FRAMES_AS_CLONES if linked else COPY_FRAMES


def _usable(action):
    return action is not None and action.isEnabled()


def _settle(settle):
    if settle is not None:
        settle()


def _trigger(lookup, action_id, settle=None):
    action = lookup(action_id)
    if not _usable(action):
        return False
    action.trigger()
    _settle(settle)
    return True


def _reach(step, seek, settle):
    seek(step)
    _settle(settle)


def duplicate_cel(linked, lookup, frame_state=None, settle=None,
                  loop=False, grow=None, seek=None, cel_kind=None):
    kind = cel_kind() if cel_kind is not None else None
    if kind in ("hold", "hold_end"):
        if linked:
            return _clone_hold(lookup, frame_state, seek, settle)
        return _trigger(lookup, ADD_DUPLICATE_FRAME, settle)
    if frame_state is not None and frame_state(0) is None:
        return False
    at_clip_end = frame_state is not None and frame_state(1) is None
    extending = at_clip_end and not loop

    if extending and (grow is None or seek is None):
        return False

    occupied = (
        not at_clip_end and frame_state is not None and frame_state(1) is True)

    copy_action = lookup(copy_action_id(linked))
    paste_action = lookup(PASTE_FRAMES)
    insert_action = lookup(INSERT_KEYFRAME_RIGHT)

    if not _usable(copy_action) or not _usable(paste_action):
        return False
    if occupied and not _usable(insert_action):
        return False
    if not occupied and not extending and seek is None:
        return False

    copy_action.trigger()

    if extending:
        grow()
        _reach(1, seek, settle)
    elif occupied:
        insert_action.trigger()
        _settle(settle)
    else:
        _reach(1, seek, settle)

    paste_action.trigger()
    _settle(settle)
    return True


def _hold_source(frame_state):
    step = -1
    while True:
        state = frame_state(step)
        if state is None:
            return None
        if state:
            return step
        step -= 1


def _clone_hold(lookup, frame_state, seek, settle):
    if frame_state is None or seek is None:
        return False
    source = _hold_source(frame_state)
    if source is None:
        return False
    copy_action = lookup(COPY_FRAMES_AS_CLONES)
    paste_action = lookup(PASTE_FRAMES)
    if not _usable(copy_action) or not _usable(paste_action):
        return False
    seek(source)
    _settle(settle)
    copy_action.trigger()
    seek(-source)
    _settle(settle)
    paste_action.trigger()
    _settle(settle)
    return True


def new_cel(lookup, cel_kind, settle=None, seek=None, frame_state=None,
            grow=None):
    kind = cel_kind()
    if kind not in ("frame", "frame_start", "hold", "hold_end"):
        return False
    if kind in ("frame", "frame_start"):
        if seek is None:
            return False
        if frame_state is not None and frame_state(1) is None:
            if grow is None:
                return False
            grow()
        elif not _trigger(lookup, INSERT_HOLD_FRAME, settle):
            return False
        seek(1)
        _settle(settle)
        return True
    return _trigger(lookup, ADD_BLANK_FRAME, settle)


def delete_cel(lookup, cel_kind, settle=None, shrink=True, reduce_clip=None,
               seek=None):
    kind = cel_kind()
    if kind == "hold_end":
        if not shrink or seek is None:
            return False
        if not _usable(lookup(SET_END_TIME)):
            return False
        seek(-1)
        _settle(settle)
        return shrink_clip(lookup, settle)
    if kind == "frame":
        return _trigger(lookup, REMOVE_FRAMES, settle)
    if kind in ("hold", "frame_start"):
        pulled = _trigger(lookup, REMOVE_FRAMES_AND_PULL, settle)
        if pulled and shrink and reduce_clip is not None:
            reduce_clip()
        return pulled
    return False


def shrink_clip(lookup, settle=None):
    return _trigger(lookup, SET_END_TIME, settle)


def move_cel(direction, mirror, frame_state, settle=None, adjust_clip=None):
    if direction == 0 or mirror is None:
        return False

    if frame_state(0) is not True:
        return False

    if frame_state(direction) is None:
        return False

    at_clip_end = frame_state(1) is None

    if not mirror(direction):
        return False

    _settle(settle)

    if adjust_clip is not None:
        adjust_clip(direction, at_clip_end, frame_state(1) is False)

    return True
