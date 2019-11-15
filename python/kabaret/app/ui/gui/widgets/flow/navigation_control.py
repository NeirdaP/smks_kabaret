import six
from six import string_types as basestring
from qtpy import QtWidgets, QtGui, QtCore
import qtpy

from kabaret.app import resources
from ..flow_layout import FlowLayout


class PopupMenuItem(QtWidgets.QListWidgetItem):

    def __init__(self, text, action=None):
        super(PopupMenuItem, self).__init__(text)
        self._action = action


class PopupMenu(QtWidgets.QDialog):

    def __init__(self, parent):
        super(PopupMenu, self).__init__(parent)
        self.setWindowFlags(QtCore.Qt.Popup)
        self.setStyleSheet("QDialog{border: 1px solid palette(text);}")
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(15, 5, 10, 5)
        layout.setSpacing(0)

        self.setLayout(layout)

        self._list = QtWidgets.QListWidget(self)
        self._configure_list()

        layout.addWidget(self._list, 1)

    def addAction(self, text, icon=None, callback=None):
        action = QtWidgets.QAction(self)
        item = PopupMenuItem(text, action)
        item.setData(QtCore.Qt.UserRole, text)
        self._list.addItem(item)
        if callback:
            action.triggered.connect(callback)
        if icon:
            item.setIcon(icon)
        return action

    def addItem(self, text, icon=None):
        item = PopupMenuItem(text)
        item.setData(QtCore.Qt.UserRole, text)
        self._list.addItem(item)
        if icon:
            item.setIcon(icon)
        return item

    def addSeparator(self):
        item = QtWidgets.QListWidgetItem()
        item.setFlags(QtCore.Qt.NoItemFlags)
        frame = QtWidgets.QFrame(self._list)
        frame.setFrameStyle(QtWidgets.QFrame.HLine | QtWidgets.QFrame.Plain)
        self._list.addItem(item)
        self._list.setItemWidget(item, frame)

    def addMenu(self):
        margins = self._list.contentsMargins()
        list_size = self._list.count() * (self._list.sizeHintForRow(0) + self._list.spacing()*2) \
                    + margins.bottom() + margins.top()
        self._list.setMinimumHeight(min(list_size, 400))
        self._list.setMaximumHeight(min(list_size, 500))

        layout = self.layout()
        frame = QtWidgets.QFrame(self)
        frame.setMaximumHeight(5)
        frame.setFrameStyle(QtWidgets.QFrame.HLine | QtWidgets.QFrame.Plain)
        layout.addWidget(frame)
        self._list = QtWidgets.QListWidget(self)
        self._configure_list()
        layout.addWidget(self._list, 1)

    def _configure_list(self):
        self._list.setSpacing(3)
        self._list.setStyleSheet("QListWidget{"
                                 "background: palette(window);"
                                 "border: none;"
                                 "}"
                                 )
        self._list.itemClicked.connect(self._onItemClicked)

    def clear(self):
        layout = self.layout()
        list = layout.takeAt(0)
        while list:
            widget = list.widget()
            if isinstance(widget, QtWidgets.QListWidget):
                list.widget().clear()
            list = layout.takeAt(0)
            widget.deleteLater()
        self._list = QtWidgets.QListWidget(self)
        self._configure_list()
        layout.addWidget(self._list, 1)

    def popup(self, pos):
        margins = self._list.contentsMargins()
        list_size = self._list.count() * (self._list.sizeHintForRow(0) + self._list.spacing()*2) \
                    + margins.bottom() + margins.top()
        self._list.setMinimumHeight(min(list_size, 500))
        self._list.setMaximumHeight(max(self._list.sizeHint().height(), 600))
        self.move(pos)
        self.show()

    def _onItemClicked(self, item):
        if item._action:
            item._action.trigger()
            self.setVisible(False)


class NavigationButton(QtWidgets.QToolButton):

    def __init__(self, name, oid, nav_widget):
        super(NavigationButton, self).__init__(nav_widget)
        self.name = name
        self.oid = oid
        self.nav_widget = nav_widget

        self.setFont(self.nav_widget.bt_font)
        self.setProperty('tight_layout', True)
        self.setProperty('hide_arrow', True)
        self.setProperty('no_border', True)
        self.setProperty('square', True)
        self.setArrowType(QtCore.Qt.NoArrow)
        # self.setContextMenuPolicy(QtCore.Qt.ActionsContextMenu)

        self.setText('/%s' % (self.name,))

        self.clicked.connect(self._goto)

        self._menu = PopupMenu(self)

    def _goto_oid(self, oid):
        self.nav_widget._goto(oid)

    def _goto(self, b=None):
        self.nav_widget._goto(self.oid)

    def _show_navigables_menu(self, full_oid):
        import functools
        self._menu.clear()

        m = self._menu

        m.addAction('Loading...')
        # self.setMenu(m)
        # self.showMenu()
        m.popup(QtGui.QCursor.pos())

        session = self.nav_widget._navigator.session
        try:
            navigatable_entries = session.cmds.Flow.get_navigable_oids(
                self.oid, full_oid
            )
        except Exception as err:
            m.clear()
            m.addAction('ERROR: ' + str(err))
            raise

        m.clear()
        for entry in navigatable_entries:
            if entry is None:
                m.addMenu()
            else:
                label, oid = entry
                if oid == self.oid:
                    item = m.addItem(label)
                    font = item.font()
                    font.setPointSize(font.pointSize() * 1.2)
                    font.setBold(True)
                    item.setFont(font)
                else:
                    m.addAction(
                        label, callback=functools.partial(self._goto_oid, oid)
                    )
        m.addMenu()
        m.addAction("Copy", callback=lambda: QtWidgets.QApplication.clipboard().setText(self.oid),
                    icon=resources.get_icon(('icons.gui', 'copy-document')))
        m.addAction("Paste", callback=lambda: self._goto_oid(QtWidgets.QApplication.clipboard().text()),
                    icon=resources.get_icon(('icons.gui', 'paste-from-clipboard')))

        m.popup(QtGui.QCursor.pos())

        # self.setMenu(None)
        # m.deleteLater()
        # return m

    def mousePressEvent(self, e):
        if e.button() == QtCore.Qt.RightButton:
            self._show_navigables_menu(self.nav_widget.current_oid())
        return super(NavigationButton, self).mousePressEvent(e)

    def mouseMoveEvent(self, e):
        if not e.buttons() & QtCore.Qt.LeftButton:
            return

        oids = [self.oid]
        mime_data = QtCore.QMimeData()
        md = self.nav_widget._navigator.session.cmds.Flow.to_mime_data(oids)
        for data_type, data in six.iteritems(md):
            mime_data.setData(data_type, data)

        if qtpy.API_NAME == 'PyQt5':
            pixmap = self.grab()
        else:
            pixmap = QtGui.QPixmap.grabWidget(self)

        # below makes the pixmap half transparent
        painter = QtGui.QPainter(pixmap)
        painter.setCompositionMode(painter.CompositionMode_DestinationIn)
        painter.fillRect(pixmap.rect(), QtGui.QColor(0, 0, 0, 127))
        painter.end()

        # make a QDrag
        drag = QtGui.QDrag(self)
        # put our MimeData
        drag.setMimeData(mime_data)
        # set its Pixmap
        drag.setPixmap(pixmap)
        # shift the Pixmap so that it coincides with the cursor position
        drag.setHotSpot(e.pos())

        # start the drag operation
        # exec_ will return the accepted action from dropEvent
        drag_result = drag.exec_(QtCore.Qt.CopyAction)


class NavigationOIDControls(QtWidgets.QWidget):

    def __init__(self, parent, navigator):
        super(NavigationOIDControls, self).__init__(parent)

        self._navigator = navigator

        self.bt_font = self.font()
        self.bt_font.setPointSize(self.bt_font.pointSize() * 1.3)

        self._flow_lo = FlowLayout()
        self.setLayout(self._flow_lo)
        self._flow_lo.setContentsMargins(2, 0, 2, 0)
        self._flow_lo.setSpacing(0)

    def update(self):
        self._flow_lo.clear()

        label_to_oid = self._navigator.split_current_oid()
        for label, goto_oid in label_to_oid:
            tb = NavigationButton(label, goto_oid, self)
            tb.adjustSize()
            self._flow_lo.addWidget(tb)

    def _goto_home(self):
        self._navigator.goto_root()

    def _goto(self, oid):
        in_new_view = (
            QtWidgets.QApplication.keyboardModifiers() == QtCore.Qt.ControlModifier
        )
        self._navigator.goto(oid, in_new_view)

    def current_oid(self):
        return self._navigator.current_oid()


class NavigationHistoryControls(QtWidgets.QWidget):

    def __init__(self, parent, navigator):
        super(NavigationHistoryControls, self).__init__(parent)

        self._navigator = navigator

        self.prev_bt = QtWidgets.QToolButton(self)
        self.prev_bt.setProperty('no_border', True)
        self.prev_bt.setText('<')
        self.prev_bt.setIcon(resources.get_icon(
            ('icons.gui', 'chevron-sign-left'),
            disabled_ref=('icons.gui', 'chevron-sign-left-disabled')
        ))
        self.prev_bt.clicked.connect(self._on_prev_bt)

        self.up_bt = QtWidgets.QToolButton(self)
        self.up_bt.setProperty('no_border', True)
        self.up_bt.setText('/\\')
        self.up_bt.setIcon(resources.get_icon(
            ('icons.gui', 'chevron-sign-up'),
            disabled_ref=('icons.gui', 'chevron-sign-up-disabled')
        ))
        self.up_bt.clicked.connect(self._on_up_bt)

        self.next_bt = QtWidgets.QToolButton(self)
        self.next_bt.setProperty('no_border', True)
        self.next_bt.setText('>')
        self.next_bt.setIcon(resources.get_icon(
            ('icons.gui', 'chevron-sign-to-right'),
            disabled_ref=('icons.gui', 'chevron-sign-to-right-disabled')
        ))
        self.next_bt.clicked.connect(self._on_next_bt)

        self.home_bt = QtWidgets.QToolButton(self)
        self.home_bt.setProperty('no_border', True)
        self.home_bt.setText('/')
        self.home_bt.setIcon(resources.get_icon(
            ('icons.gui', 'home'),
            disabled_ref=('icons.gui', 'home-outline')
        ))
        self.home_bt.clicked.connect(self._goto_home)

        bt_lo = QtWidgets.QHBoxLayout()
        bt_lo.setContentsMargins(12, 0, 12, 0)
        bt_lo.setSpacing(0)
        bt_lo.addWidget(self.prev_bt)
        bt_lo.addWidget(self.up_bt)
        bt_lo.addWidget(self.next_bt)
        bt_lo.addWidget(self.home_bt)

        self.setLayout(bt_lo)

    def _goto_home(self):
        self._navigator.goto_root()

    def _on_prev_bt(self):
        # TODO: handle optional new view
        self._navigator.goto_prev()

    def _on_up_bt(self):
        # TODO: handle optional new view
        self._navigator.goto_parent()

    def _on_next_bt(self):
        # TODO: handle optional new view
        self._navigator.goto_next()

    def update(self):
        self.prev_bt.setEnabled(self._navigator.has_prev())
        self.up_bt.setEnabled(self._navigator.has_parent())
        self.next_bt.setEnabled(self._navigator.has_next())
        self.home_bt.setEnabled(self._navigator.current_oid is not None and self._navigator.current_oid() != '/Home')


class NavigationBar(QtWidgets.QWidget):

    def __init__(self, parent, navigator):
        super(NavigationBar, self).__init__(parent)
        layout = QtWidgets.QHBoxLayout(self)
        self.nav_ctrl = NavigationHistoryControls(self, navigator)
        self.nav_oid = NavigationOIDControls(self, navigator)
        layout.addWidget(self.nav_ctrl, 10, alignment=QtCore.Qt.AlignVCenter)
        layout.addWidget(self.nav_oid, 90, alignment=QtCore.Qt.AlignVCenter)
        self.setLayout(layout)
