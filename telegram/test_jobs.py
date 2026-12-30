import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import bot
import jobs


class QueueTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        location = patch.object(jobs, "DATABASE", Path(temp.name) / "queue.db")
        location.start()
        self.addCleanup(location.stop)
        self.db = jobs.connect()
        self.addCleanup(self.db.close)
        jobs.initialize(self.db)

    def receive(self, index, text, sender=42, kind="private", **extra):
        message = {"message_id": index, "text": text, "from": {"id": sender},
                   "chat": {"id": sender, "type": kind}, **extra}
        jobs.receive(self.db, {"update_id": index, "message": message}, 42,
                     bot.private_sender, lambda msg: bot.reply(msg, 42, 0))

    def test_access_replay(self):
        self.receive(1, "hello", 99)
        self.receive(2, "hello", kind="group")
        self.receive(3, "hello")
        self.receive(3, "hello")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM turns").fetchone()[0], 1)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM outgoing").fetchone()[0], 1)

    def test_retry_reply_restart(self):
        self.receive(1, "first")
        api = Mock()
        api.call.side_effect = [bot.BotError(), {"message_id": 99}]
        with self.assertRaises(bot.BotError):
            jobs.deliver(self.db, api, 42)
        self.assertTrue(jobs.deliver(self.db, api, 42))
        with patch.object(jobs, "analyze", return_value="ok"):
            jobs.work(self.db)
        self.receive(2, "second")
        self.receive(3, "more", reply_to_message={"message_id": 99})
        self.assertEqual(jobs.latest(self.db, 1)["prompt"], "more")
        self.assertEqual(jobs.latest(self.db, 2)["prompt"], "second")
        with self.db:
            self.db.execute("UPDATE turns SET state='running' WHERE job=2")
        jobs.initialize(self.db)
        self.assertEqual(jobs.latest(self.db, 2)["state"], "interrupted")

    def test_cancel_pause(self):
        self.receive(1, "test")
        self.receive(2, "/pause")
        self.assertFalse(jobs.work(self.db))
        self.receive(3, "/resume")
        with patch.object(jobs, "analyze", side_effect=lambda *_: self.receive(4, "/cancel 1")):
            jobs.work(self.db)
        self.assertEqual(jobs.latest(self.db, 1)["state"], "cancelled")
        self.receive(5, "/ping")
        self.assertEqual(self.db.execute("SELECT body FROM outgoing ORDER BY id DESC").fetchone()[0], "Pong")

    def test_studio_permissions(self):
        self.receive(1, "/build v3", 99)
        self.receive(2, "/render welcome", kind="group")
        self.receive(3, "/build v3")
        code = self.db.execute("SELECT code FROM approvals").fetchone()[0]
        self.receive(4, "/confirm " + code, 99)
        self.assertFalse(self.db.execute("SELECT * FROM turns").fetchone())
        self.receive(5, "/confirm " + code)
        self.receive(6, "/confirm " + code)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM turns").fetchone()[0], 1)
        self.assertEqual(jobs.latest(self.db, 1)["prompt"], "/build v3")
        self.receive(7, "/result 1.0")
        with self.assertRaises(jobs.studio.Problem):
            jobs.studio.project("../bot")

    def test_studio_file(self):
        self.receive(1, "/render welcome")
        with patch.object(jobs.studio, "execute", return_value=("ok", "1/preview.mp4")):
            jobs.work(self.db)
        self.receive(2, "/result 1")
        self.assertEqual(self.db.execute("SELECT count(*) FROM attachments").fetchone()[0], 2)
        self.receive(3, "/status 1")
        self.assertEqual(jobs.latest(self.db, 1)["state"], "done")

    def test_quota_alerts(self):
        def sample(used, reset=1000):
            window = {"usedPercent": used, "resetsAt": reset}
            jobs.publishing.update_limits(self.db, {"primary": window, "secondary": window}, jobs.send)

        def alerts():
            return self.db.execute("SELECT count(*) FROM outgoing").fetchone()[0]

        sample(94)
        self.assertEqual(alerts(), 0)
        sample(95)
        self.assertEqual(alerts(), 2)
        jobs.initialize(self.db)
        sample(98)
        self.assertEqual(alerts(), 2)
        sample(99, reset=2000)
        self.assertEqual(alerts(), 4)

    def test_drive_retries_and_links(self):
        path = jobs.studio.ROOT / ".work/test/preview.mp4"
        with self.db:
            jobs.publishing.enqueue(self.db, 4, [("preview.mp4", path)] * 2)
        with patch.object(jobs.publishing, "upload", side_effect=[TimeoutError, "https://drive.google.com/test"]) as upload:
            self.assertTrue(jobs.publishing.publish_next(self.db, jobs.send))
            self.assertFalse(jobs.publishing.publish_next(self.db, jobs.send))
            with self.db:
                self.db.execute("UPDATE uploads SET retry_at=0")
            self.assertTrue(jobs.publishing.publish_next(self.db, jobs.send))
            self.assertFalse(jobs.publishing.publish_next(self.db, jobs.send))
            self.assertEqual(upload.call_count, 2)
        self.receive(1, "/links 4")
        self.assertIn("https://drive.google.com/test", self.db.execute(
            "SELECT body FROM outgoing ORDER BY id DESC LIMIT 1").fetchone()[0])
