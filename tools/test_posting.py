"""python3 tools/test_posting.py. Uses a made-up episode in a temporary folder and never posts.
fixtures/receipt_waiting.json is 1Social's real answer to the private test of 2026-12-27."""
import copy, json, pathlib, subprocess, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gates, guard, keep_research
from film_check import film_faults
from post_package import package
from post_record import record, set_field, read
from vault_check import check, frontmatter

REAL = json.loads((HERE / "fixtures/receipt_waiting.json").read_text(encoding="utf8"))
URLS = {"youtube": "https://www.youtube.com/shorts/abcdefghijk", "tiktok": "https://www.tiktok.com/@x/video/1234567890",
        "instagram": "https://www.instagram.com/reel/abcdefgh/"}
TIKTOK = {"privacyLevel": "PUBLIC_TO_EVERYONE", "allowComment": True, "allowDuet": True, "allowStitch": True,
          "brandOrganic": False, "brandedContent": False, "consent": True}
TEXT = "**Title:** A title\n\n**Description:**\n\nWords\n\n**TikTok and Instagram caption:** Caption\n\n**Pinned comment:** Why?\n"


class Posting(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name) / "Test 1"
        self.dir.mkdir()
        self.film = pathlib.Path(self.tmp.name) / "film.mp4"
        self.make_film("blue")
        self.note, self.pub = self.dir / "Test 1.md", self.dir / "Test 1 Publishing.md"
        self.note.write_text('---\nstage: "8 Video approval"\nscript_locked: 2026-12-27\nquality_pass: 2026-12-27\n'
                             "video_approved: 2026-12-27\npublished:\nvideo_url:\n---\n", encoding="utf8")
        self.pub.write_text("---\ntype: publishing\n---\n" + TEXT, encoding="utf8")
        self.set(final_file=str(self.film), networks=["youtube", "tiktok", "instagram"], youtube_privacy="public",
                 tiktok=TIKTOK, audio_rights_checked="2026-12-27")
        self.approve()

    def tearDown(self):
        self.tmp.cleanup()

    def make_film(self, colour):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={colour}:s=108x192:d=1", str(self.film)], check=True)

    def set(self, **fields):
        for k, v in fields.items():
            self.pub.write_text(set_field(self.pub.read_text(encoding="utf8"), k, v), encoding="utf8")

    def approve(self):
        _, _, film, texts = package(self.dir)
        self.set(approved_film=film, approved_texts=texts)

    def stop(self):
        return " | ".join(package(self.dir)[0])

    def receipt(self, network, **delivery):
        wanted = next(p for p in package(self.dir)[1]["posts"] if p["network"] == network)
        r = copy.deepcopy(REAL)
        b = r["broadcast"]
        b.pop("youtube")
        b["segments"][0]["text"] = wanted["text"]
        if wanted["settings"]:
            b[network] = dict(wanted["settings"])
        b["deliveries"] = [{"id": "d", "platform": network, "state": "succeeded", "url": URLS[network], **delivery}]
        return r

    def run_record(self, *receipts):
        done, results, _ = record(self.dir, list(receipts), "2026-12-28")
        self.assertEqual(done, frontmatter(self.note.read_text(encoding="utf8"))["stage"] == "9 Published")
        self.assertEqual(done, bool(frontmatter(self.note.read_text(encoding="utf8"))["published"]))
        return done, {n: r["state"] for n, r in results.items()}

    # the approval
    def test_approved_package_passes(self):
        self.assertEqual(self.stop(), "")

    def test_changed_film_is_refused(self):
        self.make_film("red")
        self.assertIn("exact film", self.stop())

    def test_changed_words_are_refused(self):
        for old, new in [("A title", "B title"), ("Words", "Other"), ("Caption", "Other"), ("Why?", "How?")]:
            before = self.pub.read_text(encoding="utf8")
            self.pub.write_text(before.replace(old, new), encoding="utf8")
            self.assertIn("exact texts", self.stop(), old)
            self.pub.write_text(before, encoding="utf8")

    def test_changed_settings_are_refused(self):
        for field, value in [("networks", ["youtube", "tiktok"]), ("youtube_privacy", "unlisted"),
                             ("tiktok", {**TIKTOK, "allowDuet": False}), ("tiktok", {**TIKTOK, "privacyLevel": "SELF_ONLY"})]:
            before = self.pub.read_text(encoding="utf8")
            self.set(**{field: value})
            self.assertIn("exact texts and settings", self.stop(), field)
            self.pub.write_text(before, encoding="utf8")

    def test_no_audio_rights_or_consent_no_post(self):
        self.set(audio_rights_checked=None)
        self.approve()
        self.assertIn("audio_rights_checked", self.stop())
        self.set(audio_rights_checked="2026-12-27", tiktok={**TIKTOK, "consent": False})
        self.approve()
        self.assertIn("music terms", self.stop())

    # the result
    def test_all_delivered_is_published(self):
        done, _ = self.run_record(*(self.receipt(n) for n in URLS))
        self.assertTrue(done)
        self.assertEqual(frontmatter(self.note.read_text(encoding="utf8"))["video_url"], URLS["youtube"])

    def test_uncertain_answers_are_not_published(self):
        cases = {"waiting": {"state": "failed", "nextRetryAt": "2026-12-28T08:55:30Z", "url": ""}, "failed": {"state": "failed", "url": ""},
                 "unknown": {"state": "unknown", "url": ""}}
        for expected, delivery in {**cases, "posted, link missing": {"url": ""}, "waiting ": {"state": "in_flight", "url": ""}, " unknown": {"state": "brand new state"}}.items():
            done, states = self.run_record(self.receipt("tiktok"), self.receipt("instagram"), self.receipt("youtube", **delivery))
            self.assertFalse(done, expected)
            self.assertEqual(states["youtube"], expected.strip())

    def test_real_tiktok_success_is_read_as_posted(self):
        real = json.loads((HERE / "fixtures/receipt_tiktok_succeeded.json").read_text(encoding="utf8"))
        self.pub.write_text(self.pub.read_text(encoding="utf8").replace("Caption\n", real["broadcasts"][0]["segments"][0]["text"] + "\n"), encoding="utf8")
        self.approve()
        done, states = self.run_record(real)
        self.assertEqual((done, states), (False, {"tiktok": "posted"}))   # the other two networks are missing

    def test_real_private_youtube_success_is_read_but_never_published(self):
        real = json.loads((HERE / "fixtures/receipt_youtube_succeeded.json").read_text(encoding="utf8"))
        wanted = {"youtube": {"network": "youtube", "text": real["broadcasts"][0]["segments"][0]["text"], "settings": {"privacyStatus": "private"}}}
        self.assertEqual(read([real], wanted)["youtube"]["url"], "https://www.youtube.com/shorts/6ohBWNqMLY8")
        self.assertEqual(read([real], wanted)["youtube"]["state"], "posted")
        wanted["youtube"]["settings"] = {"privacyStatus": "public"}
        self.assertEqual(read([real], wanted)["youtube"]["state"], "wrong settings")

    def test_youtube_answer_without_privacy_means_public(self):
        r = self.receipt("youtube")
        r["broadcast"].pop("youtube")
        self.assertEqual(self.run_record(r)[1]["youtube"], "posted")
        self.set(youtube_privacy="unlisted")
        self.approve()
        self.set(results={})
        self.assertEqual(self.run_record(r)[1]["youtube"], "wrong settings")

    def test_link_can_be_added_after_success_only(self):
        rest = [self.receipt("tiktok"), self.receipt("instagram")]
        for delivery, expected in [({"state": "failed", "url": ""}, False), ({"url": ""}, True)]:
            done, _, _ = record(self.dir, rest + [self.receipt("youtube", **delivery)], "2026-12-28", {"youtube": URLS["youtube"]})
            self.assertEqual(done, expected)

    def test_missing_network_is_not_published(self):
        self.assertFalse(self.run_record(self.receipt("youtube"))[0])

    def test_wrong_text_or_setting_is_not_published(self):
        a, b = self.receipt("youtube"), self.receipt("youtube")
        a["broadcast"]["segments"][0]["text"] = "something else"
        b["broadcast"]["youtube"]["privacyStatus"] = "private"
        for r in (a, b):
            done, states = self.run_record(r, self.receipt("tiktok"), self.receipt("instagram"))
            self.assertFalse(done)
            self.assertIn("wrong", states["youtube"])

    def test_private_post_is_not_published(self):
        self.set(youtube_privacy="private", networks=["youtube"])
        self.approve()
        self.assertFalse(self.run_record(self.receipt("youtube"))[0])

    def test_real_answer_is_waiting_and_blocks_a_second_post(self):
        self.pub.write_text(self.pub.read_text(encoding="utf8").replace("A title", "Posting test, private, please ignore"), encoding="utf8")
        self.set(networks=["youtube"])
        self.approve()
        done, states = self.run_record(REAL)
        self.assertEqual((done, states["youtube"]), (False, "waiting"))
        self.assertIn("never post again", self.stop())

    def test_late_delivery_can_still_be_recorded(self):
        rest = [self.receipt("tiktok"), self.receipt("instagram")]
        late = self.receipt("youtube")
        self.assertFalse(self.run_record(*rest, self.receipt("youtube", state="failed", url="", nextRetryAt="x"))[0])
        self.assertTrue(self.run_record(late)[0])

    def test_vault_check_refuses_published_without_link(self):
        self.note.write_text('---\ntype: "episode"\nstage: "9 Published"\n---\n', encoding="utf8")
        errors = " | ".join(check(self.dir.parent)[0])
        self.assertIn("video_url is empty", errors)
        self.assertIn("published is empty", errors)

    # the quality gates
    def script(self, words="A true line."):
        (self.dir / "Test 1 Script.md").write_text(f"| # | Narration | Facts |\n|---|---|---|\n| 1 | {words} | F1 |\n", encoding="utf8")
        (self.dir / "Test 1 Research.md").write_text("| ID | Claim | Label | Sources |\n|---|---|---|---|\n| F1 | x | confirmed | https://a.example |\n", encoding="utf8")

    def review(self, gate, change=None):
        if gate == "final":
            self.set(final_sha=package(self.dir)[2])
        f = gates.form(self.dir, gate)
        f["verdict"] = "PASS"
        for line in f["lines"].values():
            line.update(verdict="TRUE AS WORDED", opened=["https://a.example"])
        for k in f.get("scores", {}):
            f["scores"][k] = 9
        for k in f.get("checks", {}):
            f["checks"][k] = {"verdict": "PASS", "evidence": "looked"}
        (change or (lambda f: None))(f)
        (self.dir / "Reviews").mkdir(exist_ok=True)
        (self.dir / "Reviews" / f"{gate} 1.json").write_text(json.dumps(f), encoding="utf8")

    def all_reviews(self):
        self.script()
        for g in gates.REVIEWERS:
            self.review(g)

    def closed(self):
        return {g for g in gates.REVIEWERS if gates.faults(self.dir, g)}

    def test_no_review_closes_every_gate(self):
        self.script()
        self.assertEqual(self.closed(), {"facts", "editor", "final"})

    def test_good_reviews_open_every_gate(self):
        self.all_reviews()
        self.assertEqual(self.closed(), set())

    def test_one_changed_word_closes_every_gate(self):
        self.all_reviews()
        self.script("Another line.")
        self.assertEqual(self.closed(), {"facts", "editor", "final"})

    def test_changed_film_or_title_closes_the_final_gate(self):
        self.all_reviews()
        self.make_film("red")
        self.assertEqual(self.closed(), {"final"})
        self.review("final")
        self.pub.write_text(self.pub.read_text(encoding="utf8").replace("A title", "B title"), encoding="utf8")
        self.assertEqual(self.closed(), {"final"})

    def test_github_has_no_film_but_can_check_the_gate(self):
        self.all_reviews()
        self.film.unlink()
        self.assertEqual(self.closed(), set())
        self.assertIn("missing", self.stop())   # and still nothing can be posted
        self.set(final_sha="0" * 64)
        self.assertEqual(self.closed(), {"final"})

    def test_vault_check_says_when_the_film_was_not_checked(self):
        self.all_reviews()
        self.note.write_text(self.note.read_text(encoding="utf8").replace("---\n", "---\ntype: episode\n", 1), encoding="utf8")
        self.assertNotIn("VIDEO FILE NOT CHECKED", " ".join(check(self.dir.parent)[1]))
        self.film.unlink()
        self.assertIn("VIDEO FILE NOT CHECKED", " ".join(check(self.dir.parent)[1]))

    def test_real_file_check_sees_a_damaged_black_or_silent_film(self):
        def film(picture, sound="sine=f=300,volume=-1dB"):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", picture, "-f", "lavfi", "-i", sound, "-t", "4",
                            "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", str(self.film)], check=True)
        film("testsrc2=s=1080x1920:r=30", "sine=f=300,volume=8dB")
        self.assertEqual(film_faults(self.film), [])
        data = self.film.read_bytes()
        self.film.write_bytes(data[:len(data) // 3])
        self.assertTrue(film_faults(self.film))
        film("color=black:s=1080x1920:r=30", "sine=f=300,volume=8dB")
        self.assertIn("black", " ".join(film_faults(self.film)))
        film("testsrc2=s=1080x1920:r=30", "anullsrc")
        self.assertIn("loudness", " ".join(film_faults(self.film)))

    def test_noted_film_must_be_the_real_film(self):
        self.all_reviews()
        self.set(final_sha="0" * 64)
        self.assertEqual(self.closed(), {"final"})

    def test_incomplete_reviews_stay_closed(self):
        cases = [("facts", lambda f: f["lines"]["1"].update(verdict="NEEDS WORDING")), ("facts", lambda f: f["lines"]["1"].update(opened=[])),
                 ("facts", lambda f: f["lines"].clear()), ("facts", lambda f: f.update(reviewer="shorts-scriptwriter")),
                 ("facts", lambda f: f.update(unresolved=["a claim"])), ("facts", lambda f: f.update(verdict="SEND BACK")),
                 ("editor", lambda f: f["scores"].update(hook=7)), ("editor", lambda f: f.update(faults=["slow"])),
                 ("final", lambda f: f["checks"]["audio"].update(evidence="")), ("final", lambda f: f["checks"].pop("captions"))]
        for gate, change in cases:
            self.all_reviews()
            self.review(gate, change)
            self.assertEqual(self.closed(), {gate})

    # the guard that runs before the posting tool
    def call(self, network="youtube", **change):
        want = next(p for p in package(self.dir)[1]["posts"] if p["network"] == network)
        return {"channelIds": [next(c for c, n in guard.CHANNELS.items() if n == network)], "segments": [{"text": want["text"]}],
                "mediaUrls": ["https://x.example/f.mp4"], "idempotencyKey": want["idempotencyKey"],
                **({network: want["settings"]} if want["settings"] else {}), **change}

    def guarded(self, args, film=None):
        return guard.post_fault(args, self.dir.parent, lambda url: film or package(self.dir)[2])

    def test_guard_lets_only_the_approved_post_through(self):
        self.all_reviews()
        for n in URLS:
            self.assertEqual(self.guarded(self.call(n)), "", n)
        self.assertIn("film", self.guarded(self.call(), film="another"))
        for change in [{"segments": [{"text": "x"}]}, {"youtube": {"privacyStatus": "unlisted"}}, {"youtube": None}, {"idempotencyKey": "other-key"},
                       {"channelIds": list(guard.CHANNELS)}, {"channelIds": ["x"]}, {"mediaUrls": []}, {"scheduledAt": "2027-01-01T00:00:00Z"}]:
            self.assertTrue(self.guarded(self.call(**change)), change)

    def test_guard_stops_a_post_with_a_closed_gate(self):
        self.all_reviews()
        self.review("editor", lambda f: f["scores"].update(payoff=5))
        self.assertIn("payoff", self.guarded(self.call()))

    def test_guard_stops_forced_and_side_door_posts(self):
        self.assertTrue(guard.fault("mcp__x__retry_delivery", {"force": True}))
        self.assertTrue(guard.fault("mcp__x__vidiq_social_post_publish", {}))
        self.assertTrue(guard.fault("mcp__x__update_post", {}))
        self.assertFalse(guard.fault("Bash", {"command": "ls"}))

    def test_tavily_answer_is_kept_word_for_word(self):
        answer = {"results": [{"url": "https://car-me.jp/articles/8355", "raw_content": "165[225]/6000\n  最高出力 "}]}
        call = {"tool_name": "mcp__x__tavily_extract", "tool_input": {"urls": ["https://car-me.jp/articles/8355"]}, "tool_response": answer}
        saved = json.loads(keep_research.keep(call, pathlib.Path(self.tmp.name)).read_text(encoding="utf8"))
        self.assertEqual((saved["raw_answer"], saved["asked"]), (answer, call["tool_input"]))

    def test_vault_check_refuses_production_with_closed_gates(self):
        self.script()
        self.note.write_text('---\ntype: "episode"\nstage: "6 Production"\n---\n', encoding="utf8")
        self.assertIn("past the script lock but facts: no review yet", " | ".join(check(self.dir.parent)[0]))


if __name__ == "__main__":
    unittest.main()
