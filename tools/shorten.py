"""Shorten compiler input while retaining readable source as the generator input.

This is deliberately restricted to the colocated solver. It renames bindings
consistently across its literal exec payloads and leaves attributes and imports
alone. The one string used for a global lookup is adjusted explicitly.
Generated layout is compacted without changing multiline literals.
"""
import ast
import builtins
from io import StringIO
from itertools import chain, product
import json
import keyword
from pathlib import Path
from string import ascii_letters
import tokenize


def compact_layout(text):
    # Interior lines of a multiline token are part of its value.
    literal_lines = set()
    standard_indent = True
    depth = 0
    for token in tokenize.generate_tokens(StringIO(text).readline):
        if token.type == tokenize.INDENT:
            depth += 1
            standard_indent &= token.string == " " * (4 * depth)
        elif token.type == tokenize.DEDENT:
            depth -= 1
        first, last = token.start[0], token.end[0]
        if first < last:
            literal_lines.update(range(first + 1, last + 1))

    lines = []
    for number, line in enumerate(text.splitlines(keepends=True), 1):
        if number in literal_lines:
            lines.append(line)
            continue
        body = line.lstrip(" ")
        if not body.strip() or body.startswith("#"):
            continue
        if standard_indent:
            levels, remainder = divmod(len(line) - len(body), 4)
            line = " " * (2 * levels + remainder) + body
        lines.append(line)
    return "".join(lines)


def change(text, names, payloads=None):
    lines = text.splitlines(keepends=True)
    edits = []
    previous = None
    importing = False
    for tok in tokenize.generate_tokens(StringIO(text).readline):
        if tok.type == tokenize.NEWLINE:
            importing = False
        if tok.string in {"from", "import"} and tok.type == tokenize.NAME:
            importing = True
        if tok.type == tokenize.NAME and not importing and previous != ".":
            if tok.string in names:
                edits.append((tok.start, tok.end, names[tok.string]))
        if payloads and tok.type == tokenize.STRING and tok.string.startswith("'''"):
            string = ast.literal_eval(tok.string)
            if string in payloads:
                payload = compact_layout(change(string, names))
                edits.append((tok.start, tok.end, "'''\n" + payload + "'''"))
        previous = tok.string
    for (first_line, first_column), (last_line, last_column), value in reversed(edits):
        lines[first_line - 1:last_line] = [
            lines[first_line - 1][:first_column] + value + lines[last_line - 1][last_column:]]
    text = "".join(lines)
    lookup = '"search_broad" not in globals()'
    if lookup in text and "search_broad" in names:
        if text.count(lookup) != 1:
            raise ValueError(repr(lookup))
        text = text.replace(lookup, f'"{names["search_broad"]}" not in globals()')
    lookup = "'try_broad_blocks' not in globals()"
    if lookup in text and "try_broad_blocks" in names:
        if text.count(lookup) != 1:
            raise ValueError(repr(lookup))
        text = text.replace(lookup, f"'{names['try_broad_blocks']}' not in globals()")
    return text


def shorten(source, rename_globals=True):
    tree = ast.parse(source)
    payloads = [node.value.value for node in tree.body if isinstance(node, ast.Assign)]
    if rename_globals:
        # Keep the dispatcher aliases and the unchanged payloads stable.
        names = json.loads(Path(__file__).with_name("bindings.json").read_text())
        return compact_layout(change(source, names, set(payloads)))

    trees = [tree, *(ast.parse(string) for string in payloads)]
    reserved = set(dir(builtins)) | set(keyword.kwlist)
    declared = set()
    global_names = set()
    for tree in trees:
        for node in tree.body:
            if isinstance(node, ast.Assign):
                global_names.update(target.id for target in node.targets)
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                declared.add(node.id)
            elif isinstance(node, ast.arg):
                declared.add(node.arg)
            elif isinstance(node, ast.FunctionDef):
                global_names.add(node.name)
            elif isinstance(node, ast.Global):
                global_names.update(node.names)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                reserved.update(alias.asname or alias.name for alias in node.names)
    declared.update(global_names)
    # Keep Python builtins, current names and aliases outside the new namespace.
    candidates = declared - global_names - reserved
    reserved.update(declared)
    alphabet = iter(ascii_letters)
    pairs = ("".join(pair) for pair in product(ascii_letters, repeat=2))
    aliases = (name for name in chain(alphabet, pairs) if name not in reserved)
    by_frequency = sorted(candidates, key=lambda name: (-source.count(name), name))
    names = {name: next(aliases) for name in by_frequency if len(name) > 2}
    return compact_layout(change(source, names, set(payloads)))
