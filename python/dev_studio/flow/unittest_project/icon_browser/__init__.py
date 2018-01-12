from kabaret.flow2 import (
    values,
    Object, Map, Action, ConnectAction,
    ChoiceValueSetAction, ChoiceValueSelectAction,
    Child, Parent, Computed, Connection,
    Param, IntParam, BoolParam, HashParam
)

from kabaret.app import resources


class Icon(Object):

    icon_name = Param().ui(editable=False)


class Icons(Map):

    _icon_folder = Parent()
    _items = Computed()

    @classmethod
    def mapped_type(cls):
        return Icon

    def mapped_names(self):
        return self._items.get().keys()

    def has_mapped_name(self, name):
        return name in self.mapped_names()

    def _get_mapped_info(self, mapped_name):
        return False, None # we dont use object_qualified_type_name

    def _create_mapped(self, name, object_qualified_type_name):
        child = self._create_child(
            name, 
            self.mapped_type()
        )
        real_name = self._items.get()[name]
        child.icon_name.set(real_name)
        return child

    def compute_child_value(self, child_value):
        if child_value == self._items:
            self._items.set(dict(
                [
                ('i_'+n.replace('.', '_').replace('-', '_'), n)
                for n in resources.list_folder(self.folder_name())
                ]
            ))
        
    def folder_name(self):
        return self._icon_folder.folder_name.get()

    def get_icon_ref(self, icon_item):
        folder_name = self.folder_name()
        icon_name = icon_item.icon_name.get()
        return (folder_name, icon_name)

    def columns(self):
        return ['Name', 'Ref']

    def _fill_row_cells(self, row, item):
        row['Name'] = ''
        row['Ref'] = repr((self.folder_name(), item.icon_name.get()))
                    
    def _fill_row_style(self, style, item, row):
        style['icon'] = self.get_icon_ref(item)

class IconFolder(Object):

    folder_name = Param().ui(editable=False)

    icons = Child(Icons)

class IconFolders(Map):

    _items = Computed()

    @classmethod
    def mapped_type(cls):
        return IconFolder

    def mapped_names(self):
        return self._items.get().keys()

    def has_mapped_name(self, name):
        return name in self.mapped_names()

    def _get_mapped_info(self, mapped_name):
        return False, None # we cont use object_qualified_type_name

    def _create_mapped(self, name, object_qualified_type_name):
        child = self._create_child(
            name, 
            self.mapped_type()
        )
        real_name = self._items.get()[name]
        child.folder_name.set(real_name)
        return child

    def compute_child_value(self, child_value):
        if child_value == self._items:
            self._items.set(dict(
                [
                (n.replace('.', '_').replace('-', '_'), n)
                for n in resources.get_folder_names()
                ]
            ))


class IconBrowserGroup(Object):

    folder_names = Child(IconFolders)
