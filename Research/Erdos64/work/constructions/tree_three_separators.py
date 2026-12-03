"""Classify the surviving rooted regions with at most three attachment vertices."""
from collections import Counter, defaultdict
from verify_treewidth_three import main


def report():
    stats = defaultdict(Counter)
    records = []
    for graph in main():
        bag = tuple(u for u in range(4) if graph[u])
        active = [u for u,row in enumerate(graph) if row]
        order = len(active)
        stats[len(bag)][order] += 1
        if len(bag)<=3 and order>len(bag):
            records.append((bag,order,tuple(sorted(len(graph[u]) for u in bag)),
                            tuple(sorted(len(graph[u]) for u in active if u not in bag))))
    for n,s in sorted(stats.items()):
        print(n,sorted(s.items()))
    for r in sorted(records,key=lambda x:(len(x[0]),x[1],x[2])):
        print(len(r[0]),*r[1:])


if __name__=='__main__':
    report()
