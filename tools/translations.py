dictionary: dict[str, str] = dict()

dictionary["ToolPanel.label"] = "Armature tools"
dictionary["ToolPanel.category"] = "ARMATURE_TOOLS"

verbose = True

def t(phrase: str, *args, **kwargs):
    # Translate the given phrase into Blender's current language.
    output = dictionary.get(phrase)
    if output is None:
        if verbose:
            print('Warning: Unknown phrase: ' + phrase)
        return phrase

    return output.format(*args, **kwargs)
