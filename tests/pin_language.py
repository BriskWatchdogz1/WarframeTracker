"""Imported by every test script before anything of the program: the tests
compare the English interface, whatever the machine is set to. The second
variable does the same for what falls back to the system's language (the
game's, when its log names none).

It also gives the script its own temporary folder, removed at exit
(`own_tmp`): this is the one import every test script already has first."""
import os

import own_tmp  # noqa: F401  one temporary folder, removed when the script ends

os.environ["WFT_UI_LANGUAGE"] = "en"
os.environ["LANGUAGE"] = "en"
