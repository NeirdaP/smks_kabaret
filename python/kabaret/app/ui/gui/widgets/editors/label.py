

from .interface import Editor_Interface

from qtpy import QtWidgets, QtCore


class LabelEditor(QtWidgets.QLabel, Editor_Interface):
    '''
    This editor only show a static text.

    Editor Type Names:
        label

    Options:
        label:      the text to display, may be html
        tooltip:    the widget tooltip

    '''

    @classmethod
    def can_edit(cls, editor_type_name):
        return editor_type_name == 'label'

    def __init__(self, parent, options):
        super(LabelEditor, self).__init__(parent)
        self.apply_options(options)

    def minimumSizeHint(self, *args, **kwargs):
        return super(LabelEditor, self).minimumSizeHint() * 1.1

    def sizeHint(self, *args, **kwargs):
        return super(LabelEditor, self).sizeHint() * 1.2

    def set_editable(self, b):
        pass

    def apply_options(self, options):
        txt = options.get('text', '')
        self.setText(txt)

    def fetch_value(self):
        return None

    def apply(self):
        pass

    def _show_edited(self):
        '''
        Must be implemented to show that the displayed value
        needs to be applied.
        '''
        self.setProperty('edited', True)
        self.setProperty('applying', False)
        self.style().polish(self)
