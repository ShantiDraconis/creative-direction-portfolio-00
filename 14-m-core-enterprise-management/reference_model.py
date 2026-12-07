"""Independent operational adapter prototype; not safety certification."""
from fractions import Fraction

def rate(incidents, exposure):
    if type(incidents) is not int or type(exposure) is not int or incidents < 0 or exposure <= 0:
        return None
    return Fraction(1000 * incidents, exposure)

def acyclic(graph):
    active, done = set(), set()
    def visit(node):
        if node in active or node not in graph:
            return False
        if node in done:
            return True
        active.add(node)
        if not all(visit(dep) for dep in graph[node]):
            return False
        active.remove(node)
        done.add(node)
        return True
    return bool(graph) and all(visit(n) for n in graph)

def admissible(graph, cost_pence, budget_pence, evidence_complete, safety_approved, human_approved):
    return (type(cost_pence) is int and type(budget_pence) is int
            and 0 <= cost_pence <= budget_pence
            and evidence_complete is True and safety_approved is True
            and human_approved is True and acyclic(graph))

if __name__ == '__main__':
    assert rate(5, 5000) == rate(10, 10000) == 1
    assert rate(0, 0) is None
    assert not acyclic({'a': ['b'], 'b': ['a']})
    assert not acyclic({'a': ['missing']})
    assert admissible({'decision': ['baseline'], 'baseline': []}, 10, 20, True, True, True)
    assert not admissible({'baseline': []}, 30, 20, True, True, True)
    assert not admissible({'baseline': []}, 10, 20, True, False, True)
    print('Reference assertions passed')
