

from kabaret import flow


class DOAction(flow.Action):

    def allow_context(self, context):
        return context and context.endswith('.details')

    def needs_dialog(self):
        return False

class DetailOnlyActions(flow.Object):

    label = flow.Label(
        'All actions here only show on this Object details. '
        '(there is no action menu next to the Object field name)'
    )
    action_1 = flow.Child(DOAction)
    action_2 = flow.Child(DOAction)
    action_3 = flow.Child(DOAction)


class IOAction(flow.Action):

    def allow_context(self, context):
        return context and context.endswith('.inline')

    def needs_dialog(self):
        return False

class InlineOnlyActions(flow.Object):

    label = flow.Label(
        'All actions here only show on this Object inline. '
        '(there is no action menu inside the Object)'
    )

    action_1 = flow.Child(IOAction)
    action_2 = flow.Child(IOAction)
    action_3 = flow.Child(IOAction)


class DAIAction(flow.Action):

    def allow_context(self, context):
        return True

    def needs_dialog(self):
        return False

class DetailAndInlineActions(flow.Object):

    label = flow.Label(
        'All actions here are visible inline and in details. '
    )

    action_1 = flow.Child(DAIAction)
    action_2 = flow.Child(DAIAction)
    action_3 = flow.Child(DAIAction)


class InGridAction(flow.Action):

    def allow_context(self, context):
        return context and context.startswith('InGrid')

    def needs_dialog(self):
        return False

class InGridRowAction(InGridAction):

    def allow_context(self, context):
        return context == 'InGrid.row'

class InGridColumnAction(InGridAction):

    def allow_context(self, context):
        return context == 'InGrid.column'

class InGridCellAction(InGridAction):

    def allow_context(self, context):
        return context == 'InGrid.cell'

class InGridOnlyActions(flow.Object):

    label = flow.Label(
        'Actions here are only visible inside a InGid view. '
        'You will need to have <i>kabaret.ingrid</i> extension installed to test this.<br>'
        '(Drop this group on a InGrid view to load it)<br>'
        'Some are only visible in grid headers, some in grid cells.'
    )
    row_only_action = flow.Child(InGridRowAction)
    column_only_action = flow.Child(InGridColumnAction)
    cell_action = flow.Child(InGridCellAction)
    ingrid_action = flow.Child(InGridAction)

    sep = flow.Separator()  # there's a layout bug, this is a workaround

class ActionContextGroup(flow.Object):

    detail_only_actions = flow.Child(DetailOnlyActions)
    inline_only_actions = flow.Child(InlineOnlyActions)
    detail_and_inline_actions = flow.Child(DetailAndInlineActions)
    ingrid_only_actions = flow.Child(InGridOnlyActions)


