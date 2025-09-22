OPERATORS = set(['+', '-', '*', '^'])

def _normalize(s):
    """Remove all spaces for simpler parsing."""
    return s.replace(' ', '')

def _parse_term(t):
    """Return a normalized term tuple:
       ('var', 'x') | ('const', 'digits') | ('call', 'f')"""
    if t == 'x':
        return ('var', 'x')
    # function call like g(x)
    if '(' in t:              # guaranteed form: <func>(x)
        return ('call', t[:t.index('(')])
    # otherwise it's a constant (string of digits 1..100)
    return ('const', t)

def _split_rhs(rhs):
    """Split RHS '<term1><op><term2>' into (term1_str, op, term2_str)."""
    # The RHS will contain exactly one top-level operator.
    # Since each term is either 'x', digits, or '<f>(x)', scanning left-to-right
    # for the first operator is sufficient.
    for i, ch in enumerate(rhs):
        if ch in OPERATORS:
            return rhs[:i], ch, rhs[i+1:]
    # Should not happen for valid inputs per spec
    return rhs, '', ''

def _parse_definition(def_str):
    """Parse 'f(x)=<t1><op><t2>' into (func, op, term1_tuple, term2_tuple)."""
    s = _normalize(def_str)
    func = s[0]                        # single-letter function name
    # pattern: f(x)=...
    eq_idx = s.index('=')
    rhs = s[eq_idx + 1:]

    t1_str, op, t2_str = _split_rhs(rhs)
    return (
        func,
        op,
        _parse_term(t1_str),
        _parse_term(t2_str)
    )

def construct_forest(Defs):
    """
    Parameter: list[str] of function definitions like 'f(x) = g(x) * x'
    Return   : list of trees (a forest), where each tree is:
               [function, operator, term1_list, term2_list]
    """
    # 1) Parse all definitions into a dictionary.
    #    maps 'f' -> (op, term1_tuple, term2_tuple)
    definitions = {}
    for d in Defs:
        f, op, t1, t2 = _parse_definition(d)
        definitions[f] = (op, t1, t2)

    # 2) Find which functions are referenced by others (to determine roots).
    referenced = set()
    for f in definitions:
        op, t1, t2 = definitions[f]
        for term in (t1, t2):
            if term[0] == 'call':   # ('call', 'g')
                referenced.add(term[1])

    # Root functions are those not referenced by any other function.
    roots = [f for f in definitions.keys() if f not in referenced]

    # 3) Recursively build a tree for a function.
    def term_to_list(term):
        kind, val = term
        if kind == 'var':     # x
            return ['x']
        if kind == 'const':   # digits
            return [val]
        # kind == 'call' -> expand that function as a node
        return build_node(val)

    def build_node(func_name):
        op, t1, t2 = definitions[func_name]
        return [func_name, op, term_to_list(t1), term_to_list(t2)]

    # 4) Build and return the forest.
    forest = [build_node(r) for r in roots]
    return forest

Defs = ["g(x) = x + 20", "h(x) = x * 100", "f(x) = g(x) * x"]
forest = construct_forest(Defs)

print(forest)
