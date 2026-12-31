# Request timeouts and duplicate jobs

[中文说明](README.zh-CN.md) · [Source](replay.py) · [Tests](test_replay.py)

A timeout tells an agent that it has no reply. It cannot tell the agent whether the scheduler received the request. This small Python simulation lets you compare both failures.

## Local setup

Use Python 3.9 or later. The example runs locally with the standard library. It needs no API key, model, or cloud account.

1. Save [replay.py](replay.py) and [test_replay.py](test_replay.py) in the same folder.
2. In that folder, run the commands below. On Windows you can use `py` in place of `python3`.

```sh
python3 replay.py
python3 replay.py --fault request-lost
python3 replay.py --fault none
python3 -m unittest -v
```

## Retrying after a lost reply

The default run creates the job, loses the reply and lets the agent retry once. Each row starts with an empty scheduler. The columns show the retry policy, the sequence of request keys, the job ID returned to the agent and the total queue size.

```text
new-key  | A -> B | job-02 | jobs=2
same-key | A -> A | job-01 | jobs=1
```

The scheduler stores a mapping from each request key to the job it created. Reusing key A retrieves the original job, even when the first acknowledgment is lost. Reusing key A for a different task raises an error.

## Comparing failure modes

| First call | Agent sees | Jobs after a new key | Jobs after the same key |
| --- | --- | ---: | ---: |
| Normal delivery | Job ID | 1 | 1 |
| Request lost before acceptance | Timeout | 1 | 1 |
| Reply lost after acceptance | Timeout | 2 | 1 |

Run `python3 replay.py --json` to compare `scheduled_job` (the scheduler's internal state) with `reply` (what the agent received). The agent never sees the scheduler's private trace during the retry.

## Scope

This is a deterministic example with serial calls, one tenant, in-memory storage, and no key expiry. A real scheduler must support idempotency, keep the key long enough and coordinate concurrent submissions. When the service cannot do that, query job status or ask for confirmation before repeating a costly action.

The counts describe the simulator. They say nothing about an AI model's accuracy or a production cluster's performance.
