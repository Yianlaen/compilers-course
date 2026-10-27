"""Check the submitted Markdown and DOT trees; Python standard library only."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
MD = (ROOT / "assignment_3.md").read_text()
EPS = "ε"
G1 = {"S": [("A", "B")], "A": [("a", "A"), ("a",)], "B": [("b", "B", "c"), ()]}
G2 = {"S": [("if", "E", "then", "S"), ("if", "E", "then", "S", "else", "S"), ("other",)], "E": [("id",)]}
G3 = {"S": [("0", "S", "0"), ("1", "S", "1"), ("0",), ("1",)]}
G4 = {
    "S": [("id", "(", "A", ")")],
    "A": [("E", "R"), ()], "R": [(",", "E", "R"), ()],
    "E": [("T", "Q")], "Q": [("+", "T", "Q"), ()],
    "T": [("id",), ("num",), ("(", "E", ")")],
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def bounded_language(grammar, limit):
    languages = {head: set() for head in grammar}
    while True:
        old = {head: set(strings) for head, strings in languages.items()}
        for head, bodies in grammar.items():
            for body in bodies:
                for parts in product(*(languages[s] if s in grammar else {s} for s in body)):
                    word = "".join(parts)
                    if len(word) <= limit:
                        languages[head].add(word)
        if old == languages:
            return languages["S"]


def bounded_token_language(grammar, limit):
    """Generate terminal tuples directly, independently of FIRST/FOLLOW."""
    languages = {head: set() for head in grammar}
    while True:
        old = {head: set(words) for head, words in languages.items()}
        for head, bodies in grammar.items():
            for body in bodies:
                prefixes = {()}
                for symbol in body:
                    choices = languages[symbol] if symbol in grammar else {(symbol,)}
                    prefixes = {p + q for p in prefixes for q in choices if len(p) + len(q) <= limit}
                languages[head] |= prefixes
        if languages == old:
            return languages['S']


def accepts(table, word):
    stack, remaining = ['S', '$'], list(word) + ['$']
    while stack != ['$']:
        top, lookahead = stack.pop(0), remaining[0]
        if top in G4:
            rhs = table.get((top, lookahead))
            if rhs is None:
                return False
            stack[:0] = rhs
        elif top == lookahead:
            remaining.pop(0)
        else:
            return False
    return remaining == ['$']


def check_tree(filename, grammar, expected):
    dot = (ROOT / "assignment3/diagrams" / filename).read_text()
    labels = dict(re.findall(r'(n\d+) \[label="([^"]+)"\]', dot))
    children = defaultdict(list)
    for parent, child in re.findall(r'(n\d+) -> (n\d+);', dot):
        children[parent].append(child)
    visited = set()

    def visit(node):
        check(node not in visited, f"Repeated node: {filename}:{node}")
        visited.add(node)
        label = labels[node]
        if label not in grammar:
            check(not children[node], f"Terminal has children: {label}")
            return [] if label == EPS else [label]
        body = tuple(labels[c] for c in children[node])
        check((() if body == (EPS,) else body) in grammar[label], f"Invalid tree production: {label} → {body}")
        return [token for child in children[node] for token in visit(child)]

    check(labels["n0"] == "S", "Wrong tree root")
    check(visit("n0") == expected, f"Wrong tree yield: {filename}")
    check(visited == set(labels), "Unreachable tree nodes")


def tokens(cell):
    cell = cell.replace(r'\texttt{,}', 'PUNCTMARK')
    cell = re.sub(r'\\(?:mathrm|texttt)\{([^}]+)\}', r'\1', cell)
    cell = cell.replace(',', '').replace('PUNCTMARK', ',')
    cell = cell.replace(r'\varepsilon', EPS)
    cell = cell.replace(r'\$', 'ENDMARK').replace('$', '').replace('ENDMARK', '$')
    return re.findall(r'id|num|ε|[A-Z()+,$]', cell)


def main():
    # Confirm that the language checks use the grammars actually written in the answer.
    for block, expected in [
        (re.search(r'\\begin\{aligned\}(.*?)\\end\{aligned\}', MD, re.S).group(1), G1),
        (re.search(r'\$\$(.*?)\$\$', MD.split('## Exercise 3')[1], re.S).group(1), G3),
    ]:
        written = {}
        for production in block.split(r'\\'):
            head, body = production.strip().split(r'\to')
            head = head.replace('&', '').strip()
            written[head] = [tuple(re.findall(r'[A-Zabc01]', rhs.replace(r'\varepsilon', ''))) for rhs in body.split(r'\mid')]
        check(written == expected, 'Written grammar differs from the checked grammar')
    # Exhaustive bounded checks against the language definitions.
    for grammar, alphabet, limit, predicate in [
        (G1, "abc", 8, lambda s: re.fullmatch(r'a+b*c*', s) is not None and s.count('b') == s.count('c')),
        (G3, "01", 9, lambda s: len(s) % 2 == 1 and s == s[::-1]),
    ]:
        generated = bounded_language(grammar, limit)
        for size in range(limit + 1):
            for chars in product(alphabet, repeat=size):
                word = "".join(chars)
                check((word in generated) == predicate(word), f"Language mismatch: {word!r}")
    print("Grammar languages match all 10,864 strings within the checked bounds.")

    derivations = re.findall(r'The (leftmost|rightmost) derivation is:\s*\$\$(.*?)\$\$', MD, re.S)
    check(len(derivations) == 2, "Missing derivations")
    for kind, equation in derivations:
        forms = [re.sub(r'\s|\.', '', form) for form in equation.split(r'\Rightarrow')]
        check(forms[0] == 'S' and forms[-1] == 'aabbcc', "Incorrect derivation endpoints")
        for before, after in zip(forms, forms[1:]):
            positions = [i for i, char in enumerate(before) if char in G1]
            i = positions[0] if kind == 'leftmost' else positions[-1]
            check(any(before[:i] + ''.join(rhs) + before[i+1:] == after for rhs in G1[before[i]]), f"Bad {kind} step: {before} ⇒ {after}")
    check_tree('ex1_parse_tree.dot', G1, list('aabbcc'))
    for filename in ['ex2_else_inner.dot', 'ex2_else_outer.dot']:
        check_tree(filename, G2, 'if id then if id then other else other'.split())
    # The roots use different productions, proving the ambiguity witness differs.
    roots = []
    for filename in ['ex2_else_inner.dot', 'ex2_else_outer.dot']:
        dot = (ROOT / 'assignment3/diagrams' / filename).read_text()
        roots.append(len(re.findall(r'n0 ->', dot)))
    check(roots == [4, 6], "Ambiguity witnesses must have different root productions")
    print("Both derivations and all three parse trees are valid.")

    first = {head: set() for head in G4}

    def first_of(body):
        result = set()
        for symbol in body:
            current = first[symbol] if symbol in G4 else {symbol}
            result |= current - {EPS}
            if EPS not in current:
                return result
        return result | {EPS}

    while True:
        old = {head: set(values) for head, values in first.items()}
        for head, bodies in G4.items():
            for body in bodies:
                first[head] |= first_of(body)
        if old == first:
            break
    follow = {head: set() for head in G4}
    follow['S'].add('$')
    while True:
        old = {head: set(values) for head, values in follow.items()}
        for head, bodies in G4.items():
            for body in bodies:
                for i, symbol in enumerate(body):
                    if symbol in G4:
                        suffix = first_of(body[i+1:])
                        follow[symbol] |= suffix - {EPS}
                        if EPS in suffix:
                            follow[symbol] |= follow[head]
        if old == follow:
            break

    section4 = MD.split('## Exercise 4')[1]
    parts = section4.split('### ')
    set_rows = [line for line in parts[1].splitlines() if line.startswith('| $')]
    check(len(set_rows) == len(G4), "Missing FIRST/FOLLOW rows")
    for line in set_rows:
        head, fs, fl = [cell.strip() for cell in line.split('|')[1:-1]]
        head = tokens(head)[0]
        check(set(tokens(fs)) == first[head], f"Wrong FIRST({head})")
        check(set(tokens(fl)) == follow[head], f"Wrong FOLLOW({head})")

    table = {}
    for head, bodies in G4.items():
        for body in bodies:
            lookaheads = first_of(body)
            for terminal in (lookaheads - {EPS}) | (follow[head] if EPS in lookaheads else set()):
                check((head, terminal) not in table, "LL(1) conflict")
                table[head, terminal] = body
    terminals = ['id', 'num', '(', ')', ',', '+', '$']
    table_rows = [line for line in parts[2].splitlines() if line.startswith('| $')]
    check(len(table_rows) == len(G4), "Missing predictive-table rows")
    for line in table_rows:
        cells = [cell.strip() for cell in line.split('|')[1:-1]]
        head = tokens(cells[0])[0]
        for terminal, cell in zip(terminals, cells[1:], strict=True):
            expected = table.get((head, terminal))
            actual = tokens(cell)
            if expected is None:
                check(cell == '—', f"Non-error table entry: {head}, {terminal}")
            else:
                check(tuple(actual) == (head,) + (expected or (EPS,)), f"Wrong table entry: {head}, {terminal}")

    stack, remaining = ['S', '$'], 'id ( id + num , id ) $'.split()
    trace = re.findall(r'^\| (\d+) \| `([^`]+)` \| `([^`]+)` \| `([^`]+)` \|$', parts[3], re.M)
    check(len(trace) == 21, "Expected 21 trace rows")
    for index, (number, shown_stack, shown_input, action) in enumerate(trace, 1):
        check(int(number) == index and shown_stack.split() == stack and shown_input.split() == remaining, f"Incorrect trace configuration: {number}")
        top, lookahead = stack[0], remaining[0]
        if top == lookahead == '$':
            check(action == 'Accept' and index == len(trace), "Premature acceptance")
        elif top == lookahead:
            check(action == 'Match ' + top, "Incorrect match action")
            stack.pop(0)
            remaining.pop(0)
        else:
            rhs = table[top, lookahead]
            check(action == top + ' → ' + (' '.join(rhs) if rhs else EPS), f"Incorrect expansion: {number}")
            stack = list(rhs) + stack[1:]
    check(stack == remaining == ['$'], "Input not accepted")
    print("FIRST/FOLLOW, every parsing-table cell, and all 21 trace rows match independent computation.")

    generated = bounded_token_language(G4, 6)
    checked = 0
    for size in range(7):
        for word in product(terminals[:-1], repeat=size):
            check(accepts(table, word) == (word in generated), f"Parser/grammar mismatch: {word}")
            checked += 1
    # Longer inputs exercise nesting, repeated operators and repeated arguments.
    for text, valid in [
        ('id ( id + num , id )', True),
        ('id ( ( id + num ) , id )', True),
        ('id ( id + num + id , num , ( id ) )', True),
        ('id ( id , )', False), ('id ( id + )', False), ('id ( ) id', False),
    ]:
        word = tuple(text.split())
        check(accepts(table, word) == valid, f"Long-input parser mismatch: {text}")
    print(f"Parsing table agrees with direct grammar generation on all {checked:,} token strings of length 0–6; six additional cases also pass.")


if __name__ == '__main__':
    main()
