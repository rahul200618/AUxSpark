SAMPLE_RUNS = [
    {"run_id": 1, "params": {"C": 0.1}, "metrics": {"f1": 0.71, "loss": 0.44}},
    {"run_id": 2, "params": {"C": 1.0}, "metrics": {"f1": 0.83, "loss": 0.30}},
    {"run_id": 3, "params": {"C": 2.0}, "metrics": {"f1": 0.83, "loss": 0.25}},
    {"run_id": 4, "params": {"C": 5.0}, "metrics": {"loss": 0.22}},
]

def record_run(store, params, metrics):
    """Append a run (run_id = len(store)+1) with copies of params/metrics; return run_id."""
    run_id = len(store) + 1
    store.append({
        "run_id": run_id,
        "params": params.copy(),
        "metrics": metrics.copy(),
    })
    return run_id

def best_run(store, metric, mode="max"):
    """Return run_id of the run optimizing `metric` (mode 'max' or 'min'),
    breaking ties by smallest run_id. Return -1 if no run has the metric."""
    if mode not in ("max", "min"):
        raise ValueError("mode must be 'max' or 'min'")

    runs = [run for run in store if metric in run["metrics"]]
    if not runs:
        return -1

    best = runs[0]
    for run in runs[1:]:
        value = run["metrics"][metric]
        best_value = best["metrics"][metric]
        if (
            (mode == "max" and value > best_value)
            or (mode == "min" and value < best_value)
            or (value == best_value and run["run_id"] < best["run_id"])
        ):
            best = run
    return best["run_id"]

def get_metric(store, run_id, metric):
    """Return round(metric value, 2) for run_id, or None if the run is absent."""
    for run in store:
        if run["run_id"] == run_id:
            if metric not in run["metrics"]:
                return None
            return round(run["metrics"][metric], 2)
    return None
