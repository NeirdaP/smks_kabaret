'''




'''
from __future__ import print_function

from qtpy import QtWidgets, QtCore

from kabaret.app import resources

from ..form_tree import FormField


class ObjectActionsMenu(QtWidgets.QWidget):

    def __init__(self, session, parent, action_callback):
        super(ObjectActionsMenu, self).__init__(parent)
        self.session = session

        self._action_callback = action_callback

        # self.setStyleSheet('background-color: red;')
        self.setLayout(QtWidgets.QHBoxLayout())
        self.layout().setContentsMargins(0, 0, 0, 0)
        self.layout().setSpacing(0)

        tb = QtWidgets.QToolButton(self)
        tb.setText('+')
        tb.setArrowType(QtCore.Qt.NoArrow)
        tb.setProperty('hide_arrow', True)
        tb.setProperty('no_border', True)
        tb.setPopupMode(tb.InstantPopup)
        try:
            icon = resources.get_icon(('icons.gui', 'menu_arrow'), self)
        except resources.NotFoundError as err:
            print("WARNING: RESOURCE NOT FOUND: %r" % (err,))
        else:
            tb.setIcon(icon)

        self._menu = QtWidgets.QMenu(tb)
        tb.setMenu(self._menu)
        self.layout().addWidget(tb)

        self.set_actions(None)

    def load_actions(self, oid):
        actions_info = self.session.cmds.Flow.get_actions(oid)
        # =>  (
        #         relation.index,
        #         relation.group,
        #         relation.name,
        #         {
        #             'action_icon': relation_related_type.ICON,
        #             'ui': relation.get_ui(),
        #             #FIXME: should be handled by the relation!
        #             'oid': related_oid+'/'+relation.name,
        #         }
        #     )

        actions = []
        for index, group, name, data in actions_info:
            enabled = data.get('ui', {}).get('enabled', True)
            icon_name = data.get('action_icon') or 'action'
            icon_ref = ('icons.flow', icon_name)
            label = data.get('ui', {}).get('label')
            if label is None:
                label = name.strip('_').replace('_', ' ').title()
            actions.append((
                group,
                label,
                data,
                enabled,
                icon_ref
            ))
        self.set_actions(actions)

    def set_actions(self, actions):
        if not actions:
            # self.setEnabled(False)
            self.hide()
            return
        # self.setEnabled(True)
        self.show()

        if self._action_callback is None:
            print(
                'WARNING, editor %r for %r requests action menu update '
                'but has no action_callable !!!' % (
                    self._editor, self._editor._field.field_id(),
                )
            )
            return

        self.show()

        last_group = None
        self._menu.clear()
        menu = self._menu
        for group, label, data, enabled, icon_ref in actions:
            if last_group != group:
                menu.addSeparator()
            last_group = group
            menu_callback = lambda data=data: self._on_action_menu(data)  # noqa
            action = menu.addAction(label, menu_callback)
            if not enabled:
                action.setEnabled(False)
            if icon_ref and icon_ref[1]:
                try:
                    icon = resources.get_icon(icon_ref, self)
                except resources.NotFoundError as err:
                    print("WARNING: RESOURCE NOT FOUND: %r" % (err,))
                else:
                    action.setIcon(icon)

    def _on_action_menu(self, data):
        self._action_callback(data['oid'])


class ObjectSummary(QtWidgets.QWidget):

    def __init__(self, session, parent):
        super(ObjectSummary, self).__init__()
        self.session = session

        lo = QtWidgets.QHBoxLayout()
        lo.setContentsMargins(0, 0, 0, 0)
        self.setLayout(lo)

        self._lb = QtWidgets.QLabel(self)

        lo.addWidget(self._lb)

    def load_summary(self, oid):
        summary = self.session.cmds.Flow.get_summary(oid)
        self._lb.setText(summary)


class FlowField(FormField):

    def __init__(self, parent, session, oid, ui_config=None):
        self.session = session
        self.oid = oid
        self.ui_config = ui_config or {}
        self._label = self.ui_config.get('label')
        if self._label is None:
            self._label = oid.rsplit('/', 1)[-1].replace('_', ' ').title()

        super(FlowField, self).__init__(parent)

        # self.setIcon(0, self._get_config_icon())

    def _get_config_icon(self):
        icon_name = self.ui_config.get('icon', 'object')
        if not icon_name:
            return None

        icon_ref = ('icons.flow', icon_name)
        try:
            icon = resources.get_icon(icon_ref, self.treeWidget())
        except resources.NotFoundError as err:
            print("WARNING: RESOURCE NOT FOUND: %r" % (err,))
            return None

        return icon

    def activated(self, col):
        if QtWidgets.QApplication.keyboardModifiers() & QtCore.Qt.ControlModifier:
            self.treeWidget().open(self.oid)
            return True
        return None

    def build_children(self):
        tree = self.treeWidget()
        tree.build_children(self)

    def on_touch_event(self, oid):
        if self._inspect_touch_event(oid):
            return True
        return self._dispatch_touch_event(oid)

    def _inspect_touch_event(self, oid):
        if oid == self.oid:
            # print('  My OTE', self.oid)
            self.update_content()
            return True
        return False

    def _dispatch_touch_event(self, oid):
        if oid.startswith(self.oid + '/'):
            # print('  Child OTE', self.oid)
            for i in range(self.childCount()):
                c = self.child(i)
                handled = c.on_touch_event(oid)
                if handled:
                    return True
        return False

    def update_content(self):
        raise NotImplementedError()
