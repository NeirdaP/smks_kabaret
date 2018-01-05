
from ...session import KabaretSession

from .widgets.main_window import MainWindowManager, QtCore


class KabaretEmbeddedGUISession(KabaretSession):

    def __init__(
            self,
            main_window,
            session_name='Standalone',
            tick_every_ms=100
    ):
        super(KabaretEmbeddedGUISession, self).__init__(session_name)
        self.main_window_manager = MainWindowManager(
            self, main_window, embed_mode=True
        )
        self.tick_every_ms = tick_every_ms

    def start(self):
        timer = QtCore.QTimer(self.main_window_manager.main_window)
        timer.timeout.connect(self.tick)
        timer.start(self.tick_every_ms)

    def register_view_types(self):
        '''
        Subclasses can register view types here.
        '''
        pass
