#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///

NOTES = {
    "runtime.txt": "A runtime enforces limits such as paths, timeouts, and permissions.",
    "quotas.txt": "Free API access usually comes with quotas such as daily request caps and rate limits.",
    "agents.txt": "An agentic system lets the model choose some next steps inside a bounded loop.",
}

TOOLS = {
    "search_notes": lambda query: [
        name for name, text in NOTES.items()
        if query.lower() in name.lower() or query.lower() in text.lower()
    ],
    "read_note": lambda name: NOTES[name],
}


def planner(task, trace):
    task_l = task.lower()
    need_runtime = "runtime" in task_l
    need_quota = "quota" in task_l or "rate limit" in task_l or "cap" in task_l
    if not trace:
        query = "limit" if need_runtime and need_quota else "runtime" if need_runtime else "quota" if need_quota else "agent"
        return {"type": "tool", "tool": "search_notes", "args": {"query": query}}

    last = trace[-1]
    if last["action"]["tool"] == "search_notes":
        matches = last["result"]
        if not matches:
            return {"type": "finish", "answer": "No relevant note found."}
        return {"type": "tool", "tool": "read_note", "args": {"name": matches[0]}}

    if last["action"]["tool"] == "read_note":
        read_names = [step["action"]["args"]["name"] for step in trace if step["action"]["tool"] == "read_note"]
        if need_runtime and "runtime.txt" not in read_names:
            return {"type": "tool", "tool": "read_note", "args": {"name": "runtime.txt"}}

        if need_quota and "quotas.txt" not in read_names:
            return {"type": "tool", "tool": "read_note", "args": {"name": "quotas.txt"}}

        parts = [NOTES[name] for name in read_names]
        return {"type": "finish", "answer": " ".join(parts)}

    return {"type": "finish", "answer": "I do not know"}


def run_agent(task, max_steps=5):
    trace = []
    for step in range(max_steps):
        action = planner(task, trace)

        if action["type"] == "finish":
            return {"answer": action["answer"], "trace": trace}

        if action["type"] != "tool" or action["tool"] not in TOOLS:
            return {"error": "invalid action", "trace": trace}

        result = TOOLS[action["tool"]](**action["args"])
        trace.append({"step": step + 1, "action": action, "result": result})

    return {"error": "max_steps reached", "trace": trace}


if __name__ == "__main__":

    print(run_agent("What limits does the runtime enforce, and what quotas apply to free API access?"))
