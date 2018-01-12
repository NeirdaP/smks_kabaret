
import sys

from kabaret.app.ui import gui

from .icons import gui as _ # register our icons.gui resourses
from .icons import flow as _  # register our icons.flow resourses


class MyStudioGUISession(gui.KabaretStandaloneGUISession):

    pass


if __name__ == '__main__':
    argv = sys.argv[1:]  # get ride of first args wich is script filename
    host, port, cluster_name, session_name = MyStudioGUISession.parse_command_line_args(
        argv
    )
    session = MyStudioGUISession(session_name=session_name)
    session.cmds.Cluster.connect(host, port, cluster_name)
    session.start()
    session.close()
 