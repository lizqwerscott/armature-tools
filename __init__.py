# MIT License

ARMATURE_TOOLS_VERSION = "0.1.0"

import os
import sys

import pathlib

from importlib.util import find_spec

# Check if cats is reloading or started fresh
if "bpy" not in locals():
    import bpy
    is_reloading = False
else:
    is_reloading = True

# Load or reload all cats modules
if not is_reloading:
    # This order is important
    from . import tools
    from . import ui
else:
    import importlib
    importlib.reload(tools)
    importlib.reload(ui)

from .tools import translations
from .tools.translations import t

def register():
    print("\n### Loading Armature Tools...")

    # Load all classes
    count = 0
    for cls in tools.register.__bl_classes:
        try:
            bpy.utils.register_class(cls)
            count += 1
        except ValueError:
            pass

    if count < len(tools.register.__bl_classes):
        print('Skipped', len(tools.register.__bl_classes) - count, 'Armature Tools classes.')


    print("### Loaded Armature Tools successfully!\n")


def unregister():
    print("### Unloading Armature Tools...")

    # Unload all classes in reverse order
    count = 0
    for cls in reversed(tools.register.__bl_classes):
        try:
            bpy.utils.unregister_class(cls)
            count += 1
        except ValueError:
            pass
        except RuntimeError:
            pass

    print('Unregistered', count, 'Armature Tools classes.')

    print("### Unloaded Armature Tools successfully!\n")


if __name__ == '__main__':
    register()
