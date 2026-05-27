if "bpy" not in locals():
    import bpy
    from . import register
    from . import translations
else:
    import importlib
    importlib.reload(register)
    importlib.reload(translations)
