from contextlib import closing
from datetime import datetime, UTC
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import radar, interest_reviewed


class Links(unittest.TestCase):
    def setUp(self):
        self.db=self.enterContext(closing(sqlite3.connect(":memory:")))
        self.db.execute("CREATE TABLE paper_quality_assessments(id INTEGER PRIMARY KEY,canonical_id,source_content_hash,assessed_at,payload_json)")
        self.id="arxiv:2608.12345"
        self.other="openalex:W1234"
        self.link="https://arxiv.org/pdf/2608.12345v2"
        self.time="2026-12-29T05:10:00+00:00"
        self.keys=[self.id,self.other,"canonical:"+self.id,"canonical:"+self.other]
        self.q=dict(full_text_url=self.link,full_text_assessed=True,assessment_scope="full_text",
                    assessment_version=radar.ASSESSMENT_VERSION,gate_version=radar.GATE_VERSION,
                    source_content_hash="proof",assessed_at=self.time)
        self.public=dict(canonical_id=self.other,arxiv_id=self.id[6:],feed_identities=self.keys,scholarly_quality=self.q,
                         detail_page="papers/a.html",title="Paper")
        self.add(self.id)

    def add(self,key,**changes):
        obj=dict(canonical_id=key,full_text_url=self.link)|changes
        self.db.execute("INSERT INTO paper_quality_assessments VALUES(NULL,?,?,?,?)",(key,"proof",self.time,json.dumps(obj)))

    def lookup(self,**changes):
        with patch.object(radar,"from_science",return_value=({},self.time)) as check:
            result=radar.lookup(self.public|changes,"screened",[self.db],False)
            if result:
                obj,public,_=check.call_args.args
                self.assertEqual(obj["canonical_id"],public["canonical_id"])
            return result

    def test_duplicate_tracks_both_directions_and_conflicts(self):
        self.add(self.id)
        self.assertEqual(self.lookup()[0]["_bound_source"],self.id)
        self.assertEqual(self.public["canonical_id"],self.other)
        self.add(self.other)
        self.assertIsNone(self.lookup())
        self.db.execute("DELETE FROM paper_quality_assessments WHERE canonical_id=?",(self.id,))
        self.assertEqual(self.lookup(canonical_id=self.id)[0]["revision"],"2608.12345v2")
        self.add(self.other,changed=True)
        self.assertIsNone(self.lookup(canonical_id=self.id))

    def test_unrelated_or_revised_do_not_get_a_verdict(self):
        for args in [dict(assessment_earlier_revision=True),dict(url=self.link[:-1]+"3"),
                     dict(url="http://arxiv.org/abs/2608.12345v3?q=1"),
                     dict(feed_identities=self.keys+["arxiv:2608.88888"]),dict(feed_identities=["title:same"]),
                     dict(openalex_id="W9999"),dict(arxiv_id="2608.88888")]:
            self.assertIsNone(self.lookup(**args))
        for k,v in [("source_content_hash","new"),("assessed_at","later"),("full_text_url",None),
                    ("full_text_url",self.link[:-1]+"1"),("suppressed",True)]:
            self.assertIsNone(self.lookup(scholarly_quality=self.q|{k:v}))
        self.db.execute("CREATE TABLE arxiv_versions(arxiv_id,revision,receipt_id)")
        self.db.execute("INSERT INTO arxiv_versions VALUES('2608.12345',3,1)")
        self.assertIsNone(self.lookup())

    def test_build_uses_verified_source_and_exclusions(self):
        root=Path(self.enterContext(tempfile.TemporaryDirectory()))
        (root/"papers").mkdir()
        (root/"papers/a.json").write_text(json.dumps(self.public))
        entry=dict(radar_key=self.other,detail="papers/a.html",title="Paper",status_key="screened",
                   radar_aliases=self.keys,first_seen_at=self.time,topics=[],radar_abstract="")
        index=dict.fromkeys(self.keys,"component")
        self.enterContext(patch.object(radar,"STATE_PATHS",["papers/a.json"]))
        from contextlib import nullcontext
        self.enterContext(patch.object(radar,"readonly",side_effect=lambda p:nullcontext(self.db)))
        self.enterContext(patch.object(radar,"from_science",side_effect=lambda *a:(dict.fromkeys(radar.preliminary.FIELDS,"safe"),self.time)))
        def build(blocked):
            with patch.object(radar,"exclusion_index",return_value=(index,blocked,set())):
                data,_=radar.build(root,[entry],datetime(2026,12,30,tzinfo=UTC),root,publish_notes=True)
                return data["papers"][0]
        a=build(set())
        self.assertEqual(a,build(set()))
        self.assertEqual(a["manuscript"],self.link)
        self.assertNotIn("_bound_source",a["review"])
        self.assertNotIn("review",build({"component"}))
        self.assertNotIn("manuscript",build({"component"}))
        entry["radar_aliases"]=[self.other,"canonical:"+self.other]
        self.assertNotIn("review",build(set()))
        public=dict(self.public,scholarly_quality=self.q|dict(status="pass"))
        (root/"docs/papers").mkdir(parents=True)
        (root/"docs/papers/a.json").write_text(json.dumps(public))
        shown=dict(detail="papers/a.html",review=dict(origin="production",reviewed_at=self.time),status="screened")
        self.assertEqual(interest_reviewed._exact_detail(root,shown),self.other)
        shown["review"]["reviewed_at"]="wrong"
        self.assertIsNone(interest_reviewed._exact_detail(root,shown))

    def test_ambiguous_radar_and_title_only_have_no_match(self):
        root=Path(self.enterContext(tempfile.TemporaryDirectory()))
        path=root/interest_reviewed.RADAR
        path.parent.mkdir(parents=True)
        row=dict(title="A long shared title without proof",manuscript=self.link,status="screened")
        path.write_text(json.dumps({"papers":[row,row|dict(status="queued")]}))
        for key in (self.id,self.other):
            self.assertEqual(interest_reviewed.radar(root)(dict(paper=key,title=row["title"])),{})
