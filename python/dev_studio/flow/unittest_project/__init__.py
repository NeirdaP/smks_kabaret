
from collections import OrderedDict

from kabaret.flow2 import (
    values,
    Object, Map, Action, ConnectAction,
    ChoiceValueSetAction, ChoiceValueSelectAction,
    Child, Parent, Computed, Connection,
    Param, IntParam, BoolParam, HashParam
)

from .icon_browser import IconBrowserGroup

class UnittestProject(Object):

    icons = Child(IconBrowserGroup)

    sorry = Param('Tests not yet implemented, but you can enjoy icon browsing ^.^').ui(editable=False)
