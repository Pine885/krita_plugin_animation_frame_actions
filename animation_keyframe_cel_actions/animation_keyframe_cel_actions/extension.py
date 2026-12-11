import os
import krita

from .actions import create_actions, install_action_files
from .celops import MIRROR_FRAMES
from .qt_compat import (
    CLEAR_AND_SELECT, META_CALL, QCoreApplication, QItemSelection,
    QMetaObject, QTableView)


def _target():
    document = krita.Krita.instance().activeDocument()
    node = document.activeNode() if document is not None else None
    if node is None or node.type() != "paintlayer":
        return None
    window = krita.Krita.instance().activeWindow()
    view = window.activeView() if window is not None else None
    if view is not None and len(view.selectedNodes()) > 1:
        return None
    return document, node


def _frame_state(offset):
    try:
        target = _target()
        if target is None:
            return None
        document, node = target
        time = document.currentTime() + offset
        start = document.playBackStartTime()
        end = document.playBackEndTime()
        if time < start or time > end:
            return None
        return bool(node.hasKeyframeAtTime(time))
    except Exception:
        return None


def _cel_kind():
    try:
        target = _target()
        if target is None:
            return None
        document, node = target
        time = document.currentTime()
        start = document.playBackStartTime()
        end = document.playBackEndTime()
        if time < start or time > end:
            return None
        if node.hasKeyframeAtTime(time):
            return "frame_start" if time == start else "frame"
        for earlier in range(time - 1, start - 1, -1):
            if node.hasKeyframeAtTime(earlier):
                return "hold_end" if time == end else "hold"
        return "blank"
    except Exception:
        return None


def _clip_end():
    try:
        document = krita.Krita.instance().activeDocument()
        return None if document is None else document.playBackEndTime()
    except Exception:
        return None


def _clip_to(target):
    try:
        document = krita.Krita.instance().activeDocument()
        if document is None:
            return
        if target < document.playBackStartTime():
            return
        document.setFullClipRangeEndTime(target)
    except Exception:
        pass


def _fix_move_clip(direction, at_clip_end, vacated, end_before):
    try:
        if direction < 0 and at_clip_end and vacated:
            _clip_to(end_before - 1)
    except Exception:
        pass


def _seek(offset):
    try:
        document = krita.Krita.instance().activeDocument()
        if document is not None:
            document.setCurrentTime(document.currentTime() + offset)
    except Exception:
        pass


def _settle_jobs():
    try:
        document = krita.Krita.instance().activeDocument()
        if document is not None:
            document.waitForDone()
    except Exception:
        pass
    try:
        QCoreApplication.sendPostedEvents(None, META_CALL)
    except Exception:
        pass


def _timeline():
    window = krita.Krita.instance().activeWindow()
    if window is None:
        return None
    for view in window.qwindow().findChildren(QTableView):
        model = view.model()
        if model is None:
            continue
        if "KisAnimTimelineFramesModel" not in model.metaObject().className():
            continue
        for row in range(model.rowCount()):
            if model.index(row, 0).data(368):
                return view, model, row
    return None


def _mirror_move(direction):
    try:
        document = krita.Krita.instance().activeDocument()
        if document is None:
            return False
        action = krita.Krita.instance().action(MIRROR_FRAMES)
        if action is None:
            return False
        found = _timeline()
        if found is None:
            return False
        view, model, row = found
        source = document.currentTime()
        target = source + direction
        source_index = model.index(row, source)
        target_index = model.index(row, target)
        if not source_index.isValid() or not target_index.isValid():
            return False
        selection = view.selectionModel()
        selection.select(
            QItemSelection(source_index, target_index), CLEAR_AND_SELECT)
        QMetaObject.invokeMethod(view, "slotUpdateFrameActions")
        if not action.isEnabled():
            selection.setCurrentIndex(source_index, CLEAR_AND_SELECT)
            return False
        action.trigger()
        _settle_jobs()
        node = document.activeNode()
        if node is None or not node.hasKeyframeAtTime(target):
            selection.setCurrentIndex(source_index, CLEAR_AND_SELECT)
            return False
        selection.setCurrentIndex(target_index, CLEAR_AND_SELECT)
        document.setCurrentTime(target)
        _settle_jobs()
        return True
    except Exception:
        return False


class AnimationKeyframeCelActionsExtension(krita.Extension):

    def __init__(self, parent):
        super().__init__(parent)

    def setup(self):
        install_action_files(os.path.dirname(__file__))

    def createActions(self, window):
        create_actions(
            window, krita.Krita.instance().action, _frame_state, _cel_kind,
            _settle_jobs, _seek, _mirror_move, _clip_end, _fix_move_clip,
            _clip_to)
