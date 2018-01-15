
from __future__ import print_function

from qtpy import QtWidgets


class Style(object):

    def __init__(self, name):
        super(Style, self).__init__()
        StylesManager.get().register_style(name, self)

    def apply(self, widget=None):
        raise NotImplementedError()


class StylesManager(object):

    _THE = None

    @classmethod
    def get(cls):
        return cls._THE

    def __init__(self):
        if self.__class__._THE is not None:
            raise Exception('The StylesManager is a singleton, you cant instantiate another one.')
        self.__class__._THE = self
        super(StylesManager, self).__init__()
        self._styles = {}
        self._default_style_name = None

    def register_style(self, name, style, set_default=True):
        self._styles[name] = style
        if set_default or self._default_style_name is None:
            self._default_style_name = name

    def get_style(self, name):
        return self._styles[name]

    def apply_default_style(self, widget=None):
        if self._default_style_name is None:
            raise Exception('No style registered !')
        self.apply_style(self._default_style_name, widget)

    def apply_style(self, style_name, widget=None):
        style = self.get_style(style_name)
        print(style)
        style.apply(
            widget or QtWidgets.QApplication.instance()
        )

StylesManager() # instanciate the singleton.


