import time

from kabaret.flow2 import (
    values,
    Object, Map, Action, ConnectAction,
    ChoiceValueSetAction, ChoiceValueSelectAction,
    Child, Parent, Computed, Connection,
    Param, IntParam, BoolParam, HashParam,
    Label,
)


class MyChoices(values.ChoiceValue):

    CHOICES = ['WIP', 'RVW', 'RTK', 'DONE']


class MyMultiChoices(values.ChoiceValue):

    CHOICES = ['WIP', 'RVW', 'RTK', 'DONE']
    STRICT_CHOICES = False


class EditorsGroup(Object):

    doc = Label(
        '<HR><H2>'
        'Every relation can have its GUI representation configured:'
        '</H2>'
        '<pre>\n'
        '    class MyObject(Object):\n'
        '        my_child = Child(MyChild).ui(hidden=True, label="The Child", group="Group Name")'
        '</pre>\n'
        '<H2>'
        'Additionnaly to the group, label and visibility, you can control<br>'
        'which "Editor" is used when the related Object is a Value.<br>'
        'Here are examples of the default available editors.'
    )

    bool_doc = Label(
        '<HR><H2>'
        'The <u>bool</u> displays a check box'
        '</H2>'
        'Options are:'
        '<ul>'
        '   <li>tru_text (str)</li>'
        '   <li>false_text (str)</li>'
        '   <li>read_only (bool)</li>'
        '   <li>enabled (bool)</li>'
        '   <li>tooltip (str)</li>'
        '</ul>'
        '<br>'
    )
    bool_value = BoolParam(False)  # default editor is 'bool' for BoolValue
    bool_value_with_text = Param(False).ui(
        editor='bool',
        true_text='This is True', false_text='This is False'
    )  # you can use the 'bool' editor even if not BoolValue

    choice_doc = Label(
        '<HR><H2>'
        'The <u>choice</u> displays a choice menu'
        '</H2>'
        'Options are:'
        '<ul>'
        '   <li>sorted (bool)</li>'
        '   <li>read_only (bool)</li>'
        '   <li>enabled (bool)</li>'
        '   <li>tooltip (str)</li>'
        '</ul>'
        '<br>'
    )
    # defaut editor id 'choice' for ChoiceValue
    choice_value = Param('WIP', MyChoices)

    text_choice_doc = Label(
        '<H3>'
        'You can still use another editor if you prefer'
    )
    text_choice_value = Param('WIP', MyChoices).ui(editor='python')

    multichoice_doc = Label(
        '<HR><H2>'
        'The <u>multichoice</u> editor let you select more than one choice</h2>'
        'Options are:'
        '<ul>'
        '   <li>sorted (bool)</li>'
        '   <li>read_only (bool)</li>'
        '   <li>enabled (bool)</li>'
        '   <li>tooltip (str)</li>'
        '</ul>'
        '<br>'
    )
    multichoice = Param(['WIP'], MyMultiChoices).ui(
        editor='multichoice', tooltip='Select one or more item in this awesome list !'
    )

    textarea_doc = Label(
        '<HR><H2>'
        'The <u>textarea</u> editor shows multiple lines of text, and can be resized<br>'
        'with the middle button.<br>'
        '</H2>'
        'Options are:'
        '<ul>'
        '   <li>html (bool)</li>'
        '   <li>read_only (bool)</li>'
        '   <li>enabled (bool)</li>'
        '   <li>tooltip (str)</li>'
        '</ul>'
        '<br>'
    )
    textarea = Param('This\nIs\nMultiline\nEditable').ui(
        editor='textarea',
        tooltip='This text is editable, hit "Apply" to save.'
    )
    read_only_textarea = Param('This\nIs\nMultiline\n-NOT Editable !').ui(
        editor='textarea',
        read_only=True,
        tooltip='This text is not editable... (read_only=True)'
    )

    password = Param("").ui(editor="password")

    date = Param(time.time()).ui(editor="datetime")
