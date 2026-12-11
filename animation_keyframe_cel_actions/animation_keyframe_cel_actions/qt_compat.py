try:
    from PyQt5.QtCore import (
        QCoreApplication, QEvent, QItemSelection, QItemSelectionModel,
        QMetaObject, QStandardPaths)
    from PyQt5.QtWidgets import (
        QApplication, QCheckBox, QDialog, QDialogButtonBox, QLabel,
        QTableView, QVBoxLayout)
except ImportError:
    from PyQt6.QtCore import (
        QCoreApplication, QEvent, QItemSelection, QItemSelectionModel,
        QMetaObject, QStandardPaths)
    from PyQt6.QtWidgets import (
        QApplication, QCheckBox, QDialog, QDialogButtonBox, QLabel,
        QTableView, QVBoxLayout)


def _enum(owner, scope, name):
    try:
        return getattr(getattr(owner, scope), name)
    except AttributeError:
        return getattr(owner, name)


APP_DATA_LOCATION = _enum(
    QStandardPaths, "StandardLocation", "AppDataLocation")

_META_CALL = _enum(QEvent, "Type", "MetaCall")
META_CALL = getattr(_META_CALL, "value", _META_CALL)

CLEAR_AND_SELECT = _enum(
    QItemSelectionModel, "SelectionFlag", "ClearAndSelect")

DIALOG_BUTTONS = (
    _enum(QDialogButtonBox, "StandardButton", "Ok")
    | _enum(QDialogButtonBox, "StandardButton", "Cancel"))

__all__ = [
    "APP_DATA_LOCATION",
    "CLEAR_AND_SELECT",
    "DIALOG_BUTTONS",
    "META_CALL",
    "QApplication",
    "QCheckBox",
    "QCoreApplication",
    "QDialog",
    "QDialogButtonBox",
    "QItemSelection",
    "QItemSelectionModel",
    "QLabel",
    "QMetaObject",
    "QStandardPaths",
    "QTableView",
    "QVBoxLayout",
]
