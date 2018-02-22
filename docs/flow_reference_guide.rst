====================
Flow Reference Guide
====================

.. automodule:: kabaret.flow2

Exceptions
==========

.. autoexception:: kabaret.flow2.MissingChildError
	:members:

.. autoexception:: kabaret.flow2.MissingRelationError
	:members:

.. autoexception:: kabaret.flow2.RefSourceTypeError
	:members:

.. autoexception:: kabaret.flow2.RefSourceError
	:members:


Object
======

.. autoclass:: kabaret.flow2.Object
	:members:

.. autoclass:: kabaret.flow2.SessionObject
	:members:

.. autoclass:: kabaret.flow2.ThumbnailInfo
	:members:

Relations
=========

.. autoclass:: kabaret.flow2.object._Relation
	:members: editor, ui
	:undoc-members:

.. autoclass:: kabaret.flow2.Child
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.Parent
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.Param
	:members:
	:undoc-members:

.. autofunction:: kabaret.flow2.Separator
.. autofunction:: kabaret.flow2.Label

.. autoclass:: kabaret.flow2.SessionParam
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.IntParam
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.BoolParam
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.FloatParam
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.StringParam
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.DictParam
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.OrderedStringSetParam
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.HashParam
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.Computed
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.Connection
	:members:
	:undoc-members:


Values
======

.. autoclass:: kabaret.flow2.values.Value
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.SessionValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.IntValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.BoolValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.FloatValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.StringValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.DictValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.OrderedStringSetValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.HashValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.ComputedValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.ChoiceValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.MultiChoiceValue
	:members:
	:undoc-members:

.. autoclass:: kabaret.flow2.values.Ref
	:members:
	:undoc-members:


Actions
=======

.. autoclass:: kabaret.flow2.Action
	:members:

.. autoclass:: kabaret.flow2.ConnectAction
	:members:

.. autoclass:: kabaret.flow2.ChoiceValueSetAction
	:members:

.. autoclass:: kabaret.flow2.ChoiceValueSelectAction
	:members:

Maps
====

.. autoclass:: kabaret.flow2.Map
	:members:
	:inherited-members: DynamicMap

.. autoclass:: kabaret.flow2.DynamicMap
	:members:

