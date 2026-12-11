from .qt_compat import (
    DIALOG_BUTTONS, QCheckBox, QDialog, QDialogButtonBox, QLabel, QVBoxLayout)

TITLE = "Animation Keyframe Cel Actions"
HINT = "Choose how the cel actions treat the clip end."

SHRINK_LABEL = "Clip End: -1"
LOOP_LABEL = "Loop to start at copy/duplicate"


class SettingsDialog(QDialog):

    def __init__(self, options, parent=None):
        super().__init__(parent)
        self.setWindowTitle(TITLE)

        self._shrink = QCheckBox(SHRINK_LABEL)
        self._shrink.setChecked(bool(options.get("shrink_clip", True)))
        self._loop = QCheckBox(LOOP_LABEL)
        self._loop.setChecked(bool(options.get("loop_duplicate", False)))

        buttons = QDialogButtonBox(DIALOG_BUTTONS)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(HINT))
        layout.addWidget(self._shrink)
        layout.addWidget(self._loop)
        layout.addWidget(buttons)

    def values(self):
        return {
            "shrink_clip": self._shrink.isChecked(),
            "loop_duplicate": self._loop.isChecked(),
        }
