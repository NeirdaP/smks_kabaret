

from qtpy import QtWidgets, QtGui, QtCore


class FormField(QtWidgets.QTreeWidgetItem):

    _LAST_EXPANDED_STATES = {}
    _DEFAULT_EXPANDED_STATE = False

    def __init__(self, parent):
        super(FormField, self).__init__(parent)
        self._children_built = False
        # self.setFlags(QtCore.Qt.NoItemFlags)
        self.build()
        self.auto_expand()

    def _pref_id(self):
        '''Returns an id used to manage preferences'''
        fid = ''
        p = self.parent()
        if p is not None:
            fid = p._pref_id() + '.'
        fid += self.text(0)
        return fid

    def auto_expand(self):
        try:
            expanded = self.__class__._LAST_EXPANDED_STATES[self._pref_id()]
        except KeyError:
            expanded = self.__class__._DEFAULT_EXPANDED_STATE

        if expanded:
            self.ensure_children_built()
        self.setExpanded(expanded)

    def setExpanded(self, b):
        super(FormField, self).setExpanded(b)
        self.__class__._LAST_EXPANDED_STATES[self._pref_id()] = b

    def clicked(self, col):
        pass

    def activated(self, col):
        pass

    def update_height(self, w):
        size = w.size().boundedTo(QtCore.QSize(32, 32))
        self.setSizeHint(1, size)
        self.treeWidget().scheduleDelayedItemsLayout()
        # self.treeWidget().doItemsLayout()

    def apply_all_edits(self):
        for i in range(self.childCount()):
            child = self.child(i)
            child.apply_all_edits()
        self.apply_edit()

    def apply_edit(self):
        pass

    def build(self):
        raise NotImplementedError()

    def delete_all_children(self):
        while self.childCount():
            c = self.takeChild(0)
            del c
        self._children_built = False

    def build_children(self):
        raise NotImplementedError()

    def ensure_children_built(self):
        if not self._children_built:
            self._children_built = True
            self.build_children()


class FormTree(QtWidgets.QTreeWidget):

    def __init__(self, parent):
        super(FormTree, self).__init__(parent)
        self.setProperty('form_tree', True)

        self.setHeaderLabels(('Name', 'Value'))
        # self.setRootIsDecorated(False)
        self.setExpandsOnDoubleClick(False)

        self.itemClicked.connect(self._on_clicked)
        self.itemActivated.connect(self._on_activated)

        self.setVerticalScrollMode(self.ScrollPerPixel)
        self.setAutoScroll(False)

        h = self.header()
        h.setStretchLastSection(True)
        h.setSectionResizeMode(0, self.header().ResizeToContents)
        h.hide()

        #self.setIndentation(self.indentation() * 2)

        self.setStyleSheet(
            '''
QTreeView[form_tree="true"] {
    border: 0;
    outline: none;
    background: palette(window);
}
QTreeView[form_tree="true"]::item:selected {
    border: none;
}
QTreeView[form_tree="true"]::item:focus {
    border: none;
}
QTreeView[form_tree="true"]::item:hover {
    /*color: palette(highlight);*/
    /*background-color: palette(mid);*/
    /*
    border-top: 1px solid red;
    border-bottom: 1px solid red;
    */
    color: palette(highlight);
    border: none;
}
/*
QTreeView[form_tree="true"]::branch {
    background: palette(midlight);
}
*/
'''
        )

    def _on_clicked(self, item, col):
        item.clicked(col)

    def _on_activated(self, item, col):
        item.activated(col)

    def keyPressEvent(self, event):
        '''
        Reimplemented to disable the enter key -> activate item
        '''
        if event.key() & QtCore.Qt.Key_Enter:
            event.accept()
        else:
            super(FormTree, self).keyPressEvent(event)

    def apply_all_edits(self):
        root = self.invisibleRootItem()
        for i in range(root.childCount()):
            item = root.child(i)
            item.apply_all_edits()
