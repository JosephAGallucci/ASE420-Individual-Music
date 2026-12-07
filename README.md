Sequence

**Setup**
---
You will need:
Python (sdk 3.13)
uv
pygame-ce

Inside the repository is a script called 'run\_uv.sh'. This script should establish the virtual environment and install the dependencies. If this script does not work, the terminal commands are as follows:


```
uv init --bare
uv venv
uv add pygame-ce
uv run src/main_sequence.py
```
If you just want to run the application and have already established the virtual environment, type this command into the terminal:
```
uv run src/main_sequence.py
```

**How to Use Sequence**
---
Click on either the top sequence or the bottom sequence to edit them. Pressing up or down will change the note.

Click off of either sequence to apply your changes. You can also adjust your tempo in this mode.