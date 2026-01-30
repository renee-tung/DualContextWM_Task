import pickle

def filter_picklable(d, name="dict"):
    """Return a copy of dict `d` containing only picklable values."""
    """Make WindowsPath picklable by converting to str first."""
    safe = {}
    for k, v in d.items():
        if isinstance(v, type(__import__('pathlib').WindowsPath())):
            v = str(v)
        try:
            pickle.dumps(v)
            safe[k] = v
        except Exception as e:
            pass
            # print(f"[skip] {name}[{k!r}] (type {type(v)}) not picklable: {e}")
    return safe