
from __future__ import print_function

from qtpy import QtWidgets, QtCore

from ...icons import flow  # noqa # to be sure flow icons are registered.

from ..view import View
from .flow_form import FlowForm
from .navigator import Navigator
from .navigation_control import (
    NavigationOIDControls,
    NavigationHistoryControls
)
from .script_line import ScriptLine


class PreventDialogAcceptOnEnter(QtCore.QObject):

    def eventFilter(self, obj, evt):
        if evt.type() == QtCore.QEvent.KeyPress:
            key = evt.key()
            if key == QtCore.Qt.Key_Enter or key == QtCore.Qt.Key_Return:
                print('NO DIALOG ACCEPT!')
                return True  # mark the event as handled
        return False


class FlowPage(QtWidgets.QWidget):

    def __init__(self, parent, view, start_oid, root_oid):
        super(FlowPage, self).__init__(parent)

        self.view = view
        self.session = view.session

        self._navigator = Navigator(
            self.session, root_oid, start_oid
        )
        self._navigator.set_create_view_function(view.create_view)

        self.nav_ctrl = NavigationHistoryControls(self, self._navigator)
        self.nav_oid = NavigationOIDControls(self, self._navigator)

        self.form = FlowForm(self, self)

        top_layout = QtWidgets.QHBoxLayout()

        top_layout.addWidget(self.nav_ctrl)
        top_layout.addWidget(self.nav_oid, 100)

        lo = QtWidgets.QVBoxLayout()
        lo.addLayout(top_layout)
        lo.setContentsMargins(0, 0, 0, 0)
        self.setLayout(lo)
        lo.addWidget(self.form, 100)

        self._navigator.add_on_current_changed(self.refresh)

    def open(self, oid):
        self._navigator.goto(oid, new_view=True)

    def goto(self, oid):
        # TODO: handle new view ?
        self._navigator.goto(oid)

    def run_action(self, action_oid):
        # TODO: dialog to edit value and select a button
        # self.session.cmds.Flow.run_action(action_oid, button=None)

        dialog = QtWidgets.QDialog(self)
        dialog.setWindowTitle(action_oid)
        dialog.installEventFilter(PreventDialogAcceptOnEnter())

        dialog.setLayout(QtWidgets.QVBoxLayout())

        page = self.__class__(self, self.view, action_oid, action_oid)

        # form_w.set_editor_factory(self.editor_factory())
        # form_w.group_relations = self.group_relations
        # form_w.show_geek_tooltip = self.show_geek_tooltip
        # form_w.set_show_hidden_members(self._show_hidden_members)
        # form_w.set_show_protected_members(self._show_protected_members)
        # form_w.set_show_ref_by(self._show_ref_by)
        # form_w.set_close_if_dialog(lambda f=form_w: f.parentWidget().close())
        # form_w.set_on_action_goto_callback(self.goto)

        def on_dialog_close(result, page=page, oid=action_oid):
            print('......> CLOSING ACTION DIALOG', action_oid)
        dialog.finished.connect(on_dialog_close)

        dialog.layout().addWidget(page)
        dialog.layout().addStretch(100)
        dialog.show()
        page.refresh()

    def clear(self):
        self.form.clear()

    def refresh(self):
        oid = self._navigator.current_oid()
        view_title = self.session.cmds.Flow.get_source_display(oid)
        self.view.set_view_title(view_title)

        self.clear()

        self.nav_oid.update()
        self.nav_ctrl.update()

        oid = self._navigator.current_oid()
        self.form.build_roots(oid)

    def receive_event(self, event, data):
        # print('   --- FlowPage got event', event, data)
        if event == 'flow_touched':
            oid = data['oid']
            root = self.form.invisibleRootItem()
            for i in range(root.childCount()):
                item = root.child(i)
                item.on_touch_event(oid=oid)


class FlowView(View):

    @classmethod
    def view_type_name(cls):
        return 'Flow'

    def __init__(
        self, session, main_window_manager, parent, oid=None, root_oid=None
    ):
        self._start_oid = oid
        self._root_oid = root_oid
        super(FlowView, self).__init__(session, main_window_manager, parent)

    def _build(
        self,
        top_parent, top_layout, main_parent, header_parent, header_layout
    ):
        self.add_header_tool('*', '*', 'Duplicate View', self.create_view)

        self.view_menu.setTitle('Options')
        self.view_menu.addAction('Group Relation')
        self.view_menu.addAction('Show Hidden Relation')
        self.view_menu.addAction('Create New View')
        self.view_menu.addSeparator()
        self.view_menu.addAction('Activate DEV Tools',
                                 self._activate_dev_tools)

        self.script_line = ScriptLine(top_parent, self)
        self.script_line.hide()

        top_layout.addWidget(self.script_line, 100)

        self.page = FlowPage(
            main_parent, self, self._start_oid, self._root_oid
        )

        lo = QtWidgets.QVBoxLayout()
        lo.setContentsMargins(0, 0, 0, 0)
        lo.addWidget(self.page)
        self.page.show()

        main_parent.setLayout(lo)

        self.page.refresh()

    # def xx_build(
    #     self,
    #     top_parent, top_layout, main_parent, header_parent, header_layout
    # ):

    #     self.add_header_tool('*', '*', 'Duplicate View', self.create_view)

    #     self.view_menu.setTitle('Options')
    #     self.view_menu.addAction('Group Relation')
    #     self.view_menu.addAction('Show Hidden Relation')
    #     self.view_menu.addAction('Create New View')
    #     self.view_menu.addSeparator()
    #     self.view_menu.addAction('Activate DEV Tools',
    #                              self._activate_dev_tools)

    #     self._navigator = Navigator(
    #         self.session, self._root_oid, self._start_oid
    #     )
    #     self._navigator.set_create_view_function(self.create_view)

    #     self.nav_ctrl = NavigationHistoryControls(top_parent, self._navigator)
    #     self.nav_oid = NavigationOIDControls(top_parent, self._navigator)
    #     self.script_line = ScriptLine(top_parent, self)
    #     self.script_line.hide()

    #     top_layout.addWidget(self.nav_ctrl)
    #     top_layout.addWidget(self.nav_oid, 100)
    #     top_layout.addWidget(self.script_line, 100)

    #     lo = QtWidgets.QVBoxLayout()
    #     lo.setContentsMargins(0, 0, 0, 0)
    #     main_parent.setLayout(lo)

    #     self.form = FlowForm(self, main_parent)
    #     lo.addWidget(self.form)

    #     self._navigator.add_on_current_changed(self.refresh)

    #     self.refresh()

    def toggle_script_line(self):
        self.script_line.setVisible(not self.script_line.isVisible())

    def reload_projects(self):
        self.session.cmds.Flow.flush_projects()
        self.refresh()

    def _activate_dev_tools(self):
        dev_menu = self.menubar.addMenu('[DEV]')
        dev_menu.addAction('Toggle Script Line', self.toggle_script_line)
        dev_menu.addSeparator()
        dev_menu.addAction('Reload Projects Definition', self.reload_projects)
        self.toggle_script_line()

    def create_view(self, oid=None):
        if oid is None:
            oid = self.page._navigator.current_oid()
        self.duplicate_view(oid=oid)

    # def open(self, oid):
    #     self._navigator.goto(oid, new_view=True)

    # def goto(self, oid):
    #     # TODO: handle new view ?
    #     self._navigator.goto(oid)

    # def run_action(self, action_oid):
    #     # TODO: dialog to edit value and select a button
    #     self.session.cmds.Flow.run_action(action_oid, button=None)

    # def clear(self):
    #     self.form.clear()

    # def refresh(self):
        # self.clear()

        # self.nav_oid.update()
        # self.nav_ctrl.update()

        # oid = self._navigator.current_oid()
        # view_title = self.session.cmds.Flow.get_source_display(oid)
        # self.set_view_title(view_title)
        # self.form.build_roots(oid)

    def receive_event(self, event, data):
        # print('   --- FlowView got event', event, data)
        if event == 'flow_touched':
            self.page.receive_event(event, data)
            # oid = data['oid']
            # root = self.form.invisibleRootItem()
            # for i in range(root.childCount()):
            #     item = root.child(i)
            #     item.on_touch_event(oid=oid)
