from .qt_compat import (
    DIALOG_BUTTONS, QCheckBox, QDialog, QDialogButtonBox, QLabel, QVBoxLayout)

TITLE = "Animation Frame Actions"
HINT = "Choose how the frame actions behave."

LOOP_LABEL = "Loop to start at copy/duplicate"
MOVE_LOOP_LABEL = "Loop move at clip ends"
GUARD_LABEL = "Avoid redundant Update Animation Settings entries"


class SettingsDialog(QDialog):

    def __init__(self, options, parent=None):
        super().__init__(parent)
        self.setWindowTitle(TITLE)

        self._loop = QCheckBox(LOOP_LABEL)
        self._loop.setChecked(bool(options.get("loop_duplicate", False)))
        self._move_loop = QCheckBox(MOVE_LOOP_LABEL)
        self._move_loop.setChecked(bool(options.get("loop_move", True)))
        self._guard = QCheckBox(GUARD_LABEL)
        self._guard.setChecked(bool(options.get("timeline_guard", False)))

        buttons = QDialogButtonBox(DIALOG_BUTTONS)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(HINT))
        layout.addWidget(self._loop)
        layout.addWidget(self._move_loop)
        layout.addWidget(self._guard)
        layout.addWidget(buttons)

    def values(self):
        return {
            "loop_duplicate": self._loop.isChecked(),
            "loop_move": self._move_loop.isChecked(),
            "timeline_guard": self._guard.isChecked(),
        }
