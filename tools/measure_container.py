#!/usr/bin/env python3
"""Run one compose service to completion and measure it from the outside.

    python3 tools/measure_container.py --label pandas_1.0 --service pandas \
        --profile baseline --env BASELINE_DATASET=history

Peak memory comes from the container's own cgroup (memory.max_usage_in_bytes
on cgroup v1, memory.peak on v2), sampled every 0.25 s while it runs, so the
figure is what the kernel accounted against the pinned limit; the same
numbers `docker stats` shows. Also records exit code, OOMKilled, wall time,
and the limits the container actually had. Appends one JSON line to
work/evidence/measurements.jsonl and writes the sampled timeline as CSV.
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sh(*a, **k):
    return subprocess.run(list(a), cwd=ROOT, text=True, capture_output=True, **k)


def cg_paths(cid):
    for base in (f"/sys/fs/cgroup/memory/docker/{cid}", f"/sys/fs/cgroup/system.slice/docker-{cid}.scope",
                 f"/sys/fs/cgroup/docker/{cid}"):
        if os.path.isdir(base):
            return base
    return None


def read_int(p):
    try:
        return int(open(p).read().split()[0])
    except Exception:
        return None


def read_rss(base):
    """Anonymous memory (what the process itself holds), excluding page cache."""
    try:
        st = dict(l.split() for l in open(os.path.join(base, "memory.stat")))
        return int(st.get("total_rss", st.get("anon", 0)))
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--service", default="pandas")
    ap.add_argument("--profile", default="baseline")
    ap.add_argument("--env", action="append", default=[])
    ap.add_argument("--cmd", nargs=argparse.REMAINDER, default=[])
    ap.add_argument("--cpus")
    ap.add_argument("--memory")
    a = ap.parse_args()
    env = dict(os.environ)
    for kv in a.env:
        k, v = kv.split("=", 1)
        env[k] = v
    name = f"kk-measure-{a.label}-{int(time.time())}".replace(".", "_")
    cmd = ["docker", "compose", "--profile", a.profile, "run", "-d", "--name", name]
    for kv in a.env:
        cmd += ["-e", kv]
    cmd += [a.service] + a.cmd
    t0 = time.time()
    r = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
    if r.returncode:
        raise SystemExit(r.stderr)
    cid = sh("docker", "inspect", "-f", "{{.Id}}", name).stdout.strip()
    if a.cpus or a.memory:   # only used for the explicitly-labelled "bigger laptop" run
        upd = ["docker", "update"] + (["--cpus", a.cpus] if a.cpus else []) + (
            ["--memory", a.memory, "--memory-swap", a.memory] if a.memory else []) + [cid]
        print(sh(*upd).stdout.strip())
    base = cg_paths(cid)
    timeline, peak, peak_rss = [], 0, 0
    while True:
        st = sh("docker", "inspect", "-f", "{{.State.Running}}", cid).stdout.strip()
        if base:
            use = read_int(os.path.join(base, "memory.usage_in_bytes")) or read_int(os.path.join(base, "memory.current"))
            mx = read_int(os.path.join(base, "memory.max_usage_in_bytes")) or read_int(os.path.join(base, "memory.peak"))
            rss = read_rss(base)
            if use is not None:
                timeline.append((round(time.time() - t0, 2), use, rss))
            peak_rss = max(peak_rss, rss or 0)
            peak = max(peak, mx or 0, use or 0)
        if st != "true":
            break
        time.sleep(0.25)
    info = json.loads(sh("docker", "inspect", cid).stdout)[0]
    wall = time.time() - t0
    logs = sh("docker", "logs", cid)
    res = {
        "label": a.label, "when": dt.datetime.now(dt.timezone.utc).replace(tzinfo=None).isoformat(timespec="seconds") + "Z",
        "service": a.service, "env": a.env, "exit_code": info["State"]["ExitCode"],
        "oom_killed": info["State"]["OOMKilled"], "wall_seconds": round(wall, 1),
        "peak_memory_bytes": peak, "peak_memory_gib": round(peak / 2**30, 3),
        "peak_rss_bytes": peak_rss, "peak_rss_gib": round(peak_rss / 2**30, 3),
        "limit_memory_bytes": info["HostConfig"]["Memory"], "limit_cpus": info["HostConfig"]["NanoCpus"] / 1e9,
        "stdout_tail": (logs.stdout + logs.stderr)[-1500:],
    }
    os.makedirs(os.path.join(ROOT, "work/evidence/baseline"), exist_ok=True)
    with open(os.path.join(ROOT, "work/evidence/baseline", f"{a.label}_memory.csv"), "w") as f:
        f.write("seconds,cgroup_usage_bytes,rss_bytes\n" + "".join(f"{t},{m},{r}\n" for t, m, r in timeline))
    with open(os.path.join(ROOT, "work/evidence/measurements.jsonl"), "a") as f:
        f.write(json.dumps(res) + "\n")
    sh("docker", "rm", cid)
    print(json.dumps({k: v for k, v in res.items() if k != "stdout_tail"}, indent=1))
    print(res["stdout_tail"])


if __name__ == "__main__":
    main()
