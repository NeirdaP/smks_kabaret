
from warnings import warn

from .interface import Editor_Interface

from qtpy import QtWidgets, QtGui, QtCore

from ..event_filters import IgnoreMouseButton


class MultiChoiceValueEditor(QtWidgets.QWidget, Editor_Interface):
    '''
    This editor lets you choose several items in a choice list.

    Editor Type Names:
        multichoice
        multichoices    (deprecated)
        multi_choices   (deprecated)

    Options:
        sorted:     bool (False) - sorts the choices
        read_only:  bool (False) - Prevent editing
        enabled:    <=> not read_only
        tooltip:    the widget tooltip

    Deprecated options from previous kabaret versions:
        allow_add:  Use must use child actions to provide this fonctionality

    '''
    @classmethod
    def can_edit(cls, editor_type_name):
        '''
        Must be implemented to return True if the given editor_type_name
        matches this editor.
        '''
        if editor_type_name in ('multichoices', 'multi_choices'):
            warn('Editor Type Name {!r} is deprecated.'.format(
                editor_type_name))
        return editor_type_name in ('multichoice', 'multichoices', 'multi_choices')

    def __init__(self, parent, options):
        super(MultiChoiceValueEditor, self).__init__(parent)

        self._list = QtWidgets.QListWidget(self)
        # UGLY BUT SEE #FUCKLAYOUT
        parent.setMinimumHeight(32)
        parent.setMaximumHeight(32)

        lo = QtWidgets.QHBoxLayout()
        lo.setContentsMargins(0,0,0,0)
        self.setLayout(lo)

        lo.addWidget(self._list)

        self._list.viewport().installEventFilter(IgnoreMouseButton(self))
        self._list.installEventFilter(IgnoreMouseButton(self))
        self.apply_options(options)

        self._editable = True
        self._sorted = False
        self._current_value = []


    def needs_choices(self):
        '''
        Must be overriden by editor presenting a choice of possible values.
        '''
        return True

    def set_editable(self, b):
        '''
        Must be implemented to prevent editing if b is False.
        Visual cue show also be given to the user.
        '''
        self.setEnabled(b)

    def apply_options(self, options):
        '''
        Must be implemented to configure the editor as
        described by the options dict.
        '''
        self._sorted = options.get('sorted', False)

        self._editable = (
            not options.get('read_only') and options.get('enabled', True)
        )
        self.set_editable(self._editable)

        if self._editable:
            self._list.setSelectionMode(self._list.ExtendedSelection)
            self._list.itemActivated.connect(self._on_item_activate)
            self._list.itemChanged.connect(self._on_item_changed)

        tooltip = options.get('tooltip')
        if tooltip:
            self.setToolTip(tooltip)

    def update(self):
        '''
        Must be implemnented to show the value returned by self.fetch_value()
        Your code should call self._on_updated() at the end.
        '''
        self._list.blockSignals(True)
        # this is because needs_choices() returns True
        value, choices = self.fetch_value()
        self._current_value = value     # avoid copy

        self._list.clear()
        try:
            remaining = set(self._current_value)
        except TypeError as err:
            self._show_error(str(err))
            return

        for choice in choices or []:
            if choice is None:
                label = ''
            else:
                label = str(choice)
            item = QtWidgets.QListWidgetItem(label, self._list)
            item._choice = choice

            if not self._editable:
                item.setFlags(item.flags() & ~QtCore.Qt.ItemIsEnabled)

            if choice in self._current_value:
                item.setCheckState(QtCore.Qt.Checked)
            else:
                item.setCheckState(QtCore.Qt.Unchecked)

            icon = self.get_icon_for(label)
            if icon is not None:
                item.setIcon(icon)

            try:
                remaining.remove(choice)
            except KeyError:
                pass

        for choice in remaining:
            if choice is None:
                label = ''
            else:
                label = str(choice)
            item = QtWidgets.QListWidgetItem(label, self._list)
            item._choice = choice

            if not self._editable:
                item.setFlags(item.flags() & ~QtCore.Qt.ItemIsEnabled)

            item.setCheckState(QtCore.Qt.Checked)

            icon = self.get_icon_for(label)
            if icon is not None:
                item.setIcon(icon)

        if self._sorted:
            self._list.sortItems()

        # This is ugly but #FUCKLAYOUT
        # I spent way to much time trying to fix this correctly. I'll let the user resize with MMB... :/
        parent = self.parentWidget()
        hint = self._list.sizeHintForRow(0) * (self._list.count() + 1)
        parent.setMinimumHeight(hint)

        self._list.blockSignals(False)
        self._on_updated()

    def _on_item_activate(self, item):
        checked = item.checkState()
        if checked != QtCore.Qt.Checked:
            item.setCheckState(QtCore.Qt.Checked)
        else:
            item.setCheckState(QtCore.Qt.Unchecked)

    def _on_item_changed(self, item):
        choice = item._choice
        if item.checkState():
            # avoid inplace editing !
            self._current_value = [item._choice] + self._current_value
        else:
            self._current_value = [
                i for i in self._current_value if i != choice]

        self.apply()

    def get_edited_value(self):
        '''
        Must be implemented to return the value currently displayed.
        '''
        return self._current_value

    def _show_edited(self):
        '''
        Must be implemented to show that the displayed value
        needs to be applied.
        '''
        # This will not happend, the changes are directly applied.
        self._list.setProperty('edited', True)
        self._list.setProperty('applying', False)
        self._list.style().polish(self)

    def _show_applied(self):
        '''
        Must be implemented to show that the displayed value
        as been saved.
        In a clean scenario, applying edits will trigger an update()
        and this state should disapear.
        If you are using the Editor without this kind of round trip,
        you can call update here.
        '''
        self._list.setProperty('applying', True)

    def _show_clean(self):
        '''
        Must be implemented to show that the displayed value is 
        up to date.
        '''
        self._list.setProperty('edited', False)
        self._list.setProperty('applying', False)
        self._list.style().polish(self)

    def _show_error(self, error_message):
        '''
        Must be implemented to show that the given error occured.
        '''
        self._list.setProperty('error', True)
        self._list.style().polish(self)
        msg = '/!\\ ERROR: ' + error_message
        self._list.setToolTip(self.toolTip() + '\n' + msg)
