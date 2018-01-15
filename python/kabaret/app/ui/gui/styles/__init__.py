
from __future__ import print_function

import platform

_STYLE_VALUES = {}


def apply_default_style(widget=None):
    # tmp until there's a way to configure this at studio level:
    if 1 or platform.system() not in ('Darwin', 'Linux'):
        #print('Default Style is "dark"')
        from . import dark
        style = dark
    else:
        #print('Default Style is "neonative"')
        from . import neonative
        style = neonative

    set_default_style_values()
    style.apply(widget)


def get_style_value(group, name, default=None):
    global _STYLE_VALUES
    return _STYLE_VALUES.get(group, {}).get(name, default)


def get_style_values(group):
    global _STYLE_VALUES
    return dict(_STYLE_VALUES.get(group, {}))


def set_style_values(group, values):
    '''
    Update some values in the given style group.
    The values argument must be a dict.
    '''
    global _STYLE_VALUES
    _STYLE_VALUES.setdefault(group, {})
    _STYLE_VALUES[group].update(values)


def set_default_style_values():
    '''
    Initialize all style values to a decent default.
    '''
    set_style_values(
        'token_colors',
        {
            # Statuses
            'OOP': '#555',
            'NYS': '#AAA',
            'WAIT': '#AAA',
            'INV': '#088',
            'WIP': '#848',
            'RVW': '#A80',
            'RTK': '#808',
            'APP': '#080',
            'DONE': '#080',
            'FIN': '#080',

            # Common values
            None: '#F00',
            True: '#080',
            False: '#800',
        }
    )

    # set_style_values(
    #     'node_colors',
    #     {
    #         'CHILD': (200, 200, 200),
    #         'ONE': (128, 128, 200),
    #         'MANY': (128, 128, 200),
    #         'PROC': (128, 200, 200),
    #     }
    # )

    set_style_values(
        'value_editor_stylesheets',
        {
            'COMPUTED': 'QWidget { border-color: #004444 }',
            'LINKED': 'QWidget { border-color: #000044 }',
            'EDITABLE': '',
            'VOLATILE': 'QWidget{ border-color: #555555 }',
            'EDITING': 'QWidget { border-color: #555522 }',
            'BUSY': 'QWidget { border-color: #775522 }',
            'ERROR': 'QWidget { color: #FF2222 }',
        }
    )

    set_style_values(
        'revision_colors',
        {
            'pending': '#550055',
            'my_pending': '#005555',
            'w': '#555555',
            'r': None,
        }
    )
