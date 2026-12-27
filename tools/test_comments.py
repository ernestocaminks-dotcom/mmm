"""python3 tools/test_comments.py. Made-up comments in the exact shape Instagram returned on 2026-12-27. Sends nothing."""
import copy, datetime, io, json, os, pathlib, subprocess, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import comments as c
import guard
from post_package import package
from post_record import free, record
from test_posting import URLS, Posting as Base
from vault_check import frontmatter

IG = json.loads((HERE / "fixtures/instagram_comments.json").read_text(encoding="utf8"))
OFF, APPROVE = {"mode": "closed", "auto_kinds": set(), "daily_limit": 10}, {"mode": "approve", "auto_kinds": set(), "daily_limit": 10}
AUTO = {"mode": "auto", "auto_kinds": {"thanks"}, "daily_limit": 1}
KEY, TEXT = "instagram:1", "Thanks for watching this one!"


def ago(**k):
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(**k)).isoformat()


class Comments(unittest.TestCase):
    def setUp(self):
        self.log = {}
        c.read(self.log, "instagram", IG)

    def fault(self, rule, text=TEXT, comment="1"):
        return c.reply_fault(self.log, rule, "instagram", comment, text)

    def drafted(self, text=TEXT, kind="thanks", facts=""):
        self.assertEqual(c.draft(self.log, KEY, kind, text, facts), [])

    def test_reading(self):
        self.assertEqual(set(self.log), {"instagram:1", "instagram:2"})       # our own comment is not logged
        self.assertEqual(self.log["instagram:2"]["state"], "sent")            # a reply without an author counts as ours
        self.assertEqual(c.read(self.log, "instagram", IG), [])               # reading twice adds nothing

    def test_an_answer_to_our_reply_is_noticed_once(self):
        answered = copy.deepcopy(IG)
        replies = answered["posts"][0]["comments"][1]["replies"]
        replies.append({"reply_id": "10", "from": "customer", "author": "@viewer_two", "created_time": "x", "third_party_content": "yes!"})
        self.assertEqual(c.read(self.log, "instagram", answered), ["instagram:10"])
        self.assertEqual(c.read(self.log, "instagram", answered), [])
        self.assertEqual(c.draft(self.log, "instagram:10", "opinion", "Love it"), [])
        c.mark_sending(self.log, "instagram", "10")
        replies.append({"reply_id": "11", "from": "customer", "author": None, "created_time": "x", "third_party_content": "Love it"})
        self.assertEqual(c.read(self.log, "instagram", answered), [])
        self.assertEqual((self.log["instagram:10"]["state"], self.log["instagram:10"]["reply_id"]), ("sent", "11"))

    def test_youtube_shape(self):
        top = lambda i, who: {"id": i, "snippet": {"publishedAt": "2026-12-27T00:00:00Z", "textOriginal": "hi", "authorChannelId": {"value": who}}}
        item = lambda i, who, r=(): {"snippet": {"videoId": "v", "topLevelComment": top(i, who)}, "replies": {"comments": list(r)}}
        log = {}
        c.read(log, "youtube", {"items": [item("a", "x"), item("b", c.OUR_YOUTUBE), item("d", "x", [top("r", c.OUR_YOUTUBE)])]})
        self.assertEqual({k: v["state"] for k, v in log.items()}, {"youtube:a": "new", "youtube:d": "sent"})

    def test_closed_sends_nothing_even_when_approved(self):
        self.drafted()
        c.approve(self.log, KEY, "yes")
        self.assertIn("switched off", self.fault(OFF))
        self.assertIn("switched off", self.fault({**OFF, "mode": None}))

    def test_only_the_exact_approved_words(self):
        self.assertTrue(self.fault(APPROVE))
        self.drafted()
        self.assertIn("not approved", self.fault(APPROVE))
        self.assertTrue(c.approve(self.log, KEY, " "))
        c.approve(self.log, KEY, "yes, send it")
        self.assertEqual(self.fault(APPROVE), "")
        self.assertTrue(self.fault(APPROVE, TEXT + "!"))
        self.assertIn("not in the log", self.fault(APPROVE, comment="77"))
        self.drafted("Something else, thanks")                                # a new draft drops the old yes
        self.assertIn("not approved", self.fault(APPROVE, "Something else, thanks"))

    def test_one_attempt_and_no_repeats(self):
        self.drafted()
        c.approve(self.log, KEY, "yes")
        c.mark_sending(self.log, "instagram", "1")
        self.assertIn("second one", self.fault(APPROVE))
        self.assertTrue(c.draft(self.log, KEY, "thanks", TEXT))
        self.log["instagram:5"] = {**self.log[KEY], "state": "drafted"}
        self.assertIn("same words", self.fault(APPROVE, comment="5"))

    def test_uncertain_reply_is_freed_only_by_a_list_without_it(self):
        self.drafted()
        c.mark_sending(self.log, "instagram", "1")
        self.assertTrue(c.not_sent(self.log, KEY, IG))                        # too soon
        self.log[KEY]["sent_at"] = ago(minutes=20)
        there = copy.deepcopy(IG)
        there["posts"][0]["comments"][0]["replies"] = [{"reply_id": "8", "from": "customer", "author": None, "created_time": "x", "third_party_content": TEXT}]
        self.assertTrue(c.not_sent(self.log, KEY, there))
        self.assertTrue(c.not_sent(self.log, KEY, {"posts": []}))
        c.read(copy_log := copy.deepcopy(self.log), "instagram", there)
        self.assertEqual(copy_log[KEY]["state"], "sent")
        self.assertEqual(c.not_sent(self.log, KEY, IG), [])
        self.assertEqual(self.log[KEY]["state"], "drafted")

    def test_bad_drafts(self):
        for text in ["", "x" * 301, "see www.example.com", "Part 4 is coming soon", "We'll do the Skyline", "He hit 310 km/h", "I promise"]:
            self.assertTrue(c.draft(self.log, KEY, "thanks", text), text)
        self.assertEqual(c.draft(self.log, KEY, "question", "Max Power reported 310 km/h", "Nagata 2 F14"), [])
        self.assertTrue(c.draft(self.log, KEY, "sensitive", TEXT))

    def test_automatic_is_narrow(self):
        self.drafted()
        self.assertEqual(self.fault(AUTO), "")
        self.log["instagram:6"] = {"auto": True, "sent_at": ago(hours=2), "state": "sent"}
        self.assertIn("daily limit", self.fault(AUTO))
        del self.log["instagram:6"]
        self.drafted("Max Power reported it", "thanks", "Nagata 2 F14")
        self.assertIn("no facts", self.fault(AUTO, "Max Power reported it"))
        self.drafted("Good question!", "question")
        self.assertIn("automatic list", self.fault(AUTO, "Good question!"))

    def test_the_real_rules_need_a_yes_per_reply_and_cannot_be_widened_past_the_limit(self):
        self.assertEqual((c.rules()["mode"], c.rules()["auto_kinds"]), ("approve", set()))   # Ernesto, 2026-12-27. Change this only with a new yes
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "r.md"
            p.write_text("---\nmode: auto\nauto_kinds: [thanks, question, correction]\n---\n")
            self.assertEqual(c.rules(p)["auto_kinds"], {"thanks"})

    def test_words_are_wiped_after_30_days(self):
        self.log["instagram:2"]["read"] = ago(days=31)
        c.read(self.log, "instagram", {"posts": []})
        self.assertEqual((self.log["instagram:2"]["text"], self.log["instagram:2"]["state"]), ("", "sent"))

    def test_the_hook_blocks_a_real_reply_call(self):
        with tempfile.TemporaryDirectory() as d:
            for tool, args in [("mcp__instagram__reply_to_comment", {"comment_id": "1", "text": TEXT}),
                               ("mcp__vidIQ__vidiq_reply_to_comment", {"parentCommentId": "1", "text": TEXT})]:
                r = subprocess.run([sys.executable, str(HERE / "guard.py")], input=json.dumps({"tool_name": tool, "tool_input": args}),
                                   env={**os.environ, "COMMENT_LOG": d + "/log.json"}, capture_output=True, text=True)
                self.assertEqual((r.returncode, "BLOCKED" in r.stderr), (2, True), tool)
        import re
        matcher = json.loads((HERE.parent / ".claude/settings.json").read_text())["hooks"]["PreToolUse"][0]["matcher"]
        for tool in ("mcp__instagram__reply_to_comment", "mcp__vidIQ__vidiq_reply_to_comment", "mcp__YouTube_Shorts_by_1Social__publish_post"):
            self.assertTrue(re.fullmatch(matcher, tool), tool)


class OneAttempt(Base):
    """Uses the made-up episode of test_posting."""
    def let_through(self, network="youtube"):
        self.all_reviews()
        args = self.call(network)
        self.assertEqual(self.guarded(args), "")
        guard.write_attempt(args, self.dir.parent)
        return args

    def results(self):
        return frontmatter(self.pub.read_text(encoding="utf8"))["results"]

    def test_lost_answer_blocks_that_network_only(self):
        args = self.let_through()
        self.assertIn("already tried", self.guarded(args))
        self.assertEqual(self.guarded(self.call("tiktok")), "")
        self.make_film("red")                                                 # a new film has a new key; still blocked
        self.approve()
        self.all_reviews()
        self.assertIn("already tried", self.guarded(self.call()))

    def test_freeing_needs_a_whole_list_without_the_post(self):
        self.let_through()
        later = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)
        listed = {"broadcasts": [self.receipt("youtube", state="unknown", url="")["broadcast"]]}
        self.assertIn("wait", free(self.dir, "youtube", {"broadcasts": []}))
        self.assertIn("whole", free(self.dir, "youtube", {"broadcasts": [], "nextCursor": "x"}, later))
        self.assertIn("never post again", free(self.dir, "youtube", listed, later))
        self.assertEqual(free(self.dir, "youtube", {"broadcasts": []}, later), "")
        self.assertEqual(self.results(), {})

    def test_answer_replaces_the_attempt_and_goes_in_the_record(self):
        self.let_through()
        log = self.dir.parent / "Publishing record.md"
        record(self.dir, [self.receipt("youtube", state="failed", url="", nextRetryAt="x")], "2026-12-28")
        self.assertIn("| Test 1 | youtube | waiting |", log.read_text(encoding="utf8"))
        record(self.dir, [self.receipt("youtube", settledAt="2026-12-28T09:01:02Z")], "2026-12-28")
        lines = [l for l in log.read_text(encoding="utf8").splitlines() if "Test 1" in l]
        self.assertEqual(lines, [f"| 2026-12-28 09:01 | Test 1 | youtube | posted | {URLS['youtube']} | 1Social |"])
        self.assertTrue(free(self.dir, "youtube", {"broadcasts": []}))

    def test_a_network_can_have_its_own_caption(self):
        before = package(self.dir)[3]
        self.pub.write_text(self.pub.read_text(encoding="utf8").replace("**Pinned comment:**", "**Instagram caption:** Insta words\n\n**Pinned comment:**"), encoding="utf8")
        texts = {p["network"]: p["text"] for p in package(self.dir)[1]["posts"]}
        self.assertEqual((texts["tiktok"], texts["instagram"]), ("Caption", "Insta words"))
        self.assertNotEqual(before, package(self.dir)[3])                     # so it needs Ernesto's yes again


# the inherited tests already run in test_posting.py
for name in [n for n in dir(Base) if n.startswith("test_") and n not in OneAttempt.__dict__]:
    setattr(OneAttempt, name, None)
del Base

if __name__ == "__main__":
    unittest.main()
