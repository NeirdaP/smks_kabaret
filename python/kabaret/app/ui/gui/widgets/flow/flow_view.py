
from __future__ import print_function

from qtpy import QtWidgets

from ...icons import flow  # noqa # to be sure flow icons are registered.

from ..view import View
from .flow_form import FlowForm
from .navigator import Navigator
from .navigation_control import (
    NavigationOIDControls,
    NavigationHistoryControls
)
from .script_line import ScriptLine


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

        self._navigator = Navigator(
            self.session, self._root_oid, self._start_oid
        )
        self._navigator.set_create_view_function(self.create_view)

        self.nav_ctrl = NavigationHistoryControls(top_parent, self._navigator)
        self.nav_oid = NavigationOIDControls(top_parent, self._navigator)
        self.script_line = ScriptLine(top_parent, self)
        self.script_line.hide()

        top_layout.addWidget(self.nav_ctrl)
        top_layout.addWidget(self.nav_oid, 100)
        top_layout.addWidget(self.script_line, 100)

        lo = QtWidgets.QVBoxLayout()
        lo.setContentsMargins(0, 0, 0, 0)
        main_parent.setLayout(lo)

        self.form = FlowForm(self, main_parent)
        lo.addWidget(self.form)

        self._navigator.add_on_current_changed(self.refresh)

        self.refresh()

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
            oid = self._navigator.current_oid()
        self.duplicate_view(oid=oid)

    def open(self, oid):
        self._navigator.goto(oid, new_view=True)

    def goto(self, oid):
        # TODO: handle new view ?
        self._navigator.goto(oid)

    def run_action(self, action_oid):
        # TODO: dialog to edit value and select a button
        self.session.cmds.Flow.run_action(action_oid, button=None)

    def clear(self):
        self.form.clear()

    def refresh(self):
        self.clear()

        self.nav_oid.update()
        self.nav_ctrl.update()

        oid = self._navigator.current_oid()
        view_title = self.session.cmds.Flow.get_source_display(oid)
        self.set_view_title(view_title)
        self.form.build_roots(oid)

    def receive_event(self, event, data):
        # print('   --- FlowView got event', event, data)
        if event == 'flow_touched':
            oid = data['oid']
            root = self.form.invisibleRootItem()
            for i in range(root.childCount()):
                item = root.child(i)
                item.on_touch_event(oid=oid)
