

from .interface import Editor_Interface

from qtpy import QtWidgets, QtCore

from ..form_tree import FieldWidget, FieldTextEdit


class EditorTextEdit(FieldTextEdit):

    def __init__(self, parent):
        super(EditorTextEdit, self).__init__(parent)
        self._min_size_hint = QtCore.QSize(100, 100)

    def minimumSizeHint(self):
        return self._min_size_hint

class TextAreaEditor(FieldWidget, Editor_Interface):
    '''
    This editor lets you enter multiline text value.

    Editor Type Names:
        textarea

    Options:
        html:       bool (True)  - Automatically show html as rich text 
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
        return editor_type_name in ('textarea',)

    def __init__(self, parent, options):
        super(TextAreaEditor, self).__init__(parent)
        self._show_html = True

        # :'( we should not assume parent has this, but I've been looking for 
        # another way to have the text edit not too big for more time that I should :'(
        parent.setFixedHeight(50)

        self.setLayout(QtWidgets.QHBoxLayout())
        self.layout().setContentsMargins(0, 0, 0, 0)
        self.layout().setSpacing(0)

        self._te = FieldTextEdit(self)

        self._apply_button = QtWidgets.QToolButton(self)
        self._apply_button.setText('Apply')
        self._apply_button.clicked.connect(self._apply_edit)
        self._apply_button.setEnabled(False)

        self.layout().addWidget(self._te)
        self.layout().addWidget(self._apply_button, alignment=QtCore.Qt.AlignTop)

        self.apply_options(options)

    def set_editable(self, b):
        '''
        Must be implemented to prevent editing if b is False.
        Visual cue show also be given to the user.
        '''
        self._te.setReadOnly(not b)
        self._apply_button.setVisible(b)

    def apply_options(self, options):
        '''
        Must be implemented to configure the editor as
        described by the options dict.
        '''
        self._show_html = options.get('html', True)

        if not options.get('enabled', True):
            self.set_editable(False)
            self.setEnabled(False)

        if options.get('read_only', False):
            self.set_editable(False)
        else:
            self._te.textChanged.connect(self._show_edited)

        tooltip = options.get('tooltip')
        if tooltip:
            self.setToolTip(tooltip)

    def _apply_edit(self):
        self.apply()

    def update(self):
        '''
        Must be implemnented to show the value returned by self.fetch_value()
        Your code should call self._on_updated() at the end.
        '''
        txt = str(self.fetch_value() or '')
        if not self._show_html:
            self._te.setPlainText(txt)
        else:
            self._te.setText(txt)
        self._on_updated()

    def get_edited_value(self):
        '''
        Must be implemented to return the value currently displayed.
        '''
        value = self.toPlainText()
        return value

    def _show_edited(self):
        '''
        Must be implemented to show that the displayed value
        needs to be applied.
        '''
        self._apply_button.setEnabled(True)
        self._te.setProperty('edited', True)
        self._te.setProperty('applying', False)
        self._te.style().polish(self)

    def _show_applied(self):
        '''
        Must be implemented to show that the displayed value
        as been saved.
        In a clean scenario, applying edits will trigger an update()
        and this state should disapear.
        If you are using the Editor without this kind of round trip,
        you can call update here.
        '''
        self._apply_button.setEnabled(False)
        self.setProperty('applying', True)

    def _show_clean(self):
        '''
        Must be implemented to show that the displayed value is 
        up to date.
        '''
        self._apply_button.setEnabled(False)
        self.setProperty('edited', False)
        self.setProperty('applying', False)
        self.style().polish(self)

    def _show_error(self, error_message):
        '''
        Must be implemented to show that the given error occured.
        '''
        self._apply_button.setEnabled(False)
        self.setProperty('error', True)
        self.style().polish(self)
