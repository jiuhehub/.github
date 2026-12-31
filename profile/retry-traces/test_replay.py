import unittest

from replay import Scheduler, STRATEGIES, replay


class ReplayTest(unittest.TestCase):
    def test_normal_call(self):
        for strategy in STRATEGIES:
            with self.subTest(strategy=strategy):
                run = replay(strategy, "none")
                self.assertEqual(len(run["attempts"]), 1)
                self.assertEqual(run["jobs"], 1)

    def test_request_lost_before_creation(self):
        for strategy in STRATEGIES:
            with self.subTest(strategy=strategy):
                run = replay(strategy, "request-lost")
                self.assertIsNone(run["attempts"][0]["scheduled_job"])
                self.assertEqual(run["jobs"], 1)
                self.assertEqual(run["reply"], "job-01")

    def test_new_key_after_lost_reply(self):
        run = replay("new-key", "reply-lost")
        self.assertEqual(run["jobs"], 2)
        self.assertEqual(run["reply"], "job-02")
        self.assertEqual([a["outcome"] for a in run["attempts"]], ["created", "created"])

    def test_same_key_after_lost_reply(self):
        run = replay("same-key", "reply-lost")
        self.assertEqual(run["jobs"], 1)
        self.assertEqual(run["reply"], "job-01")
        self.assertEqual([a["outcome"] for a in run["attempts"]], ["created", "reused"])

    def test_client_cannot_distinguish_two_timeouts(self):
        first = [replay("same-key", f)["attempts"][0]
                 for f in ("request-lost", "reply-lost")]
        self.assertEqual([a["reply"] for a in first], [None, None])
        self.assertEqual([a["scheduled_job"] for a in first], [None, "job-01"])

    def test_different_task_rejected(self):
        scheduler = Scheduler()
        scheduler.submit("A", "task-1")
        with self.assertRaises(ValueError):
            scheduler.submit("A", "task-2")
        self.assertEqual(len(scheduler.jobs), 1)


if __name__ == "__main__":
    unittest.main()
