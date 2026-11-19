"""Compute the SLR and canonical LR tables and trace the assignment input."""

from collections import defaultdict, deque
from dataclasses import dataclass


RULES = [
    ("S′", ("S",)),
    ("S", ("id", "(", "A", ")")),
    ("A", ("E", "R")),
    ("A", ()),
    ("R", (",", "E", "R")),
    ("R", ()),
    ("E", ("T", "Q")),
    ("Q", ("+", "T", "Q")),
    ("Q", ()),
    ("T", ("id",)),
    ("T", ("num",)),
    ("T", ("(", "E", ")")),
]
HEADS = ("S", "A", "R", "E", "Q", "T")
TERMINALS = ("id", "num", "(", ")", ",", "+", "$")
SYMBOLS = HEADS + TERMINALS[:-1]
INPUT = "id ( id + num , id )".split() + ["$"]


def first_of(sequence, first):
    result = set()
    for symbol in sequence:
        result.update(first[symbol] - {"ε"})
        if "ε" not in first[symbol]:
            return result
    return result | {"ε"}


def first_follow():
    first = {symbol: {symbol} for symbol in TERMINALS}
    first.update({head: set() for head, _ in RULES})
    follow = {head: set() for head, _ in RULES}
    follow["S′"].add("$")
    changed = True
    while changed:
        changed = False
        for head, body in RULES:
            new = first_of(body, first) - first[head]
            first[head].update(new)
            changed |= bool(new)
    changed = True
    while changed:
        changed = False
        for head, body in RULES:
            for i, symbol in enumerate(body):
                if symbol in follow:
                    suffix = first_of(body[i + 1:], first)
                    new = suffix - {"ε"}
                    if "ε" in suffix:
                        new.update(follow[head])
                    changed |= bool(new - follow[symbol])
                    follow[symbol].update(new)
    return first, follow


def closure(kernel, first):
    items = set(kernel)
    pending = deque(items)
    while pending:
        rule, dot, look = pending.popleft()
        body = RULES[rule][1]
        if dot == len(body) or body[dot] not in HEADS:
            continue
        # None denotes an LR(0) item. LR(1) uses one item per lookahead.
        looks = {None} if look is None else first_of(body[dot + 1:] + (look,), first)
        for i, (head, _) in enumerate(RULES):
            if head == body[dot]:
                for token in looks:
                    item = (i, 0, token)
                    if item not in items:
                        items.add(item)
                        pending.append(item)
    return frozenset(items)


@dataclass
class Parser:
    states: list
    edges: dict
    origins: list
    actions: dict


def construct(canonical):
    first, follow = first_follow()
    start = closure([(0, 0, "$" if canonical else None)], first)
    states = [start]
    numbers = {start: 0}
    edges = {}
    origins = [None]
    actions = defaultdict(set)
    for i, items in enumerate(states):
        kernels = defaultdict(set)
        for rule, dot, look in items:
            head, body = RULES[rule]
            if dot < len(body):
                kernels[body[dot]].add((rule, dot + 1, look))
            elif rule == 0:
                actions[i, "$"].add("acc")
            else:
                for token in ({look} if canonical else follow[head]):
                    actions[i, token].add(f"r{rule}")
        for symbol in SYMBOLS:
            if symbol not in kernels:
                continue
            target = closure(kernels[symbol], first)
            if target not in numbers:
                numbers[target] = len(states)
                states.append(target)
                origins.append((i, symbol))
            j = numbers[target]
            edges[i, symbol] = j
            if symbol in TERMINALS:
                actions[i, symbol].add(f"s{j}")
    return Parser(states, edges, origins, actions)


def parse(parser, tokens):
    stack = [0]
    pos = 0
    trace = []
    while True:
        choices = parser.actions.get((stack[-1], tokens[pos]), set())
        if len(choices) != 1:
            raise ValueError(f"State {stack[-1]}, token {tokens[pos]}, actions {choices}")
        action, = choices
        trace.append((tuple(stack), tuple(tokens[pos:]), action))
        if action == "acc":
            assert pos == len(tokens) - 1
            return trace
        if action.startswith("s"):
            stack.append(int(action[1:]))
            pos += 1
        else:
            head, body = RULES[int(action[1:])]
            if body:
                del stack[-len(body):]
            stack.append(parser.edges[stack[-1], head])


def dotted(rule, dot):
    head, body = RULES[rule]
    return f"{head} → " + " ".join((*body[:dot], "·", *body[dot:]))


if __name__ == "__main__":
    first, follow = first_follow()
    for head in HEADS:
        print(head, "FIRST", sorted(first[head]), "FOLLOW", sorted(follow[head]))
    for canonical in (False, True):
        parser = construct(canonical)
        print("\n", "CLR" if canonical else "SLR", len(parser.states), "states")
        for i, items in enumerate(parser.states):
            print("State", i, "from", parser.origins[i] or "start")
            for rule, dot, look in sorted(items):
                suffix = f"  [{look}]" if canonical else ""
                print(" ", dotted(rule, dot) + suffix)
        print("state", *TERMINALS, *HEADS, sep="\t")
        for i in range(len(parser.states)):
            action = ["/".join(sorted(parser.actions.get((i, t), ()))) for t in TERMINALS]
            goto = [str(parser.edges.get((i, h), "")) for h in HEADS]
            print(i, *action, *goto, sep="\t")
        conflicts = {cell: values for cell, values in parser.actions.items() if len(values) > 1}
        print("Conflicts:", conflicts)
        assert not conflicts
        for step in parse(parser, INPUT):
            print(*step)
