from .interface import Editor_Interface

from qtpy import QtWidgets, QtCore


class TimeValueEditor(QtWidgets.QDateTimeEdit, Editor_Interface):
    '''
    This editor lets you enter any value as its python representation.

    Editor Type Names:
        N/A     all value can be represented by this editor.

    Options:
        read_only:  bool (False) - Prevent editing
        enabled:    gray out the widget (implies read-only)
        tooltip:    the widget tooltip

    '''

    @classmethod
    def can_edit(cls, editor_type_name):
        '''
        Must be implemented to return True if the given editor_type_name
        matches this editor.
        '''
        return editor_type_name in ('timestamp', 'datetime', )

    def __init__(self, parent, options):
        super(TimeValueEditor, self).__init__(parent)
        self.apply_options(options)
        self.setDisplayFormat("dd/MM/yyyy HH:mm:ss")

    def set_editable(self, b):
        '''
        Must be implemented to prevent editing if b is False.
        Visual cue show also be given to the user.
        '''
        self.setReadOnly(not b)
        if b:
            self.dateTimeChanged.connect(self._on_edited)

    def focusOutEvent(self, *args, **kwargs):
        if self.is_edited():
            super(TimeValueEditor, self).focusOutEvent(*args, **kwargs)
            self.apply()

    def apply_options(self, options):
        '''
        Must be implemented to configure the editor as
        described by the options dict.
        '''
        pass

    def update(self):
        '''
        Must be implemnented to show the value returned by self.fetch_value()
        Your code should call self._on_updated() at the end.
        The value is stored in seconds
        '''
        date = QtCore.QDateTime()
        date.setMSecsSinceEpoch(int(self.fetch_value()*1000))
        self.setDateTime(date)
        self._on_updated()

    def get_edited_value(self):
        '''
        Must be implemented to return the value currently displayed.
        The value is stored in seconds
        '''
        value = float(self.dateTime().toMSecsSinceEpoch()) * 0.001
        return value

    def _show_edited(self):
        '''
        Must be implemented to show that the displayed value
        needs to be applied.
        '''
        self.setProperty('edited', True)
        self.setProperty('applying', False)
        self.style().polish(self)

    def _show_applied(self):
        '''
        Must be implemented to show that the displayed value
        as been saved.
        In a clean scenario, applying edits will trigger an update()
        and this state should disapear.
        If you are using the Editor without this kind of round trip,
        you can call update here.
        '''
        self.setProperty('applying', True)

    def _show_clean(self):
        '''
        Must be implemented to show that the displayed value is
        up to date.
        '''
        self.setProperty('edited', False)
        self.setProperty('applying', False)
        self.style().polish(self)

    def _show_error(self, error_message):
        '''
        Must be implemented to show that the given error occured.
        '''
        self.setProperty('error', True)
        self.style().polish(self)
        self.setToolTip('!!!\nERROR: %s' % (error_message,))