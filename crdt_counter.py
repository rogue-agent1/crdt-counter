#!/usr/bin/env python3
"""crdt_counter - CRDT G-Counter and PN-Counter."""
import sys
class GCounter:
    def __init__(s,node_id,nodes):s.id=node_id;s.counts={n:0 for n in nodes}
    def increment(s,n=1):s.counts[s.id]+=n
    def value(s):return sum(s.counts.values())
    def merge(s,other):
        for n in s.counts:s.counts[n]=max(s.counts[n],other.counts.get(n,0))
    def __repr__(s):return f"GCounter({s.value()})"
class PNCounter:
    def __init__(s,node_id,nodes):s.pos=GCounter(node_id,nodes);s.neg=GCounter(node_id,nodes)
    def increment(s,n=1):s.pos.increment(n)
    def decrement(s,n=1):s.neg.increment(n)
    def value(s):return s.pos.value()-s.neg.value()
    def merge(s,other):s.pos.merge(other.pos);s.neg.merge(other.neg)
    def __repr__(s):return f"PNCounter({s.value()})"
class GSet:
    def __init__(s):s.items=set()
    def add(s,item):s.items.add(item)
    def contains(s,item):return item in s.items
    def merge(s,other):s.items|=other.items
    def __repr__(s):return f"GSet({s.items})"
if __name__=="__main__":
    nodes=["A","B","C"]
    a,b,c=[PNCounter(n,nodes) for n in nodes]
    a.increment(5);b.increment(3);c.decrement(2)
    a.merge(b);a.merge(c);b.merge(a);c.merge(a)
    print(f"A={a}, B={b}, C={c} (all should be 6)")
