from data_structures import LinkedQueue, LinkedPriorityQueue


def _prepare_processes(processes):
    """Clone input process records with original index for deterministic tie-breaking."""
    cloned = []
    for idx, proc in enumerate(processes):
        cloned.append({
            "pid": str(proc["pid"]),
            "arrival": int(proc["arrival"]),
            "burst": int(proc["burst"]),
            "priority": int(proc["priority"]),
            "remaining": int(proc["burst"]),
            "order": idx
        })
    return cloned


def run_fcfs(processes):
    """First-Come, First-Served (Non-Preemptive) using LinkedQueue."""
    procs = _prepare_processes(processes)
    sorted_by_arrival = sorted(procs, key=lambda p: (p["arrival"], p["order"]))

    ready_queue = LinkedQueue()
    gantt = []
    results_map = {}

    current_time = 0
    idx = 0
    total = len(sorted_by_arrival)

    while idx < total or not ready_queue.is_empty():
        while idx < total and sorted_by_arrival[idx]["arrival"] <= current_time:
            ready_queue.enqueue(sorted_by_arrival[idx])
            idx += 1

        if ready_queue.is_empty():
            next_arrival = sorted_by_arrival[idx]["arrival"]
            gantt.append({
                "pid": "Idle",
                "start": current_time,
                "end": next_arrival
            })
            current_time = next_arrival
            continue

        proc = ready_queue.dequeue()
        start_time = current_time
        end_time = current_time + proc["burst"]

        gantt.append({
            "pid": proc["pid"],
            "start": start_time,
            "end": end_time
        })

        current_time = end_time
        turnaround = end_time - proc["arrival"]
        waiting = turnaround - proc["burst"]

        results_map[proc["pid"]] = {
            "pid": proc["pid"],
            "arrival": proc["arrival"],
            "burst": proc["burst"],
            "priority": proc["priority"],
            "finish": end_time,
            "turnaround": turnaround,
            "waiting": waiting
        }

    ordered_results = [results_map[p["pid"]] for p in procs]
    return gantt, ordered_results


def run_round_robin(processes, quantum):
    """Round Robin (Preemptive time-sliced) using LinkedQueue."""
    procs = _prepare_processes(processes)
    sorted_by_arrival = sorted(procs, key=lambda p: (p["arrival"], p["order"]))

    ready_queue = LinkedQueue()
    gantt = []
    results_map = {}

    current_time = 0
    idx = 0
    total = len(sorted_by_arrival)

    while idx < total and sorted_by_arrival[idx]["arrival"] <= current_time:
        ready_queue.enqueue(sorted_by_arrival[idx])
        idx += 1

    while idx < total or not ready_queue.is_empty():
        if ready_queue.is_empty():
            next_arrival = sorted_by_arrival[idx]["arrival"]
            gantt.append({
                "pid": "Idle",
                "start": current_time,
                "end": next_arrival
            })
            current_time = next_arrival
            while idx < total and sorted_by_arrival[idx]["arrival"] <= current_time:
                ready_queue.enqueue(sorted_by_arrival[idx])
                idx += 1
            continue

        proc = ready_queue.dequeue()
        exec_slice = min(quantum, proc["remaining"])
        start_time = current_time
        end_time = current_time + exec_slice

        gantt.append({
            "pid": proc["pid"],
            "start": start_time,
            "end": end_time
        })

        current_time = end_time
        proc["remaining"] -= exec_slice

        # Enqueue newly arrived processes before re-queueing the preempted process
        while idx < total and sorted_by_arrival[idx]["arrival"] <= current_time:
            ready_queue.enqueue(sorted_by_arrival[idx])
            idx += 1

        if proc["remaining"] > 0:
            ready_queue.enqueue(proc)
        else:
            turnaround = end_time - proc["arrival"]
            waiting = turnaround - proc["burst"]
            results_map[proc["pid"]] = {
                "pid": proc["pid"],
                "arrival": proc["arrival"],
                "burst": proc["burst"],
                "priority": proc["priority"],
                "finish": end_time,
                "turnaround": turnaround,
                "waiting": waiting
            }

    ordered_results = [results_map[p["pid"]] for p in procs]
    return gantt, ordered_results


def run_priority(processes):
    """Non-Preemptive Priority Scheduling (lowest number = highest priority) using LinkedPriorityQueue."""
    procs = _prepare_processes(processes)
    sorted_by_arrival = sorted(procs, key=lambda p: (p["arrival"], p["order"]))

    ready_pq = LinkedPriorityQueue()
    gantt = []
    results_map = {}

    current_time = 0
    idx = 0
    total = len(sorted_by_arrival)

    while idx < total or not ready_pq.is_empty():
        while idx < total and sorted_by_arrival[idx]["arrival"] <= current_time:
            p = sorted_by_arrival[idx]
            ready_pq.enqueue(p, (p["priority"], p["arrival"], p["order"]))
            idx += 1

        if ready_pq.is_empty():
            next_arrival = sorted_by_arrival[idx]["arrival"]
            gantt.append({
                "pid": "Idle",
                "start": current_time,
                "end": next_arrival
            })
            current_time = next_arrival
            continue

        proc = ready_pq.dequeue()
        start_time = current_time
        end_time = current_time + proc["burst"]

        gantt.append({
            "pid": proc["pid"],
            "start": start_time,
            "end": end_time
        })

        current_time = end_time
        turnaround = end_time - proc["arrival"]
        waiting = turnaround - proc["burst"]

        results_map[proc["pid"]] = {
            "pid": proc["pid"],
            "arrival": proc["arrival"],
            "burst": proc["burst"],
            "priority": proc["priority"],
            "finish": end_time,
            "turnaround": turnaround,
            "waiting": waiting
        }

    ordered_results = [results_map[p["pid"]] for p in procs]
    return gantt, ordered_results