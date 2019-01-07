
import os
import six
import getpass

from qtpy import QtWidgets, QtCore, QtGui

from .widget_view import ToolBarView

class ClickLabel(QtWidgets.QLabel):

    def __init__(self, on_click, *args, **kwargs):
        super(ClickLabel, self).__init__(*args, **kwargs)
        self._on_click = on_click

    def mousePressEvent(self, event):
        self._on_click()

class SessionInfoToolBar(ToolBarView):

    def __init__(self, *args, **kwargs):
        super(SessionInfoToolBar, self).__init__(*args, **kwargs)
        
        self._show_event_details = False
        self.event_count = 0
        self._last_event = None

        self.user_label = QtWidgets.QLabel(self)
        self.addWidget(self.user_label)

        stretch = QtWidgets.QWidget(self)
        stretch.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding,
            QtWidgets.QSizePolicy.Preferred,
        )
        self.addWidget(stretch)

        self.events_label = ClickLabel(self._on_events_label_click, self)
        self.addWidget(self.events_label)

        self.update_user_label()
        self.update_events_label()

    def _on_events_label_click(self):
        self._show_event_details = not self._show_event_details
        self.update_events_label()

    def update_user_label(self):
        title = '<b><font size=+5>{}</font></b> - {}[{}]'.format(
            getpass.getuser(),
            self.session.session_name() or 'Kabaret Studio',
            self.session.cmds.Cluster.get_cluster_name(),
        )
        self.user_label.setText(title)
        
        self.setToolTip('<b>Session ID:</b> {}<br><b>Connection:</b> {}'.format(
                self.session.session_uid(),
                ' - '.join(self.session.cmds.Cluster.get_connection_info())
            )
        )


    def update_events_label(self):
        if self._show_event_details and self._last_event is not None:
            label = '<b>[{0:04d}]</b> {1[0]} {1[1]}'.format(self.event_count, self._last_event)
        else:
            label = '<b>[{0:04d}]</b>'.format(self.event_count)

        self.events_label.setText(label)

    def receive_event(self, event_type, data):
        self.event_count += 1
        self._last_event = (event_type, data)
        self.update_events_label()
