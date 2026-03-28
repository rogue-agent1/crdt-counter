#!/usr/bin/env python3
"""CRDTs: G-Counter, PN-Counter, G-Set, OR-Set."""
import sys
class GCounter:
    def __init__(self,node): self.node=node;self.counts={}
    def inc(self,n=1): self.counts[self.node]=self.counts.get(self.node,0)+n
    def value(self): return sum(self.counts.values())
    def merge(self,other):
        for k,v in other.counts.items(): self.counts[k]=max(self.counts.get(k,0),v)
    def __repr__(self): return f"GCounter({self.value()}, {self.counts})"
class PNCounter:
    def __init__(self,node): self.p=GCounter(node);self.n=GCounter(node)
    def inc(self,v=1): self.p.inc(v)
    def dec(self,v=1): self.n.inc(v)
    def value(self): return self.p.value()-self.n.value()
    def merge(self,other): self.p.merge(other.p);self.n.merge(other.n)
class ORSet:
    def __init__(self): self.elements={};self.tombstones=set();self._tag=0
    def add(self,elem): self._tag+=1;tag=f"t{self._tag}";self.elements.setdefault(elem,set()).add(tag)
    def remove(self,elem):
        if elem in self.elements: self.tombstones.update(self.elements[elem]);del self.elements[elem]
    def value(self): return set(self.elements.keys())
    def merge(self,other):
        for elem,tags in other.elements.items():
            live=tags-self.tombstones
            if live: self.elements.setdefault(elem,set()).update(live)
        self.tombstones.update(other.tombstones)
        for elem in list(self.elements):
            self.elements[elem]-=self.tombstones
            if not self.elements[elem]: del self.elements[elem]
def main():
    print("G-Counter:")
    a,b=GCounter("A"),GCounter("B")
    a.inc(3);b.inc(5);a.merge(b)
    print(f"  A+3, B+5, merge → {a.value()}")
    print("\nPN-Counter:")
    p=PNCounter("X");p.inc(10);p.dec(3)
    print(f"  +10 -3 = {p.value()}")
    print("\nOR-Set:")
    s=ORSet();s.add("x");s.add("y");s.add("z")
    s.remove("y")
    print(f"  add x,y,z; remove y → {s.value()}")
if __name__=="__main__": main()
