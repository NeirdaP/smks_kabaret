'''


'''

from qtpy import QtWidgets, QtCore
from ..form_tree import FormTree
from ..editors import editor_factory

from .flow_field import FlowField, ObjectSummary, ObjectActionsMenu
from .map_field import MapField

from kabaret.app import resources


class ObjectField(FlowField):

    def activated(self, col):
        if not super(ObjectField, self).activated(col):
            # It it did not open another window:
            if col == 0:
                self.treeWidget().goto(self.oid)
            else:
                if not self.isExpanded():
                    self.ensure_children_built()
                    self.setExpanded(True)
                else:
                    self.setExpanded(False)

    def build(self):
        # we may have 0 buttons, so ensure a default minimum size:
        self.setSizeHint(1, QtCore.QSize(20, 20))

        # self.setTextAlignment(0, QtCore.Qt.AlignCenter|QtCore.Qt.AlignRight)
        self.setFlags(QtCore.Qt.ItemIsEnabled | QtCore.Qt.ItemIsSelectable)
        tree = self.treeWidget()

        self.setText(0, self._label)
        self.setIcon(0, self._get_config_icon())

        w = QtWidgets.QWidget(tree)
        lo = QtWidgets.QHBoxLayout()
        lo.setContentsMargins(2, 2, 2, 2)
        w.setLayout(lo)

        # b = QtWidgets.QToolButton(w)
        # b.setText('>')
        # # icon = self._get_config_icon()
        # # if icon is not None:
        # #     b.setIcon(icon)

        # b.clicked.connect(self.goto)
        # w.layout().addWidget(b, 100)

        actions_menu = ObjectActionsMenu(self.session, w, tree.run_action)
        w.layout().addWidget(actions_menu)
        actions_menu.load_actions(self.oid)
        tree.setFirstItemColumnSpanned(self, False)
        # if not actions_menu.isEnabled():
        #     self.setTextAlignment(0, QtCore.Qt.AlignLeft)
        #     tree.setFirstItemColumnSpanned(self, True)

        summary = ObjectSummary(self.session, w)
        summary.load_summary(self.oid)
        w.layout().addWidget(summary)

        w.layout().addStretch(100)

        tree.setItemWidget(self, 1, w)


class ActionField(FlowField):

    def run_action(self):
        self.treeWidget().run_action(self.oid)

    def build(self):
        self.setFlags(QtCore.Qt.ItemIsEnabled)  # not selectable

        tree = self.treeWidget()

        # self.setText(0, '   ')
        #self.setIcon(0, self._get_config_icon())

        w = QtWidgets.QWidget(tree)
        lo = QtWidgets.QHBoxLayout()
        lo.setContentsMargins(2, 2, 2, 2)
        w.setLayout(lo)

        b = QtWidgets.QPushButton('[%s]' % (self._label,), w)
        b.clicked.connect(self.run_action)
        icon = self._get_config_icon()
        if icon is not None:
            b.setIcon(icon)
        w.layout().addWidget(b, 100)

        actions_menu = ObjectActionsMenu(self.session, w, tree.run_action)
        w.layout().addWidget(actions_menu)
        actions_menu.load_actions(self.oid)

        summary = ObjectSummary(self.session, w)
        summary.load_summary(self.oid)
        w.layout().addWidget(summary)

        w.layout().addStretch(100)

        tree.setItemWidget(self, 1, w)

    def build_children(self):
        # no child browsing on actions.
        return


class ParamField(FlowField):

    def _get_value_and_choices(self):
        value = self._get_value()
        choices = self.session.cmds.Flow.get_value_choices(self.oid)
        return value, choices

    def _get_value(self):
        return self.session.cmds.Flow.get_value(self.oid)

    def _set_value(self, new_value):
        self.session.cmds.Flow.set_value(
            self.oid, new_value
        )

    def _get_icon_for(self, text):
        first_word = text.split(' ', 1)[0]
        icon_ref = ('icons.flow', 'status_' + first_word)
        try:
            icon = resources.get_icon(icon_ref, self.treeWidget())
        except resources.NotFoundError as err:
            return None
        return icon

    def set_read_only(self):
        self._editor.configure(self._get_value, None)

    def build(self):
        # self.setTextAlignment(0, QtCore.Qt.AlignCenter|QtCore.Qt.AlignRight)
        self.setFlags(QtCore.Qt.ItemIsEnabled)  # not selectable

        tree = self.treeWidget()

        self.setText(0, self._label)
        self.setIcon(0, self._get_config_icon())

        w = QtWidgets.QWidget(tree)
        lo = QtWidgets.QHBoxLayout()
        lo.setContentsMargins(0, 1, 0, 1)
        w.setLayout(lo)

        editor_type = self.ui_config.get('editor_type', None)
        editor_options = self.ui_config.get('editor_options', {})
        self._editor = editor_factory().create(
            w, editor_type, editor_options
        )
        getter = self._get_value
        if self._editor.needs_choices():
            getter = self._get_value_and_choices
        self._editor.configure(getter, self._set_value, self._get_icon_for)
        self._editor.set_editable(self.ui_config.get('editable', True))

        w.layout().addWidget(self._editor, 100)

        actions_menu = ObjectActionsMenu(self.session, w, tree.run_action)
        w.layout().addWidget(actions_menu)
        actions_menu.load_actions(self.oid)

        w.layout().addStretch()

        tree.setItemWidget(self, 1, w)
        self._editor.update()

    def update_content(self):
        self._editor.update()

# class TopFlowField(FlowField):

#     def build(self):
#         self.setFlags(QtCore.Qt.ItemIsEnabled)
#         #self.setFlags(QtCore.Qt.NoItemFlags)

#         self.setText(0, self.oid)
#         tree = self.treeWidget()

#         tree.setFirstItemColumnSpanned(self, True)
#         self.build_children()
#         self.setExpanded(True)
#         return
#         # COL 0

#         w = QtWidgets.QWidget(tree)
#         lo = QtWidgets.QHBoxLayout()
#         #lo.setContentsMargins(0, 0, 0, 0)
#         lo.setSpacing(0)
#         w.setLayout(lo)

#         b = QtWidgets.QToolButton(tree)
#         b.setText('<')
#         lo.addWidget(b)

#         b = QtWidgets.QToolButton(tree)
#         b.setProperty('hide_arrow', True)
#         b.setText('*')
#         b.setPopupMode(b.InstantPopup)
#         for oid in ('/Home', '/Home/projects'):
#             a = QtWidgets.QAction(oid, b)
#             a.triggered.connect(lambda t=tree, oid=oid: t.goto(oid))
#             b.addAction(a)
#         lo.addWidget(b)

#         b = QtWidgets.QToolButton(tree)
#         b.setText('>')
#         lo.addWidget(b)

#         tree.setItemWidget(self, 0, w)

#         # COL 1
#         self.setText(1, self.oid)


class FlowForm(FormTree):

    def __init__(self, view, parent):
        super(FlowForm, self).__init__(parent)
        self.view = view

    def build_children(self, parent_item):
        self._build(parent_item.oid, parent_item)

    def build_roots(self, oid):
        self._build(oid, self)

    def _build(self, oid, parent_item):
        see_all = False

        session = self.view.session

        relations, mapped_names = session.cmds.Flow.ls(oid)
        for (
            relation_name, relation_type,
            is_action, is_map, ui_config,
        ) in relations:
            if not see_all and relation_name.startswith('_'):
                continue

            related_oid = oid + '/' + relation_name

            if is_action:
                ActionField(parent_item, session, related_oid, ui_config)

            elif is_map:
                MapField(parent_item, session, related_oid, ui_config)

            elif relation_type in ('Param', 'Computed'):
                field = ParamField(parent_item, session,
                                   related_oid, ui_config)
                if relation_type == 'Computed':
                    field.set_read_only()
                field.update_content()

            elif relation_type == 'Child':
                ObjectField(parent_item, session, related_oid, ui_config)

            else:
                raise ValueError(
                    'Unsupported relation %r under %r' % (relation_type, oid)
                )

    def open(self, oid):
        self.view.open(oid)

    def goto(self, oid):
        self.view.goto(oid)

    def run_action(self, action_oid):
        self.view.run_action(action_oid)
