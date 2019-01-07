'''
    This module defines the ViewMixin which must be used by all "View", ui or gui...
'''

import six

import uuid

class ViewMixin(object):

    @classmethod
    def view_type_name(cls):
        return cls.__name__

    def __init__(self, session, view_id=None):
        super(ViewMixin, self).__init__()

        self.session = session
        self._view_id = view_id or str(uuid.uuid4())

        self._view_title = self.view_type_name()
        self._on_view_title_change_callback = None

        self.session.declare_view(self)

    def view_id(self):
        return self._view_id

    def set_on_view_title_change(self, f):
        self._on_view_title_change_callback = f

    def set_view_title(self, title):
        self._view_title = title
        if self._on_view_title_change_callback is not None:
            self._on_view_title_change_callback()

    def view_title(self):
        return self._view_title

    def receive_event(self, event, data):
        raise NotImplementedError()

    def goto_requested(self, requested):
        '''
        This is called when someting (another view, most probably)
        wants to alter this view's content.
        Subclass must implement their specific behavior.
        '''
        raise NotImplementedError()
