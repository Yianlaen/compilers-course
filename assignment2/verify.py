"""Check the actual Markdown and DOT sources using Python's standard library.

Requires Graphviz on PATH. Exact equivalence checks explore all reachable pairs
of subset states; an additional Python-regex cross-check covers lengths 0..8.
Run normally, not with python -O (which disables assertions).
"""
from collections import defaultdict, deque
from itertools import product
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent.parent
DIAGRAMS = ROOT / "assignment2" / "diagrams"
EPS = "ε"
SET = r"(?:\\\{[0-9, ]*\\\}|\\varnothing)"


def read_graph(filename):
    result = subprocess.run(["dot", "-Tjson0", str(DIAGRAMS / filename)],
                            check=True, capture_output=True)
    return json.loads(result.stdout.decode("utf-8"))


def read_automaton(filename):
    graph = read_graph(filename)
    nodes = {obj["_gvid"]: obj for obj in graph["objects"] if "shape" in obj}
    transitions, starts = defaultdict(set), []
    final = {obj["name"] for obj in nodes.values() if obj["shape"] == "doublecircle"}
    states = {obj["name"] for obj in nodes.values() if obj["shape"] != "point"}
    for obj in nodes.values():
        if obj["shape"] != "point":
            assert obj["shape"] in {"circle", "doublecircle"}, (filename, obj)
            assert "dashed" not in obj.get("style", ""), (filename, obj)
    for edge in graph["edges"]:
        source, target = nodes[edge["tail"]], nodes[edge["head"]]
        if edge.get("style") == "invis":
            continue
        if source["shape"] == "point":
            assert edge["label"] == "start", filename
            starts.append(target["name"])
        else:
            for label in edge["label"].split(","):
                transitions[source["name"], label.strip()].add(target["name"])
    assert len(starts) == 1, (filename, starts)
    return states, starts[0], final, transitions


def move(transitions, states, symbol):
    return frozenset(t for s in states for t in transitions.get((s, symbol), ()))


def closure(transitions, states):
    result, pending = set(states), list(states)
    while pending:
        for target in transitions.get((pending.pop(), EPS), ()):
            if target not in result:
                result.add(target)
                pending.append(target)
    return frozenset(result)


def advance(transitions, states, symbol):
    return closure(transitions, move(transitions, states, symbol))


def run(automaton, word):
    active = closure(automaton[3], {automaton[1]})
    for symbol in word:
        active = advance(automaton[3], active, symbol)
    return active


def accepts(automaton, word):
    return bool(run(automaton, word) & automaton[2])


def literal(symbol):
    return ("literal", symbol)


def concat(left, right):
    return ("concat", left, right)


def union(left, right):
    return ("|", left, right)


def star(child):
    return ("*", child)


def reference_nfa(tree):
    """Independent builder: disjoint fragments, epsilon concatenation, new IDs."""
    states, transitions = set(), defaultdict(set)

    def fresh():
        state = str(len(states))
        states.add(state)
        return state

    def edge(source, label, target):
        transitions[source, label].add(target)

    def build(node):
        op, *children = node
        if op == "literal":
            start, end = fresh(), fresh()
            edge(start, children[0], end)
        elif op == "concat":
            start, boundary = build(children[0])
            other, end = build(children[1])
            edge(boundary, EPS, other)
        elif op == "|":
            start, end = fresh(), fresh()
            for child in children:
                first, last = build(child)
                edge(start, EPS, first)
                edge(last, EPS, end)
        elif op == "*":
            start, end = fresh(), fresh()
            first, last = build(children[0])
            for source, target in ((start, first), (start, end), (last, first), (last, end)):
                edge(source, EPS, target)
        else:
            raise AssertionError(node)
        return start, end

    start, end = build(tree)
    return states, start, {end}, transitions


def check_equivalent(left, right, alphabet):
    """Exhaust the finite product; failures give a shortest counterexample."""
    initial = (closure(left[3], {left[1]}), closure(right[3], {right[1]}))
    seen, pending = {initial}, deque([(initial, "")])
    while pending:
        (first, second), word = pending.popleft()
        assert bool(first & left[2]) == bool(second & right[2]), (
            "Language mismatch", repr(word), first, second)
        for symbol in alphabet:
            pair = (advance(left[3], first, symbol), advance(right[3], second, symbol))
            if pair not in seen:
                seen.add(pair)
                pending.append((pair, word + symbol))
    return len(seen)


def check_tree(filename, expected):
    graph = read_graph(filename)
    nodes = {obj["_gvid"]: obj for obj in graph["objects"] if "shape" in obj}
    children, indegrees = defaultdict(list), defaultdict(int)
    for edge in sorted(graph["edges"], key=lambda item: item["_gvid"]):
        children[edge["tail"]].append(edge["head"])
        indegrees[edge["head"]] += 1
    # JSON edge IDs can follow node creation order. Read the displayed left-to-
    # right order instead; both expression trees specify ordering=out.
    for descendants in children.values():
        descendants.sort(key=lambda key: float(nodes[key]["pos"].split(",")[0]))
    roots = [key for key in nodes if not indegrees[key]]
    assert len(roots) == 1
    assert all(indegrees[key] == 1 for key in nodes if key != roots[0])
    visited = set()

    def visit(key):
        assert key not in visited, (filename, "Cycle or shared subtree")
        visited.add(key)
        label = nodes[key]["label"]
        arity = {"concat": 2, "|": 2, "*": 1}.get(label, 0)
        assert len(children[key]) == arity, (filename, label, children[key])
        return (label, *(visit(child) for child in children[key])) if arity else literal(label)

    assert visit(roots[0]) == expected, (filename, "Incorrect expression tree")
    assert visited == set(nodes), (filename, "Disconnected tree")


def edges(*triples):
    return {(str(s), label, str(t)) for s, label, t in triples}


def check_stages(number, alphabet, specifications):
    for index, (first, last, expected_edges, tree) in enumerate(specifications, 1):
        filename = f"ex{number}_nfa_{index}.dot"
        nfa = read_automaton(filename)
        assert nfa[0] == {str(i) for i in range(first, last + 1)}, filename
        assert nfa[1] == str(first) and nfa[2] == {str(last)}, filename
        actual = {(s, label, t) for (s, label), targets in nfa[3].items() for t in targets}
        assert actual == expected_edges, (filename, "Incorrect Thompson edges")
        check_equivalent(nfa, reference_nfa(tree), alphabet)
    return nfa


def parse_set(text):
    assert re.fullmatch(SET, text), ("Invalid state set", text)
    return frozenset(re.findall(r"\d+", text))


def check_written_nfa(part, nfa, alphabet):
    lines = [line.strip() for line in part.splitlines() if line.startswith("|")]
    assert len(lines) >= 3, "Missing NFA transition table"
    header = [cell.strip().strip("$") for cell in lines[0].strip("|").split("|")]
    assert header == ["NFA state", *alphabet, r"\epsilon"], header
    symbols, seen = [*alphabet, EPS], set()
    for line in lines[2:]:
        cells = [cell.strip().strip("$") for cell in line.strip("|").split("|")]
        assert len(cells) == len(symbols) + 1, line
        state = cells[0]
        assert state in nfa[0] and state not in seen, ("Invalid NFA table row", state)
        seen.add(state)
        for symbol, cell in zip(symbols, cells[1:]):
            assert parse_set(cell) == nfa[3].get((state, symbol), set()), (
                "NFA diagram/table mismatch", state, symbol, cell)
    assert seen == nfa[0], "Missing NFA table row"
    declaration = re.search(
        r"accepting states are \$(" + SET + r")\$, the starting state is \$(\d+)\$", part)
    assert declaration, "Missing NFA start/accepting-state declaration"
    assert parse_set(declaration[1]) == nfa[2] and declaration[2] == nfa[1]


def read_written_dfa(part, alphabet):
    lines = [line.strip() for line in part.splitlines() if line.startswith("|")]
    assert len(lines) >= 3
    header = [cell.strip().strip("$") for cell in lines[0].strip("|").split("|")]
    assert header[:2] == ["DFA state", "NFA state"] and header[2:] == list(alphabet)
    subsets, table = {}, {}
    for line in lines[2:]:
        cells = [cell.strip().strip("$") for cell in line.strip("|").split("|")]
        assert len(cells) == len(alphabet) + 2
        name = cells[0]
        assert name not in subsets and re.fullmatch(r"[A-Z]", name)
        subsets[name] = parse_set(cells[1])
        for symbol, target in zip(alphabet, cells[2:]):
            assert re.fullmatch(r"[A-Z]", target)
            table[name, symbol] = target
    declaration = re.search(
        r"accepting states are \$\\\{([A-Z, ]+)\\\}\$, the starting state is \$([A-Z])\$", part)
    assert declaration, "Missing start/accepting-state declaration"
    return subsets, table, declaration[2], set(re.findall(r"[A-Z]", declaration[1]))


def check_derivations(part, nfa, subsets, start):
    definitions = [line for line in part.splitlines() if line.startswith(("Let $", "And $"))]
    assert len(definitions) == len(subsets)
    seen = set()
    for line in definitions:
        name = re.match(r"(?:Let|And) \$([A-Z]) =", line)[1]
        assert name not in seen
        stated_sets = re.findall(SET, line)
        assert len(stated_sets) == 2, ("Expected move set and closure", line)
        moved, stated = map(parse_set, stated_sets)
        source = re.search(r"\\operatorname\{move\}\[([A-Z]),([a-z01])\]", line)
        if source:
            assert source[1] in seen, ("Subset used before discovery", line)
            assert moved == move(nfa[3], subsets[source[1]], source[2]), line
        else:
            assert name == start and moved == {nfa[1]}, line
        assert stated == closure(nfa[3], moved) == subsets[name], line
        seen.add(name)
    assert seen == set(subsets)


def check_subset_construction(part, nfa, dfa, alphabet):
    subsets, table, start, final = read_written_dfa(part, alphabet)
    assert len(set(subsets.values())) == len(subsets), "Duplicate subset names"
    assert dfa[:3] == (set(subsets), start, final), "DFA start/final states disagree with text"
    assert subsets[start] == closure(nfa[3], {nfa[1]})
    assert final == {name for name, subset in subsets.items() if subset & nfa[2]}
    assert all(symbol in alphabet for _, symbol in dfa[3]), "Invalid DFA edge label"
    for (name, symbol), target in table.items():
        assert target in subsets
        assert dfa[3].get((name, symbol)) == {target}, ("Diagram/table mismatch", name, symbol)
        assert subsets[target] == advance(nfa[3], subsets[name], symbol), (name, symbol, target)
    discovered, pending = {subsets[start]}, deque([subsets[start]])
    while pending:
        subset = pending.popleft()
        for symbol in alphabet:
            target = advance(nfa[3], subset, symbol)
            if target not in discovered:
                discovered.add(target)
                pending.append(target)
    assert discovered == set(subsets.values()), "Missing or unreachable subset"
    check_derivations(part, nfa, subsets, start)


def read_claims(part, expected_words):
    claims = {}
    for line in part.splitlines():
        match = re.match(r"\$(\\varepsilon|[a-z01]+)\$: (Yes|No)\. (.+)", line)
        if match:
            word = "" if match[1] == r"\varepsilon" else match[1]
            assert word not in claims
            claims[word] = (match[2] == "Yes", match[3])
    assert set(claims) == set(expected_words), ("Missing acceptance claim", claims)
    return claims


def check_written_path(automaton, word, path, expected, deterministic=False):
    """Infer drawn edge labels; each listed epsilon edge consumes no character."""
    assert path[0] == automaton[1], (word, "Wrong path start", path)
    positions = {0}
    for source, target in zip(path, path[1:]):
        next_positions = set()
        for (state, symbol), targets in automaton[3].items():
            if state == source and target in targets:
                for position in positions:
                    if symbol == EPS:
                        next_positions.add(position)
                    elif position < len(word) and word[position] == symbol:
                        next_positions.add(position + 1)
        assert next_positions, (word, "Invalid path edge", source, target)
        positions = next_positions
    assert len(word) in positions, (word, "Path does not consume the full word")
    assert (path[-1] in automaton[2]) == expected, (word, "Wrong path endpoint")
    if deterministic:
        assert len(path) == len(word) + 1


def check_claims(part, automaton, expected_words, deterministic=False):
    for word, (expected, explanation) in read_claims(part, expected_words).items():
        assert accepts(automaton, word) == expected, ("Incorrect acceptance claim", word)
        path = re.search(r"(?:A path|The path) is \$([0-9A-Z, ]+)\$", explanation)
        if path:
            check_written_path(automaton, word, [s.strip() for s in path[1].split(",")],
                               expected, deterministic)
        elif expected and not deterministic:
            raise AssertionError(("Missing accepting NFA path", word))
        elif deterministic and word:
            raise AssertionError(("Missing DFA state sequence", word))
        reachable = re.search(r"are \$(" + SET + r")\$", explanation)
        if reachable:
            assert parse_set(reachable[1]) == run(automaton, word), word
        endpoint = re.search(
            r"(?:start|accepting|nonaccepting|dead) state \$([A-Z0-9]+)\$", explanation)
        if endpoint and deterministic:
            assert run(automaton, word) == {endpoint[1]}, (word, "Wrong stated endpoint")
        dead = re.search(r"dead state \$([A-Z])\$", explanation)
        if dead:
            assert dead[1] not in automaton[2]
            assert all(automaton[3][dead[1], symbol] == {dead[1]} for symbol in "abc")
        steps = re.findall(
            r"(?:accept|accpet) \$([a-z]+)\$ the path must pass through "
            r"((?:\$\d+\$(?: or )?)+)", explanation)
        prefix = ""
        for fragment, states in steps:
            active = run(automaton, prefix + fragment[:-1])
            prefix += fragment
            assert move(automaton[3], active, fragment[-1]) == frozenset(re.findall(r"\d+", states))
        if "another $0$ is needed" in explanation:
            assert not expected and accepts(automaton, word + "0")


def check_exercise(number, alphabet, regex, tree, stages, words, document):
    section = document.split(f"## Exercise {number}\n", 1)[1].split("\n## Exercise ", 1)[0]
    parts = {letter: section.split(f"### ({letter})\n", 1)[1].split("\n### (", 1)[0]
             for letter in "abcd"}
    expected_images = [
        f"assignment2/diagrams/ex{number}_expression_tree.png",
        *(f"assignment2/diagrams/ex{number}_nfa_{i}.png" for i in range(1, len(stages) + 1))]
    assert re.findall(r"!\[.*?\]\(([^)]+)\)", parts["a"]) == expected_images
    assert re.findall(r"!\[.*?\]\(([^)]+)\)", parts["c"]) == [
        f"assignment2/diagrams/ex{number}_dfa.png"]
    check_tree(f"ex{number}_expression_tree.dot", tree)
    nfa = check_stages(number, alphabet, stages)
    check_written_nfa(parts["a"], nfa, alphabet)
    dfa = read_automaton(f"ex{number}_dfa.dot")
    check_subset_construction(parts["c"], nfa, dfa, alphabet)
    pairs = check_equivalent(nfa, dfa, alphabet)
    check_equivalent(dfa, reference_nfa(tree), alphabet)
    check_claims(parts["b"], nfa, words)
    check_claims(parts["d"], dfa, words, deterministic=True)
    count = 0
    for length in range(9):
        for letters in product(alphabet, repeat=length):
            word = "".join(letters)
            expected = re.fullmatch(regex, word) is not None
            assert accepts(nfa, word) == accepts(dfa, word) == expected, (number, word)
            count += 1
    print(f"Exercise {number}: PASS; expression tree, {len(stages)} Thompson stages, "
          "NFA table, written closures/DFA table, all sample claims and paths.")
    print(f"  Exact language equivalence: PASS ({pairs} reachable NFA/DFA pairs); "
          f"Python regex cross-check: {count:,} words.")
    return count


def main():
    a, b, c, zero, one = map(literal, "abc01")
    choice1 = union(a, concat(b, c))
    closed1 = star(choice1)
    full1 = concat(closed1, concat(a, b))
    base1 = edges((1, EPS, 2), (1, EPS, 4), (2, "a", 3),
                  (4, "b", 5), (5, "c", 6), (3, EPS, 7), (6, EPS, 7))
    loop1 = base1 | edges((0, EPS, 1), (0, EPS, 8), (7, EPS, 1), (7, EPS, 8))
    final1 = loop1 | edges((8, "a", 9), (9, "b", 10))
    inner2 = star(one)
    middle2 = concat(concat(zero, inner2), zero)
    choice2 = union(one, middle2)
    full2 = star(choice2)
    base2 = edges((5, EPS, 6), (5, EPS, 8), (6, "1", 7), (7, EPS, 6), (7, EPS, 8))
    joined2 = base2 | edges((4, "0", 5), (8, "0", 9))
    union2 = joined2 | edges((1, EPS, 2), (1, EPS, 4), (2, "1", 3),
                            (3, EPS, 10), (9, EPS, 10))
    final2 = union2 | edges((0, EPS, 1), (0, EPS, 11), (10, EPS, 1), (10, EPS, 11))
    document = (ROOT / "assignment_2.md").read_text(encoding="utf-8")
    total = check_exercise(
        1, "abc", r"(?:a|bc)*ab", full1,
        [(1, 7, base1, choice1), (0, 8, loop1, closed1), (0, 10, final1, full1)],
        ["", "bcaab", "bcaba"], document)
    total += check_exercise(
        2, "01", r"(?:1|01*0)*", full2,
        [(5, 8, base2, inner2), (4, 9, joined2, middle2),
         (1, 10, union2, choice2), (0, 11, final2, full2)],
        ["", "1001", "101"], document)
    print(f"All checks passed; {total:,} additional words tested (lengths 0 through 8).")


if __name__ == "__main__":
    main()
