
from collections import OrderedDict

from kabaret.flow2 import (
    values,
    Object, Map, Action, ConnectAction,
    ChoiceValueSetAction, ChoiceValueSelectAction,
    Child, Parent, Computed, Connection,
    Param, IntParam, BoolParam, HashParam
)



class UnittestProject(Object):

    sorry = Param('Not yet implemented').ui(editable=False)
    