

from qtpy import QtWidgets, QtGui, QtCore


#FIXME: use an event filter instead of subclassing the whole planet here ! :/

class FieldWidget(QtWidgets.QWidget):
    '''
    This Widget lets the middle mouse button events go up to the parent.
    '''

    def mousePressEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldWidget, self).mousePressEvent(e)

    def mouseMoveEvent(self, e):
        if e.buttons() & QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldWidget, self).mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldWidget, self).mouseReleaseEvent(e)


class FieldListWidget(QtWidgets.QListWidget):
    '''
    This ListWidget lets the middle mouse button events go up to the parent.
    '''

    def mousePressEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldTreeListWidget, self).mousePressEvent(e)

    def mouseMoveEvent(self, e):
        if e.buttons() & QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldTreeListWidget, self).mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldTreeListWidget, self).mouseReleaseEvent(e)


class FieldTreeWidget(QtWidgets.QTreeWidget):
    '''
    This TreeWidget lets the middle mouse button events go up to the parent.
    '''

    def mousePressEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldTreeWidget, self).mousePressEvent(e)

    def mouseMoveEvent(self, e):
        if e.buttons() & QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldTreeWidget, self).mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldTreeWidget, self).mouseReleaseEvent(e)


class FieldTextEdit(QtWidgets.QTextEdit):
    '''
    This TextEdit lets the middle mouse button events go up to the parent.
    '''

    def mousePressEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldTextEdit, self).mousePressEvent(e)

    def mouseMoveEvent(self, e):
        if e.buttons() & QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldTextEdit, self).mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            e.ignore()
        else:
            super(FieldTextEdit, self).mouseReleaseEvent(e)


class ResizableWidget(QtWidgets.QWidget):
    '''
    This widget resize itself by action of the middle mouse button
    '''

    def __init__(self, parent, on_resize, horizontal=True, vertical=True, min_w=50, min_h=50):
        super(ResizableWidget, self).__init__(parent)

        self._on_resize = on_resize

        self.horizontal = horizontal
        self.vertical = vertical
        self.min_w = min_w
        self.min_h = min_h

        self._mns = self.minimumSize()
        self._mxs = self.maximumSize()
        self._sp = self.sizePolicy()

        self._has_resized = None

    def mousePressEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            self._has_resized = False
            e.accept()
        else:
            e.ignore()

    def mouseMoveEvent(self, e):
        if e.buttons() & QtCore.Qt.MidButton:
            self._has_resized = True
            h = self.horizontal
            v = self.vertical
            if QtWidgets.QApplication.keyboardModifiers() & QtCore.Qt.ControlModifier:
                h = True
                v = True
            if h:
                self.setFixedWidth(max(e.pos().x(), self.min_w))
            if v:
                self.setFixedHeight(max(e.pos().y(), self.min_h))
            self._on_resize(self)
            e.accept()
        else:
            e.ignore()

    def mouseReleaseEvent(self, e):
        if e.button() == QtCore.Qt.MidButton:
            if not self._has_resized:
                self.setMinimumSize(self._mns)
                self.setMaximumSize(self._mxs)
                self.setSizePolicy(self._sp)
                self._on_resize(self)
            e.accept()
        else:
            e.ignore()


# class FormField_TESTS(QtWidgets.QTreeWidgetItem):

#     C = 1

#     def __init__(self, parent):
#         super(FormField_TESTS, self).__init__(parent)

#         self.setFlags(QtCore.Qt.NoItemFlags)

#         self.build()

#     def clicked(self, col):
#         if col == 0:
#             if self.childCount():
#                 self.setExpanded(not self.isExpanded())
#             else:
#                 self.build_children()

#     def update_height(self, w):
#         self.setSizeHint(1, w.size())
#         self.treeWidget().doItemsLayout()

#     def build(self):

#         tree = self.treeWidget()

#         label = 'Item%03i' % self.__class__.C
#         self.__class__.C += 1
#         if 0:
#             #self.setText(0, '+ '+label)
#             w = ResizableWidget(tree, self.update_height,
#                                 vertical=False, min_w=150)
#             w.setStyleSheet(
#                 "QFrame{border: 1px solid red; background-color: blue}")
#             lo = QtWidgets.QHBoxLayout()
#             # lo.setContentsMargins(0,0,0,0)
#             w.setLayout(lo)
#             # lo.addStretch()
#             b = QtWidgets.QPushButton('+ ' + label, w)
#             b.setStyleSheet("Text-align:right top;")
#             b.clicked.connect(lambda: self.clicked(0))
#             lo.addWidget(b)
#             tree.setItemWidget(self, 0, w)
#         else:
#             self.setText(0, '+ ' + label)
#             #self.setTextAlignment(0, QtCore.Qt.AlignCenter|QtCore.Qt.AlignRight)

#         if 1:
#             w = ResizableWidget(tree, self.update_height, horizontal=False)
#         else:
#             w = QtWidgets.QWidget(tree)
#         #w.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
#         #w.setStyleSheet("QFrame{border: 1px solid red; background-color: blue}")

#         lo = QtWidgets.QVBoxLayout()
#         # lo.setContentsMargins(0,0,0,0)
#         w.setLayout(lo)
#         # b = QtWidgets.QPushButton('Load', tree)
#         # b.clicked.connect(lambda p=self:self.load(p))
#         # w.layout().addWidget(b)
#         b = QtWidgets.QPushButton('More', tree)
#         b.clicked.connect(lambda p=self: self._on_more(p))
#         w.layout().addWidget(b)

#         tree.setItemWidget(self, 1, w)

#         #self.setTextAlignment(0, QtCore.Qt.AlignRight|QtCore.Qt.AlignVCenter)
#         self.setExpanded(True)

#     def build_children(self):
#         for i in range(5):
#             item = FormField(self)
#         # self.setExpanded(True)

#     def _on_more(self, item):
#         tree = self.treeWidget()
#         w = tree.itemWidget(self, 1)

#         if 1:
#             te = FieldTextEdit(tree)
#             te.resize(400, 400)
#             w.layout().addWidget(te)
#         else:
#             list = QtWidgets.QListWidget(tree)
#             for i in range(30):
#                 QtWidgets.QListWidgetItem('LI%03i' % i, list)
#             w.layout().addWidget(list)

#         self.update_height(w)


class FormField(QtWidgets.QTreeWidgetItem):

    def __init__(self, parent):
        super(FormField, self).__init__(parent)
        self._children_built = False
        # self.setFlags(QtCore.Qt.NoItemFlags)
        self.build()

    def depth(self):
        p = self.parent()
        if p:
            return self.parent().depth() + 1
        return 0

    def clicked(self, col):
        pass

    def activated(self, col):
        pass

    def update_height(self, w):
        size = w.size().boundedTo(QtCore.QSize(32, 32))
        self.setSizeHint(1, size)
        self.treeWidget().scheduleDelayedItemsLayout()
        # self.treeWidget().doItemsLayout()

    def build(self):
        raise NotImplementedError()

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
