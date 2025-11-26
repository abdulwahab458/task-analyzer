from datetime import date, datetime
import math



def detect_cycles(tasks):
    
    graph = {task["id"]: task.get("dependencies", []) for task in tasks}

    visited = set()
    stack = set()
    cycles = []

    def dfs(node, path):
        if node in stack:
            cycle_start = path.index(node)
            cycles.append(path[cycle_start:])
            return

        if node in visited:
            return

        visited.add(node)
        stack.add(node)

        for dep in graph.get(node, []):
            if dep in graph:  
                dfs(dep, path + [dep])

        stack.remove(node)

    for t in graph:
        dfs(t, [t])

    return cycles




def normalize(value, min_val, max_val):
    """Normalize a number to a 0-1 range."""
    if max_val == min_val:
        return 0
    return (value - min_val) / (max_val - min_val)


def compute_priority_scores(tasks, weights=None):
    """
    Compute priority score for each task based on:
        - urgency
        - importance
        - effort
        - dependencies (how many tasks depend on this task)
    """

    today = date.today()

 
    default_weights = {
        "urgency": 0.35,
        "importance": 0.35,
        "effort": 0.15,
        "dependency": 0.15,
    }

    if weights is None:
        weights = default_weights
    else:
    
        merged = default_weights.copy()
        merged.update(weights)
        weights = merged


    dependents_count = {task["id"]: 0 for task in tasks}

    for t in tasks:
        for dep in t.get("dependencies", []):
            if dep in dependents_count:
                dependents_count[dep] += 1

    max_dependents = max(dependents_count.values()) if dependents_count else 1

  

    scored = []

    for t in tasks:
    
        due = t.get("due_date", None)
        if due:
            if isinstance(due, str):
                due = datetime.strptime(due, "%Y-%m-%d").date()

            days_diff = (due - today).days

            if days_diff < 0:  
                # Past due → very urgent (cap at 30 days)
                urgency = 1.0
            else:
                # Due soon (< 30 days → high urgency)
                urgency = max(0.0, 1 - (days_diff / 30))
        else:
            urgency = 0.1  # no due date → weak urgency

        # ---- Importance ----
        importance = t.get("importance", 5) / 10   # normalized 1–10 → 0–1

        # ---- Effort (inverse) ----
        hrs = t.get("estimated_hours", 1)
        effort = 1 / (1 + math.log(1 + hrs))  # favors smaller tasks

        # ---- Dependency score ----
        d_count = dependents_count[t["id"]]
        dependency = normalize(d_count, 0, max_dependents) if max_dependents > 0 else 0

        
        score = (
            weights["urgency"] * urgency +
            weights["importance"] * importance +
            weights["effort"] * effort +
            weights["dependency"] * dependency
        )

        final_score = round(score * 100, 2)

        # Biggest contributing factor used for explanation
        components = {
            "urgency": round(urgency, 3),
            "importance": round(importance, 3),
            "effort": round(effort, 3),
            "dependency": round(dependency, 3),
        }

        max_key = max(components, key=components.get)

        reason = {
            "urgency": "Due soon or overdue",
            "importance": "Highly important task",
            "effort": "Quick task (low effort)",
            "dependency": "Blocks other tasks",
        }[max_key]

        scored.append({
            "id": t["id"],
            "title": t["title"],
            "computed_score": final_score,
            "components": components,
            "explanation": reason,
            "due_date": t.get("due_date"),
            "estimated_hours": hrs,
            "importance": t.get("importance", 5),
            "dependencies": t.get("dependencies", []),
        })

    # Return highest → lowest
    scored.sort(key=lambda x: x["computed_score"], reverse=True)
    return scored
