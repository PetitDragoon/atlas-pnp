"""Jointure et abstraction de deux ROBDD, avec un oracle entier indépendant."""

import argparse
import json
import platform
from pathlib import Path
from time import perf_counter_ns


class ROBDD:
    """0 et 1 sont les terminaux, les autres identifiants indexent des triplets."""

    def __init__(self, n):
        self.n = n
        self.r = n.bit_length()
        self.nodes = [None, None]
        self.unique = {}
        self.mk_calls = 0
        self.eliminated = 0

    def mk(self, level, low, high):
        self.mk_calls += 1
        if low == high:
            self.eliminated += 1
            return low
        key = (level, low, high)
        known = self.unique.get(key)
        if known is not None:
            return known
        result = len(self.nodes)
        self.nodes.append(key)
        self.unique[key] = result
        return result

    def reachable(self, *roots):
        seen = set()
        pending = list(roots)
        while pending:
            node = pending.pop()
            if node > 1 and node not in seen:
                seen.add(node)
                _, low, high = self.nodes[node]
                pending.extend((low, high))
        return len(seen)

    def evaluate(self, root, x, k):
        while root > 1:
            level, low, high = self.nodes[root]
            if level < self.r:
                bit = (k >> (self.r - 1 - level)) & 1
            else:
                bit = (x >> (level - self.r)) & 1
            root = high if bit else low
        return root

    def validate(self):
        for node in range(2, len(self.nodes)):
            level, low, high = self.nodes[node]
            if self.unique[(level, low, high)] != node or low == high:
                raise AssertionError(("réduction", node))
            if not 0 <= level < self.r + self.n:
                raise AssertionError(("niveau", node))
            for child in (low, high):
                if child >= node or (child > 1 and self.nodes[child][0] <= level):
                    raise AssertionError(("ordre", node, child))


def prefix(manager, entries):
    """Un résidu par code k dans l'ordre numérique, bit fort testé en premier."""
    for level in reversed(range(manager.r)):
        entries = [manager.mk(level, entries[i], entries[i + 1])
                   for i in range(0, len(entries), 2)]
    return entries[0]


def weight(manager):
    # exact[j] reconnaît le poids j du suffixe déjà construit.
    exact = [1]
    for i in reversed(range(manager.n)):
        exact = [manager.mk(manager.r + i, low, high)
                 for low, high in zip(exact + [0], [0] + exact)]
    return prefix(manager, exact + [0] * ((1 << manager.r) - len(exact)))


def selector(manager):
    entries = [0] * (1 << manager.r)
    for k in range(1, manager.n + 1):
        entries[k] = manager.mk(manager.r + k - 1, 0, 1)
    return prefix(manager, entries)


class Apply:
    """Une table par opérateur, indexée par paire commutative de racines."""

    def __init__(self, manager, op):
        self.manager = manager
        self.op = op
        self.memo = {}
        self.calls = 0

    def run(self, a, b):
        self.calls += 1
        if a > b:
            a, b = b, a
        pair = (a, b)
        known = self.memo.get(pair)
        if known is not None:
            return known
        if a == b:
            result = a
        elif a == 0:
            result = 0 if self.op == "AND" else b
        elif a == 1:
            result = b if self.op == "AND" else 1
        else:
            va, la, ha = self.manager.nodes[a]
            vb, lb, hb = self.manager.nodes[b]
            level = min(va, vb)
            if va != level:
                la = ha = a
            if vb != level:
                lb = hb = b
            result = self.manager.mk(level, self.run(la, lb), self.run(ha, hb))
        self.memo[pair] = result
        return result

    def counts(self):
        return {"appels": self.calls, "paires_distinctes": len(self.memo)}


class ExistsPrefix:
    """Au premier x, le sous-graphe est déjà indépendant de tous les bits k."""

    def __init__(self, manager):
        self.manager = manager
        self.disjunction = Apply(manager, "OR")
        self.memo = {}
        self.calls = 0

    def run(self, node):
        self.calls += 1
        known = self.memo.get(node)
        if known is not None:
            return known
        if node < 2 or self.manager.nodes[node][0] >= self.manager.r:
            result = node
        else:
            _, low, high = self.manager.nodes[node]
            result = self.disjunction.run(self.run(low), self.run(high))
        self.memo[node] = result
        return result


def build(n):
    manager = ROBDD(n)
    steps = {}
    times = {}

    def measure(name, operation):
        before = len(manager.unique)
        calls = manager.mk_calls
        reduced = manager.eliminated
        start = perf_counter_ns()
        root = operation()
        times[name] = perf_counter_ns() - start
        created = len(manager.unique) - before
        mk_calls = manager.mk_calls - calls
        omitted = manager.eliminated - reduced
        steps[name] = {
            "accessibles": manager.reachable(root),
            "alloues_etape": created,
            "alloues_cumul": len(manager.unique),
            "appels_mk": mk_calls,
            "tests_redondants_elimines": omitted,
            "triplets_reutilises": mk_calls - omitted - created,
        }
        return root

    r = measure("R", lambda: weight(manager))
    s = measure("S", lambda: selector(manager))
    conjunction = Apply(manager, "AND")
    product = measure("produit", lambda: conjunction.run(r, s))
    steps["produit"]["AND"] = conjunction.counts()
    del conjunction
    projection = ExistsPrefix(manager)
    final = measure("projection", lambda: projection.run(product))
    steps["projection"]["abstraction"] = {
        "appels": projection.calls, "racines_distinctes": len(projection.memo)
    }
    steps["projection"]["OR"] = projection.disjunction.counts()
    if final > 1 and manager.nodes[final][0] < manager.r:
        raise AssertionError("bit de k présent dans la projection")
    manager.validate()
    return manager, (r, s, product, final), {
        "n": n, "bits_k": manager.r,
        "union_accessible_enfants": manager.reachable(r, s),
        "etapes": steps,
    }, times


def verify_small(n):
    manager, (r, s, product, final), _, _ = build(n)
    for x in range(1 << n):
        # L'oracle utilise les positions des bits à 1, sans manipuler de BDD.
        ones = {i + 1 for i in range(n) if x & (1 << i)}
        if manager.evaluate(final, x, 0) != (len(ones) in ones):
            raise AssertionError(("projection", n, x))
        for k in range(1 << manager.r):
            expected = (k == len(ones), k in ones, k == len(ones) and k in ones)
            actual = tuple(manager.evaluate(u, x, k) for u in (r, s, product))
            if actual != expected:
                raise AssertionError(("enfants ou produit", n, x, k, actual, expected))
    return {"n": n, "couples_x_k": 1 << (n + manager.r), "vecteurs_x": 1 << n}


def verify_weights(manager, roots):
    """Pour chaque poids, réaliser les deux valeurs de x_poids si elles existent."""
    r, s, product, final = roots
    checked = 0
    for w in range(manager.n + 1):
        target = 1 << (w - 1) if w else 0
        others = [1 << i for i in range(manager.n) if 1 << i != target]
        for selected in (0, 1):
            needed = w - selected
            if (selected and not target) or not 0 <= needed <= len(others):
                continue
            x = sum(others[:needed]) + selected * target
            if manager.evaluate(final, x, 0) != selected:
                raise AssertionError(("projection à poids fixé", manager.n, w, x))
            for k in range(1 << manager.r):
                bit = bool(1 <= k <= manager.n and x & (1 << (k - 1)))
                actual = tuple(manager.evaluate(u, x, k) for u in (r, s, product))
                if actual != (k == w, bit, k == w and bit):
                    raise AssertionError(("témoin à poids fixé", manager.n, w, x, k))
            checked += 1
    return checked


DEFAULT_SIZES = (2, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40)


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--sortie", type=Path, help="dossier des deux fichiers JSON")
    output.add_argument("--comparer", type=Path, help="résultats structurels attendus")
    parser.add_argument("--tailles", nargs="+", type=int, default=DEFAULT_SIZES)
    args = parser.parse_args()
    if any(n < 1 for n in args.tailles):
        parser.error("les tailles n doivent être positives")

    start = perf_counter_ns()
    tests = [verify_small(n) for n in range(1, 11)]
    tests_ns = perf_counter_ns() - start
    counts = {"tests_exhaustifs": tests, "mesures": []}
    timing = {
        "horloge": "perf_counter_ns", "unite": "ns",
        "python": platform.python_version(), "systeme": platform.system(),
        "architecture": platform.machine(), "tests_exhaustifs": tests_ns, "mesures": [],
    }
    print(" n   r       R       S     AND      ∃k      alloués")
    for n in args.tailles:
        manager, roots, row, times = build(n)
        row["temoins_poids_verifies"] = verify_weights(manager, roots)
        counts["mesures"].append(row)
        timing["mesures"].append({"n": n, "etapes": times})
        sizes = [data["accessibles"] for data in row["etapes"].values()]
        print(f"{n:2} {row['bits_k']:3}", *(f"{size:7}" for size in sizes),
              f"{len(manager.unique):10}", flush=True)
        del manager
    timing["duree_campagne_ns"] = perf_counter_ns() - start
    if platform.system() in {"Darwin", "Linux"}:
        import resource

        raw_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        timing["pic_rss_processus_octets"] = raw_rss if platform.system() == "Darwin" else raw_rss * 1024
    if args.sortie:
        args.sortie.mkdir(parents=True, exist_ok=True)
        write_json(args.sortie / "resultats.json", counts)
        write_json(args.sortie / "chronometrage.json", timing)
    if args.comparer:
        expected = json.loads(args.comparer.read_text(encoding="utf-8"))
        if counts != expected:
            raise SystemExit("Écart dans les mesures structurelles ou la couverture des tests")
        print("Rejeu structurel identique et vérification exhaustive réussie.")


if __name__ == "__main__":
    main()
