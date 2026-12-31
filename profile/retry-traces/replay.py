"""Replay a scheduler timeout without any external service. Python 3.9+."""
import argparse
import json
from dataclasses import asdict, dataclass
from typing import Dict, List, Optional

FAULTS = ("none", "request-lost", "reply-lost")
STRATEGIES = ("new-key", "same-key")


@dataclass(frozen=True)
class Job:
    job_id: str
    task: str


@dataclass(frozen=True)
class Attempt:
    key: str
    outcome: str
    scheduled_job: Optional[str]
    reply: Optional[str]


class Scheduler:
    """One process, one tenant, serial calls, and no key expiry."""

    def __init__(self):
        self.jobs: Dict[str, Job] = {}
        self.trace: List[Attempt] = []

    def submit(self, key: str, task: str, fault: str = "none") -> str:
        if fault not in FAULTS:
            raise ValueError("Unknown fault")
        if fault == "request-lost":
            self.trace.append(Attempt(key, "dropped", None, None))
            raise TimeoutError("No response")

        job = self.jobs.get(key)
        if job is not None:
            if job.task != task:
                raise ValueError("The same key cannot be used for a different task")
            outcome = "reused"
        else:
            job = Job(f"job-{len(self.jobs) + 1:02d}", task)
            self.jobs[key] = job
            outcome = "created"

        reply = None if fault == "reply-lost" else job.job_id
        self.trace.append(Attempt(key, outcome, job.job_id, reply))
        if reply is None:
            raise TimeoutError("No response")
        return reply


def replay(strategy: str, fault: str) -> dict:
    """Run one logical operation, with at most one retry."""
    if strategy not in STRATEGIES:
        raise ValueError("Unknown retry strategy")
    scheduler = Scheduler()
    key = "A"
    task = "build-report"
    try:
        reply = scheduler.submit(key, task, fault)
    except TimeoutError:
        retry_key = key if strategy == "same-key" else "B"
        reply = scheduler.submit(retry_key, task)
    return {
        "strategy": strategy,
        "fault": fault,
        "attempts": [asdict(event) for event in scheduler.trace],
        "reply": reply,
        "jobs": len(scheduler.jobs),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fault", choices=FAULTS, default="reply-lost")
    parser.add_argument("--json", action="store_true", help="include ground truth")
    args = parser.parse_args()
    results = [replay(strategy, args.fault) for strategy in STRATEGIES]
    if args.json:
        print(json.dumps(results, indent=2))
        return
    for result in results:
        keys = " -> ".join(event["key"] for event in result["attempts"])
        print(f'{result["strategy"]:8} | {keys:6} | {result["reply"]} | jobs={result["jobs"]}')


if __name__ == "__main__":
    main()
