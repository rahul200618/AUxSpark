import heapq


def _topological_sort(deps):
    prerequisites = {
        task: set(task_prerequisites)
        for task, task_prerequisites in deps.items()
    }

    nodes = set(prerequisites)
    for task_prerequisites in prerequisites.values():
        nodes.update(task_prerequisites)
    for node in nodes:
        prerequisites.setdefault(node, set())

    successors = {node: set() for node in nodes}
    indegree = {
        node: len(task_prerequisites)
        for node, task_prerequisites in prerequisites.items()
    }
    for task, task_prerequisites in prerequisites.items():
        for prerequisite in task_prerequisites:
            successors[prerequisite].add(task)

    ready = [node for node, degree in indegree.items() if degree == 0]
    heapq.heapify(ready)
    order = []

    while ready:
        task = heapq.heappop(ready)
        order.append(task)
        for successor in successors[task]:
            indegree[successor] -= 1
            if indegree[successor] == 0:
                heapq.heappush(ready, successor)

    return order, len(order) != len(nodes)


def has_cycle(deps):
    _, cyclic = _topological_sort(deps)
    return cyclic


def topological_order(deps):
    order, cyclic = _topological_sort(deps)
    return [] if cyclic else order


def count_retries(runs):
    return sum(max(run["attempts"] - 1, 0) for run in runs)
