#!/usr/bin/env python3
"""Compare hierarchical generation workflows using an existing llama-server.
Not a native next-concept model. Requires an already running local server.
"""
import argparse
import json
import time
import urllib.request

TASKS = [
    {"id": "binary_search", "task": "Explain binary search to a beginner in 120-160 words. Cover sorted input, midpoint comparison, halving the search interval, and logarithmic complexity."},
    {"id": "cache", "task": "Explain a CPU cache in 120-160 words. Cover locality, cache hits, misses, and the difference between cache capacity and latency."},
    {"id": "backup", "task": "Explain a reliable file backup strategy in 120-160 words. Cover multiple copies, a separate location, restore testing, and version history."},
]
MODES = {
    "direct": None,
    "words": "Return a compact plan as 12-20 keywords.",
    "sentences": "Return a plan as 4-6 complete factual sentences.",
    "blocks": "Return a plan as 3 semantic blocks, each containing key facts and their relationships.",
    "document": "Return a single structured document-level plan containing the thesis, facts, dependencies and conclusion.",
}

class Client:
    def __init__(self, base, model):
        self.base, self.model = base.rstrip("/"), model
    def call(self, prompt, limit, seed):
        body = {"model": self.model, "messages": [{"role":"user","content":prompt}],
                "max_tokens":limit,"temperature":0,"seed":seed,"stream":False}
        req = urllib.request.Request(self.base + "/chat/completions",
            data=json.dumps(body).encode(), headers={"Content-Type":"application/json"})
        start = time.perf_counter()
        with urllib.request.urlopen(req, timeout=300) as response:
            result = json.load(response)
        elapsed = time.perf_counter() - start
        choice = result["choices"][0]
        return {"text": choice["message"].get("content") or "", "seconds":elapsed,
                "usage":result.get("usage",{}),"finish_reason":choice.get("finish_reason"),
                "timings":result.get("timings",{})}

def run(client, task, mode, seed):
    plan = None
    if MODES[mode]:
        plan = client.call(task["task"]+"\nDo not write the final article. "+MODES[mode], 256, seed)
    prompt = task["task"]
    if plan:
        prompt += "\nUse this plan as a candidate, correcting mistakes rather than blindly copying it:\n"+plan["text"]
    answer = client.call(prompt, 384, seed)
    calls = [x for x in (plan,answer) if x is not None]
    keys = ("prompt_tokens","completion_tokens","total_tokens")
    tokens = {k:sum(x["usage"][k] for x in calls) if all(k in x["usage"] for x in calls) else None for k in keys}
    return {"task":task["id"],"mode":mode,"seed":seed,"plan":plan,"answer":answer,
            "total_seconds":sum(x["seconds"] for x in calls),"total_usage":tokens,
            "output_words":len(answer["text"].split()),
            "quality_status":"requires independent review"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--base-url",default="http://127.0.0.1:8080/v1")
    p.add_argument("--model",required=True)
    p.add_argument("--repeats",type=int,default=3)
    p.add_argument("--output",default="semantic_workflows.jsonl")
    args=p.parse_args()
    if args.repeats<1: p.error("repeats must be positive")
    client=Client(args.base_url,args.model)
    # Warm-up excluded from recorded trials; rotate order to reduce order bias.
    client.call("Reply with OK.",16,0)
    modes=list(MODES)
    with open(args.output,"x",encoding="utf-8") as f:
        for i in range(args.repeats):
            order=modes[i%len(modes):]+modes[:i%len(modes)]
            for task in TASKS:
                for mode in order:
                    record=run(client,task,mode,i)
                    f.write(json.dumps(record,ensure_ascii=False)+"\n")
                    f.flush()
                    print(task["id"],mode,round(record["total_seconds"],3),record["total_usage"],flush=True)

if __name__=="__main__":
    main()
