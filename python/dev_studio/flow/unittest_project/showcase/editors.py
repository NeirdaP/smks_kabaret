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

    text_doc = Label(
        '<HR><H2>'
        'By <u>default</u> it displays a text field'
        '</H2>'
        'Options are:'
        '<ul>'
        '   <li>placeholder (str)</li>'
        '   <li>read_only (bool)</li>'
        '   <li>enabled (bool)</li>'
        '   <li>tooltip (str)</li>'
        '</ul>'
    )
    text = Param("").ui(placeholder="Enter your value")

    bool_doc = Label(
        '<HR><H2>'
        'The <u>bool</u> displays a check box'
        '</H2>'
        'Options are:'
        '<ul>'
        '   <li>true_text (str)</li>'
        '   <li>false_text (str)</li>'
        '   <li>read_only (bool)</li>'
        '   <li>enabled (bool)</li>'
        '   <li>tooltip (str)</li>'
        '</ul>'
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
    )
    textarea = Param('This\nIs\nMultiline\nEditable').ui(
        editor='textarea',
        tooltip='This text is editable, hit "Apply" to save.'
    )
    read_only_textarea = Param('This is a html Multiline<br><font color="red">NOT Editable !</font>').ui(
        editor='textarea',
        read_only=True,
        tooltip='This text is not editable... (read_only=True)',
        html=True
    )

    password_doc = Label(
        '<HR><H2>'
        'The <u>password</u> editor shows a text field with password format (hidden characters)<br>'
        '</H2>'
        'Options are:'
        '<ul>'
        '   <li>placeholder (str)</li>'
        '   <li>read_only (bool)</li>'
        '   <li>enabled (bool)</li>'
        '   <li>tooltip (str)</li>'
        '</ul>'
    )
    password = Param("password").ui(editor="password")

    date_doc = Label(
        '<HR><H2>'
        'The <u>datetime</u> editor shows a date with the given format </br>'
        'You can edit the date with a calendar </br>'
        'The value stored is in seconds since epoch'
        '</H2>'
        'Options are:'
        '<ul>'
        '   <li>format (str)</li>'
        '   <li>minimum (seconds since epoch)</li>'
        '   <li>maximum (seconds since epoch)</li>'
        '   <li>read_only (bool)</li>'
        '   <li>enabled (bool)</li>'
        '   <li>tooltip (str)</li>'
        '</ul>'
    )
    date = Param(time.time()).ui(editor="datetime")

    progress_doc = Label(
        '<HR><H2>'
        'The <u>percent</u> editor shows a progress bar<br>'
        '</H2>'
        'Options are:'
        '<ul>'
        '   <li>minimum (float)</li>'
        '   <li>maximum (float)</li>'
        '   <li>read_only (bool)</li>'
        '   <li>enabled (bool)</li>'
        '   <li>tooltip (str)</li>'
        '</ul>'
    )
    progress = Param(75).ui(editor="percent")
