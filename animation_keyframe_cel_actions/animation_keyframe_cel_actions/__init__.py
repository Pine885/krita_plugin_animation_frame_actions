from krita import Krita
from .extension import AnimationKeyframeCelActionsExtension

Krita.instance().addExtension(AnimationKeyframeCelActionsExtension(Krita.instance()))
