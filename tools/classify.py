#!/usr/bin/env python3
"""Classify numeric planning domains as RT, SNP, LNP or other.

Usage:
    python tools/classify.py              check every <CLASS>/<domain>/ folder of this collection
    python tools/classify.py DIR [DIR..]  classify the domain folders found under each DIR

One line per domain folder, tab separated:
    folder, class, reason (the first effect or condition that forces the class), note
When the collection is checked, a fifth column says whether the folder sits in the directory of
its class; the exit status is 1 if some folder does not.

The rule (decided on the lifted domain file, plus the goals of the problem files):
  * A numeric fluent (function symbol) that no action effect changes is a constant.
  * other: an effect or a condition contains a product or a quotient of two changing fluents.
  * LNP:   some numeric effect is not a constant increment: its amount reads a changing fluent,
           or it is an assignment (also to a constant), or a scale-up / scale-down.
  * SNP:   every numeric effect adds or subtracts a constant, and some precondition or goal
           reads more than one changing fluent.
  * RT:    every numeric effect adds or subtracts a constant, and every numeric condition
           compares one changing fluent with a constant.
The smallest class that fits is reported. The metric of a problem file is never a reason for a
class; it is mentioned in the note when it reads something that is not a sum of constant
increments. Only the Python standard library is used.
"""
import os
import re
import sys

EFFECT_OPS = ("increase", "decrease", "assign", "scale-up", "scale-down")
COMPARE_OPS = (">=", ">", "<=", "<", "=")
ARITH_OPS = ("+", "-", "*", "/")
ORDER = {"none": 0, "RT": 1, "SNP": 2, "LNP": 3, "other": 4}
CLASS_DIRS = ("RT", "SNP", "LNP", "other")


def parse(text):
    """PDDL text -> nested lists of lower-case tokens (comments removed)."""
    text = re.sub(r";[^\n]*", "", text).lower()
    stack = [[]]
    for tok in re.findall(r"\(|\)|[^\s()]+", text):
        if tok == "(":
            stack.append([])
        elif tok == ")":
            if len(stack) > 1:
                done = stack.pop()
                stack[-1].append(done)
        else:
            stack[-1].append(tok)
    return stack[0]


def read(path):
    with open(path, encoding="utf-8", errors="ignore") as fh:
        return parse(fh.read())


def show(expr):
    if isinstance(expr, list):
        return "(" + " ".join(show(e) for e in expr) + ")"
    return expr


def is_number(tok):
    return isinstance(tok, str) and re.fullmatch(r"[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?", tok) is not None


def definition(tree):
    """('domain' | 'problem' | None, body) of a parsed file."""
    for top in tree:
        if isinstance(top, list) and len(top) > 1 and top[0] == "define" and isinstance(top[1], list) and top[1]:
            return top[1][0], top[2:]
    return None, []


def section(body, key):
    return [e for e in body if isinstance(e, list) and e and e[0] == key]


def declared_functions(body):
    names = set()
    for sec in section(body, ":functions"):
        for item in sec[1:]:
            if isinstance(item, list) and item and isinstance(item[0], str):
                names.add(item[0])
    return names


def find(expr, heads, out, exact_len=None):
    """Collect every sub-list whose head is in heads (document order)."""
    if isinstance(expr, list):
        if expr and isinstance(expr[0], str) and expr[0] in heads and (exact_len is None or len(expr) == exact_len):
            out.append(expr)
        for sub in expr:
            find(sub, heads, out, exact_len)
    return out


def head_of(term):
    return term[0] if isinstance(term, list) and term else term


def changing_terms(expr, changing, acc):
    """Fluent terms of an arithmetic expression whose function symbol is changed by some effect."""
    if isinstance(expr, list) and expr:
        if expr[0] in ARITH_OPS:
            for sub in expr[1:]:
                changing_terms(sub, changing, acc)
        elif expr[0] in changing:
            acc.add(show(expr))
    elif isinstance(expr, str) and expr in changing:
        acc.add(expr)
    return acc


def nonlinear(expr, changing):
    """True if expr multiplies two changing fluents or divides by one."""
    if not isinstance(expr, list) or not expr:
        return False
    if expr[0] in ("*", "/"):
        sides = [bool(changing_terms(sub, changing, set())) for sub in expr[1:]]
        if expr[0] == "*" and sum(sides) >= 2:
            return True
        if expr[0] == "/" and any(sides[1:]):
            return True
    return any(nonlinear(sub, changing) for sub in expr)


def numeric_comparison(cmp, functions):
    """Tell (= a b) on numbers from (= ?x ?y) on objects."""
    if cmp[0] != "=":
        return True
    for side in cmp[1:]:
        if is_number(side) or (isinstance(side, list) and side and (side[0] in ARITH_OPS or side[0] in functions)):
            return True
    return False


class Verdict:
    def __init__(self):
        self.cls = "RT"
        self.reasons = {}          # class -> first reason
        self.n_effects = 0
        self.n_const_assign = 0
        self.n_linear_effects = 0  # effects that force LNP and are not constant assignments
        self.n_conditions = 0
        self.metric_notes = []
        self.notes = []

    def force(self, cls, reason):
        self.reasons.setdefault(cls, reason)
        if ORDER[cls] > ORDER[self.cls]:
            self.cls = cls


def classify_domain_body(body, where, verdict, changing, functions):
    for elem in body:
        if not isinstance(elem, list) or not elem:
            continue
        if elem[0] in (":functions", ":predicates", ":types", ":constants", ":requirements"):
            continue
        name = elem[1] if len(elem) > 1 and isinstance(elem[1], str) else elem[0]
        tag = f"{where}, {elem[0].lstrip(':')} {name}"
        for eff in find(elem, EFFECT_OPS, [], exact_len=3):
            verdict.n_effects += 1
            op, rhs = eff[0], eff[2]
            reads = changing_terms(rhs, changing, set())
            if nonlinear(rhs, changing) or (op in ("scale-up", "scale-down") and reads):
                verdict.force("other", f"effect {show(eff)} multiplies or divides changing fluents [{tag}]")
            elif op in ("scale-up", "scale-down"):
                verdict.n_linear_effects += 1
                verdict.force("LNP", f"effect {show(eff)} scales a fluent [{tag}]")
            elif reads:
                verdict.n_linear_effects += 1
                verdict.force("LNP", f"effect {show(eff)} reads the changing fluent {sorted(reads)[0]} [{tag}]")
            elif op == "assign":
                verdict.n_const_assign += 1
                verdict.force("LNP", f"effect {show(eff)} is an assignment [{tag}]")
        for cmp in find(elem, COMPARE_OPS, [], exact_len=3):
            classify_condition(cmp, tag, verdict, changing, functions, "precondition")


def classify_condition(cmp, tag, verdict, changing, functions, kind):
    if not numeric_comparison(cmp, functions):
        return
    reads = changing_terms(cmp[1], changing, set()) | changing_terms(cmp[2], changing, set())
    if not reads:
        return
    verdict.n_conditions += 1
    if nonlinear(cmp[1], changing) or nonlinear(cmp[2], changing):
        verdict.force("other", f"{kind} {show(cmp)} multiplies or divides changing fluents [{tag}]")
    elif len(reads) > 1:
        verdict.force("SNP", f"{kind} {show(cmp)} reads {len(reads)} changing fluents [{tag}]")


def classify_folder(folder):
    """-> (class, reason, note) for one domain folder."""
    domains, problems = [], []
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames.sort()
        for fname in sorted(filenames):
            if not fname.lower().endswith(".pddl"):
                continue
            path = os.path.join(dirpath, fname)
            kind, body = definition(read(path))
            rel = os.path.relpath(path, folder).replace("\\", "/")
            if kind == "domain":
                domains.append((rel, body))
            elif kind == "problem":
                problems.append((rel, body))
    if not domains:
        return "none", "no domain file", ""
    primary = [d for d in domains if d[0] == "domain.pddl"] or domains
    extra = [d for d in domains if d not in primary]

    def run(doms):
        functions, changing = set(), set()
        for _, body in doms:
            functions |= declared_functions(body)
            for eff in find(body, EFFECT_OPS, [], exact_len=3):
                changing.add(head_of(eff[1]))
        verdict = Verdict()
        if not functions and not changing:
            verdict.cls = "none"
            return verdict, functions, changing
        for rel, body in doms:
            classify_domain_body(body, rel, verdict, changing, functions)
        for rel, body in problems:
            for goal in section(body, ":goal"):
                for cmp in find(goal, COMPARE_OPS, [], exact_len=3):
                    classify_condition(cmp, rel, verdict, changing, functions, "goal")
            for metric in section(body, ":metric"):
                expr = metric[2] if len(metric) > 2 else None
                if expr is None:
                    continue
                if nonlinear(expr, changing):
                    verdict.metric_notes.append(f"metric {show(expr)} is not linear [{rel}]")
        return verdict, functions, changing

    verdict, functions, changing = run(primary)
    notes = []
    if verdict.cls == "none":
        return "none", "no numeric fluents (no :functions, no numeric effects)", ""
    if verdict.cls == "RT":
        reason = (f"all {verdict.n_effects} numeric effects are constant increments; "
                  f"each of the {verdict.n_conditions} numeric conditions on changing fluents reads one fluent")
        if verdict.n_effects == 0:
            notes.append("no numeric effects")
        elif verdict.n_conditions == 0:
            notes.append("no condition or goal reads a changing fluent (numeric fluents only as cost)")
    else:
        reason = verdict.reasons[verdict.cls]
    if verdict.cls == "LNP" and verdict.n_linear_effects == 0 and verdict.n_const_assign > 0:
        notes.append("LNP only by constant assignment")
    if verdict.metric_notes:
        notes.append(verdict.metric_notes[0])
    for rel, body in extra:
        other, _, _ = run([(rel, body)])
        if other.cls != verdict.cls:
            notes.append(f"extra domain file {rel} alone would be {other.cls}")
    if len(primary) > 1:
        notes.append(f"{len(primary)} domain files, classified together")
    return verdict.cls, reason, "; ".join(notes)


def domain_folders(root):
    """Top-most directories under root that directly contain a PDDL domain file."""
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in (".git", "tools", "__pycache__"))
        for fname in sorted(filenames):
            if fname.lower().endswith(".pddl") and definition(read(os.path.join(dirpath, fname)))[0] == "domain":
                found.append(dirpath)
                dirnames[:] = []
                break
    return found


def main(argv):
    if argv:
        for root in argv:
            folders = domain_folders(root)
            if not folders:
                print(f"{root}\tnone\tno domain file\t")
            for folder in folders:
                cls, reason, note = classify_folder(folder)
                print(f"{folder.replace(os.sep, '/')}\t{cls}\t{reason}\t{note}")
        return 0
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    bad = 0
    for cdir in CLASS_DIRS:
        base = os.path.join(root, cdir)
        if not os.path.isdir(base):
            continue
        for name in sorted(os.listdir(base)):
            folder = os.path.join(base, name)
            if not os.path.isdir(folder):
                continue
            cls, reason, note = classify_folder(folder)
            ok = "ok" if cls == cdir else f"MISMATCH (folder says {cdir})"
            bad += cls != cdir
            print(f"{cdir}/{name}\t{cls}\t{reason}\t{note}\t{ok}")
    if bad:
        print(f"{bad} folder(s) not in the directory of their class", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
