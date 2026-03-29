#!/usr/bin/env python3
"""CRDTs — conflict-free replicated counters."""
import sys

class GCounter:
    """Grow-only counter."""
    def __init__(self, node_id, nodes):
        self.id = node_id
        self.counts = {n: 0 for n in nodes}
    def increment(self, amount=1):
        self.counts[self.id] += amount
    def value(self):
        return sum(self.counts.values())
    def merge(self, other):
        for n in self.counts:
            self.counts[n] = max(self.counts[n], other.counts.get(n, 0))
    def __repr__(self):
        return f"GCounter({self.id}, val={self.value()}, {self.counts})"

class PNCounter:
    """Positive-Negative counter (supports decrement)."""
    def __init__(self, node_id, nodes):
        self.p = GCounter(node_id, nodes)
        self.n = GCounter(node_id, nodes)
    def increment(self, amount=1):
        self.p.increment(amount)
    def decrement(self, amount=1):
        self.n.increment(amount)
    def value(self):
        return self.p.value() - self.n.value()
    def merge(self, other):
        self.p.merge(other.p)
        self.n.merge(other.n)
    def __repr__(self):
        return f"PNCounter(val={self.value()}, +{self.p.value()}-{self.n.value()})"

if __name__ == "__main__":
    nodes = ["A", "B", "C"]
    counters = {n: PNCounter(n, nodes) for n in nodes}
    counters["A"].increment(5)
    counters["B"].increment(3)
    counters["C"].decrement(2)
    print("Before merge:")
    for n, c in counters.items(): print(f"  {n}: {c}")
    for n1 in nodes:
        for n2 in nodes:
            if n1 != n2: counters[n1].merge(counters[n2])
    print("\nAfter merge (all converge):")
    for n, c in counters.items(): print(f"  {n}: {c}")
