"""Host implementations available through Vertex's native() constructor.

Registry names are the interface. Another host, such as Go, can supply the
same operations without changing Vertex source. Wrappers adapt host types
and results where necessary; no Python expressions are evaluated here.
"""
import math
import random
    #to use my random for my ugly print
from file_io import read, write, read_json, write_json


def require_number(value):
    if type(value) not in (int, float):
        raise TypeError("Expected a Vertex number")
    return value


def sqrt(value):
    return math.sqrt(require_number(value))


def hypot(a, b):
    return math.hypot(require_number(a), require_number(b))

def _display(value):
    # Match how Vertex already shows a value on its own: strings and stuff
    from evaluator import vertex_repr
    if type(value) is str:
        return value
    if type(value) is bool:
        return "true" if value else "false"
    if value is None:
        return "null"
    if type(value) is list or type(value) is dict:
        return vertex_repr(value)
    return str(value)



def pretty_print(first, second):
    # Two expressions per call, one per line, with a blank line after
    # the pair so theyre a block
    print(_display(first))
    print(_display(second))
    print()


def ugly_print(first, second):
    # No spaces anywhere: strip every space, tab and newline/break at random
    text = (_display(first) + _display(second)).replace(" ", "")
    text = text.replace("\t", "").replace("\n", "")
    if not text:
        print()
        return
    cut = random.randint(0, len(text))
    print(text[:cut])
    print(text[cut:])
 
NATIVE_FUNCTIONS = {
    "math.sqrt": sqrt,
    "math.hypot": hypot,
    "io.read": read,
    "io.write": write,
    "io.readJSON": read_json,
    "io.writeJSON": write_json,
    #added my two print functions to native functions
    "io.prettyPrint": pretty_print,
    "io.uglyPrint": ugly_print,
}


def register_native(name, implementation):
    """Connect a registry name to a Python callable before loading Vertex code."""
    if type(name) is not str or not name:
        raise TypeError("Native name must be a nonempty string")
    if not callable(implementation):
        raise TypeError("Native implementation must be callable")
    NATIVE_FUNCTIONS[name] = implementation

