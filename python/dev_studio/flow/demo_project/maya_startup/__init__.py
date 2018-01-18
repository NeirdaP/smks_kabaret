

import os, sys

from kabaret.app.ui.gui.embedded import MayaEmbeddedSession


class MyStudioMayaSession(MayaEmbeddedSession):

    pass


def install_kabaret():
    print('ACTUAL INSTALL')

    host = os.environ['KABARET_HOST']
    port = os.environ['KABARET_PORT']
    cluster_name = os.environ['KABARET_CLUSTER_NAME']

    session = MyStudioMayaSession(session_name="MyStudioMaya")
    session.cmds.Cluster.connect(host, port, cluster_name)
    session.start()
    sys.kabaret_session = session   # What... Yes I can :p
 
