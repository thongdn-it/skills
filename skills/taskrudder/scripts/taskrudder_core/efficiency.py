"""Measure observed time and cost without imputing missing values."""

from statistics import median

from taskrudder_core.cohorts import instant


def time_cost(runs: list[dict], accepted_count: int) -> dict:
    if accepted_count < 0:
        raise ValueError("accepted count cannot be negative")
    lead, cycle, human, runtime = [], [], [], []
    costs, pools, subscriptions, costed = {}, {}, {}, 0
    interventions = {level: 0 for level in range(5)}
    for run in runs:
        intervention = run.get("intervention")
        if intervention is not None and not isinstance(intervention, dict):
            raise ValueError("intervention must include level and evidence")
        if intervention is not None and intervention.get("evidence"):
            level = intervention.get("level")
            if type(level) is not int or level not in interventions:
                raise ValueError("intervention level must be between 0 and 4")
            interventions[level] += 1
        for start, end, values in (
            ("created", "accepted", lead),
            ("started", "accepted", cycle),
            ("started", "ended", runtime),
        ):
            if run.get(start) and run.get(end):
                hours = (instant(run[end]) - instant(run[start])).total_seconds() / 3600
                if hours < 0:
                    raise ValueError("negative elapsed time")
                values.append(hours)
        if run.get("human_minutes") is not None:
            human.append(run["human_minutes"])
        cost = run.get("cost")
        if cost is not None:
            currency = run.get("currency")
            if not currency or cost < 0:
                raise ValueError("cost requires currency and nonnegative amount")
            pool = run.get("subscription_pool")
            if pool:
                if pool in pools:
                    if pools[pool] != (currency, cost):
                        raise ValueError("conflicting subscription pool cost")
                    continue
                pools[pool] = (currency, cost)
                subscriptions[currency] = subscriptions.get(currency, 0) + cost
            else:
                costs[currency] = costs.get(currency, 0) + cost
            costed += 1

    def med(xs):
        return median(xs) if xs else None

    return {
        "lead_hours": med(lead),
        "cycle_hours": med(cycle),
        "runtime_hours": med(runtime),
        "human_minutes": sum(human) if human else None,
        "cost_by_currency": costs,
        "subscription_by_currency": subscriptions,
        "intervention_levels": interventions,
        "cost_per_accepted": {
            c: v / accepted_count if accepted_count else None for c, v in costs.items()
        },
        "coverage": {
            "runs": len(runs),
            "costed": costed,
            "human_effort": len(human),
            "lead": len(lead),
            "cycle": len(cycle),
            "intervention": sum(interventions.values()),
        },
    }
