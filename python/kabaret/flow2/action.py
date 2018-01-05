'''

    kabaret.flow2.action

    Defines the Action class, an object on which application commands can call the run() method
    to execute some code.
    The return value of run() dictates some application behavior (see Action.run() doc).
    
    Defines the DropAction class, an object used to handle drops on ConnectAction parent. 
    (NB: it is not a subclasse of Action and wont show up in GUIs)

'''

from .object import Object
from .relations import SessionParam
 


class Action(Object):

    ICON = 'action'

    SHOW_IN_PARENT_INLINE = True # does this action shows in parent's inline GUI ?
    SHOW_IN_PARENT_DETAILS = True # does this action shows in parent's detailed GUI ?

    message = SessionParam().editor('textarea', wrap=True).ui(editable=False) #FIXME: this should not be stored in value store (should be memory value)

    @classmethod
    def get_result(cls, close=None, refresh=None, goto=None):
        '''
        The value returned by run(button) will be inspected by callers to 
        decide how they should react.
        This helper class method will generate a result matching its args:
            close:
                Prevent the action dialog to be closed when set to False
            refresh:
                Force a reload of the parent page avec dialog close
                (This really should not be needed thanks to touch() calls...)
            goto:
                Force the caller to load the given oid page.
            next:
                Force the dialog to not close but load the ui for the action
                with the given oid.
                This is the way to implement "Wizard Pages"

        '''
        ret = {}
        if close is not None:
            ret['close'] = close and True or False
        if refresh is not None:
            ret['refresh'] = refresh and True or False
        if goto is not None:
            ret['goto'] = goto
        return ret

    def get_buttons(self):
        '''
        Returns a list of string suitable as the 'button' argument for a call to self.run().

        Return an empty list to tell the GUI that no dialog is needed for this action. 
        Then run(None) will be called.

        NB: If the action cannot run, you should set a desciption why in self.message
        and return ['Cancel']. This is far better than returning none and let run() decide to do
        nothing since the user will not have a clear feedback showing that nothing happened...
        '''
        return ['Run']

    def run(self, button):
        '''
        The return value should be None or the return value of a self.get_result() call.
        GUI will inspect the returned dict and act upon it.
        '''
        self.message.set('This is an abstract action and it cannot be used.')
        return self.get_result(close=False)

class ConnectAction(Object):
    '''
    Subclasses will want to overwrite:
        - accepts: return True if this can handle the given object.
        - action_label: return the label to show in GUI when using this on the given object.
        - run: to do the job.
    
    Those method receive a source parameter which is a dict with optional key/values:
        'oid': the oid to connect
        'Object': the Object to connect (should be the one pointed by the 'oid' key)
        'files': a list of filenames
    '''

    def accepts(self, source):
        return True

    def action_label(self, source):
        return 'Drop here'

    def run(self, source):
        raise NotImplementedError()

