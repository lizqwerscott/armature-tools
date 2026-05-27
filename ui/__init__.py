if "bpy" not in locals():
    import bpy
    from . import main
    from . import test
else:
    import importlib
    importlib.reload(main)
    importlib.reload(test)
