'''



'''
from __future__ import print_function

import json

from qtpy import QtWidgets, QtGui, QtCore

from kabaret.app import resources

from ..form_tree import FieldTreeWidget, ResizableWidget
from .flow_field import FlowField, ObjectActionMenuManager, ObjectActionsMenu


class MapFieldTreeItem(QtWidgets.QTreeWidgetItem):

    def __init__(self, parent, oid, row):
        super(MapFieldTreeItem, self).__init__(parent)
        self.oid = oid
        self.update_row(row)

    def update_row(self, row):
        tree = self.treeWidget()
        columns = tree.columns

        style = row.get('_style', {})
        icon = style.get('icon')
        if icon:
            try:
                icon = resources.get_icon(('icons.flow', icon), tree)
            except resources.NotFoundError as err:
                print("WARNING: RESOURCE NOT FOUND: %r" % (err,))
                # remove any previously set icon
                self.setIcon(0, QtGui.QIcon())
            else:
                self.setIcon(0, icon)

        for i, col in enumerate(columns):
            icon = style.get(col + '_icon')
            if icon:
                try:
                    icon = resources.get_icon(('icons.flow', icon), tree)
                except resources.NotFoundError as err:
                    print("WARNING: RESOURCE NOT FOUND: %r" % (err,))
                    # remove any previously set icon
                    self.setIcon(i, QtGui.QIcon())
                else:
                    self.setIcon(i, icon)
            self.setText(i, row.get(col, '!'))


class MapFieldTree(FieldTreeWidget):

    def __init__(self, parent):
        super(MapFieldTree, self).__init__(parent)
        self.setContextMenuPolicy(QtCore.Qt.CustomContextMenu)
        self.setRootIsDecorated(False)
        self.setColumnCount(0)
        self.setSortingEnabled(True)
        self.setDragEnabled(True)

    def mimeData(self, items):
        # print(items)
        try:
            items[1]
        except Exception:
            pass
        else:
            return None     # no drag whit more than one item, sorry :/

        mime_data = super(MapFieldTree, self).mimeData(items)
        oid_list = [item.oid for item in items]
        oids = '\n'.join(oid_list)
        mime_data.setText(oids)
        mime_data.setData(
            'kabaret/flow_oids',
            oids.encode('UTF-8')
        )
        mime_data.setData(
            'application/json',
            json.dumps(oid_list).encode('UTF-8')
        )
        return mime_data

    def mousePressEvent(self, e):
        if e.button() == QtCore.Qt.LeftButton:
            self.setDragEnabled(True)
        super(MapFieldTree, self).mousePressEvent(e)
        if e.button() == QtCore.Qt.RightButton:
            self.customContextMenuRequested.emit(e.pos())

    def mouseReleaseEvent(self, e):
        self.setDragEnabled(False)
        super(MapFieldTree, self).mouseReleaseEvent(e)

    def get_item(self, oid):
        for i in range(self.topLevelItemCount()):
            item = self.topLevelItem(i)
            # print('       ', item.oid)
            if item.oid == oid:
                return item
        return None

    def apply_filter(self, filter):
        it = QtWidgets.QTreeWidgetItemIterator(self)
        col_indexes = range(self.columnCount())
        lfilter = filter.lower()
        if ':' in lfilter:
            col_index, lfilter = lfilter.split(':', 1)
            try:
                col_index = int(col_index)
            except ValueError:
                pass
            else:
                col_indexes = [col_index - 1]

        while it.value():
            item = it.value()
            matched = False
            for c in col_indexes:
                if lfilter in item.text(c).lower():
                    matched = True
                    break
            item.setHidden(not matched)
            it += 1


class MapFieldFilterLineEdit(QtWidgets.QLineEdit):

    def __init__(self, parent, map_tree):
        super(MapFieldFilterLineEdit, self).__init__(parent)
        self.map_tree = map_tree

        self.setStyleSheet(
            "QLineEdit {"
            "border: 1px solid palette(midlight); "
            "padding: 1px; border-radius: 6px"
            "}"
        )
        self.textEdited.connect(self._on_edit)

        self.setToolTip(
            'Filter list (not case sensitive)\n'
            'Use "1:blah" to match only first column.'
        )

    def _on_edit(self, text):
        if text:
            self.setStyleSheet(
                "QLineEdit {"
                "border: 1px solid palette(highlight); "
                "padding: 1px; border-radius: 6px"
                "}"
            )
        else:
            self.setStyleSheet(
                "QLineEdit {"
                "border: 1px solid palette(midlight); "
                "padding: 1px; border-radius: 6px"
                "}"
            )
        self.map_tree.apply_filter(text)

    def dropEvent(self, e):
        md = e.mimeData()
        if md.hasFormat('kabaret/flow_oid'):
            oid = str(md.data('kabaret/flow_oid'))
            e.acceptProposedAction()
            self.setText(oid)
        else:
            super(MapFieldFilterLineEdit, self).dropEvent(e)


class MapField(FlowField):

    def _inspect_touch_event(self, oid):
        # print('===================', self.oid)
        # print('???', oid)

        if super(MapField, self)._inspect_touch_event(oid):
            return True

        # print('-->', oid)

        item = self._map_tree.get_item(oid)
        if item is not None:
            row = self.session.cmds.Flow.get_mapped_row(self.oid, oid)
            item.update_row(row)
            return True
        # print(':/')
        return False

    def update_content(self):
        self._map_tree.clear()

        self._map_tree.columns = self.session.cmds.Flow.get_mapped_columns(
            self.oid
        )
        self._map_tree.setHeaderLabels(self._map_tree.columns)

        mapped_items = self.session.cmds.Flow.get_mapped_rows(self.oid)
        for oid, row in mapped_items:
            MapFieldTreeItem(self._map_tree, oid, row)

    def build(self):
        # self.setTextAlignment(0, QtCore.Qt.AlignCenter|QtCore.Qt.AlignRight)
        self.setFlags(QtCore.Qt.ItemIsEnabled)  # not selectable

        tree = self.treeWidget()

        self.setIcon(0, self._get_config_icon())
        self.setText(0, self._label)

        w = ResizableWidget(tree, self.update_height, horizontal=False)
        lo = QtWidgets.QVBoxLayout()
        lo.setContentsMargins(0, 0, 0, 0)
        lo.setSpacing(0)
        w.setLayout(lo)

        top_lo = QtWidgets.QHBoxLayout()
        top_lo.setContentsMargins(0, 0, 0, 0)
        top_lo.setSpacing(0)

        actions_menu = ObjectActionsMenu(
            self.session, w, tree.show_action_dialog)
        top_lo.addWidget(actions_menu)
        actions_menu.load_actions(self.oid)

        top_lo.addStretch()

        w.layout().addLayout(top_lo)

        self._mapped_action_manager = ObjectActionMenuManager(
            self.session, tree.show_action_dialog
        )
        self._mapped_action_menu = QtWidgets.QMenu(tree)

        # def mapped_double_clicked(item, col):
        #     tree.goto(item.oid)
        self._map_tree = MapFieldTree(w)
        self._map_tree.itemDoubleClicked.connect(
            self._on_mapped_double_clicked
        )
        self._map_tree.customContextMenuRequested.connect(
            self._on_mapped_context_menu
        )
        lo.addWidget(self._map_tree)

        fle = MapFieldFilterLineEdit(w, self._map_tree)
        top_lo.addWidget(fle)

        tree.setItemWidget(self, 1, w)
        self.update_content()

    def _on_mapped_double_clicked(self, item, col):
        self.treeWidget().goto(item.oid)

    def _on_mapped_context_menu(self, point):
        item = self._map_tree.itemAt(point)
        if item is None:
            return

        got_actions = self._mapped_action_manager.update_menu(
            item.oid, self._mapped_action_menu
        )
        if got_actions:
            self._mapped_action_menu.exec_(
                self._map_tree.viewport().mapToGlobal(point)
            )
