Installation
============


You will need **pip** to install kabaret.
If you don't have it yet:

Download the file `get-pip.py <https://bootstrap.pypa.io/get-pip.py>`_ then run
the following::
	python get-pip.py

That's it.
If you want to know more about pip you can read its 
`documentation <https://pip.pypa.io/en/stable/installing/>`_

As any other package, **Kabaret** can be installed in your python's 
site-package and then used after a simple "`import kabaret`".

This is convenient if you have administrator privileges on your python 
installation, and if you plan on using kabaret as a standard python package.

Chances are that you will need more than that though:

- Installing kabaret at work for personal use may raise access privileges issues.
- Using kabaret embedded in Blender, Maya or any other extended python interpreter raises even more questions.
  (Do they even support pip ?)
- Keeping installation up to date on every station is not a fun task.

The Shared_ installation is often the choice to go unless you're just testing.


Local
-----
The local installation is the most straightforward and can be used to discover Kabaret.
::
	python -m pip install -U kabaret

You can now follow the  `first <./tutorials/demo_show_case.html>`_ tutorial.

Shared
------
A shared installation puts **kabaret** and all its dependencies in a folder of your choice
(most probably one shared across all workstations).
::
	mkdir ./KABARET_INSTALL
	pip install --install-option="--prefix=./KABARET_INSTALL" -U kabaret

In order to use this installation, you will need to either configure your 
PYTHONPATH environment variable::
	set PYTHONPATH=$PYTHONPATH:/path/to/KABARET_INSTALL


Or manage your sys.path before importing kabaret in python
::
	import sys
	sys.path.append(path_to_kabaret_install)

If you use kabaret with several python interpreters (Nuke, Maya, Houdini...), you should
create a separate shared installation for each one to avoid issues regarding compiled bytecode.

Dev
---
clone the repo, follow instructions in cmds/README.txt
