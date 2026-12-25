"""Editorial truth, provenance and candidate-only monitoring contracts."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import unittest
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from editorial_work import (EditorialValidationError, FIELD_NAMES, editorial_counts,
                            load_editorial_release, prepare_editorial_release, validate_editorial_release)
from check_work_sources import (FetchObservation, LinkedApplicationObservation, RenderedObservation,
                                check_route, source_summary)


class EditorialWorkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.work = json.loads((ROOT / "data/work-routes.json").read_text())
        cls.release = json.loads((ROOT / "data/editorial-release.json").read_text())
        cls.canonical = json.loads((ROOT / "data/canonical.json").read_text())
        cls.routes = {row["id"]: row for row in cls.work["routes"]}

    def validate(self, work=None, release=None, **kwargs):
        return validate_editorial_release(work or self.work, release or self.release, self.canonical, **kwargs)

    def test_approved_release_binds_unchanged_canonical_and_work_bytes(self):
        release = load_editorial_release(ROOT / "data/editorial-release.json", self.work, self.canonical)
        self.assertEqual(release["canonical_dataset_version"], "2.5.0")
        self.assertEqual(release["canonical_sha256"], "948e69229fa24a4a1e6b5eed6d9c11570568a3c05bf9512e442d19611061a061")
        with self.assertRaisesRegex(EditorialValidationError, "canonical bytes changed"):
            self.validate(canonical_sha256="0" * 64)
        with self.assertRaisesRegex(EditorialValidationError, "sidecar differs"):
            self.validate(work_sha256="0" * 64)

    def test_all_records_have_explicit_states_without_blanket_field_dates(self):
        self.assertEqual(len(self.work["routes"]), 136)
        for row in self.work["routes"]:
            self.assertEqual(set(row["field_reviews"]), FIELD_NAMES, row["id"])
            for field in row["field_reviews"].values():
                if field["state"] == "not_researched":
                    self.assertIsNone(field["reviewed_on"])
                    self.assertEqual(field["basis"], "not_reviewed")
        active = self.routes["afterquery.work.product-manager"]
        self.assertEqual(active["field_reviews"]["location"]["basis"], "direct_source")
        self.assertEqual(active["field_reviews"]["pay"]["reviewed_on"], "2026-12-19")
        self.assertIsNone(active["field_reviews"]["assessment"]["reviewed_on"])
        historical = self.routes["afterquery.work.research-engineer"]
        self.assertIsNone(historical["field_reviews"]["location"]["reviewed_on"])
        self.assertEqual(historical["field_reviews"]["pay"]["reviewed_on"], "2026-10-28")

    def test_counts_are_record_types_not_open_job_claims(self):
        counts = editorial_counts(self.work)
        self.assertEqual(counts, self.release["counts"])
        self.assertEqual(counts["work_routes"], counts["named_listings"] + counts["networks_programs"])
        self.assertEqual(counts["records"], counts["work_routes"] + counts["career_pages"] + counts["past_other_records"] + counts["other_company_jobs"])
        self.assertNotIn("open_jobs", counts)
        self.assertEqual(self.routes["surge_ai.work.research-fellowship"]["route_kind"], "named_listing")
        self.assertEqual(self.routes["surge_ai.work.research-fellowship"]["status"], "program")
        for rid in ["scale_ai.work.remotasks", "snorkel_ai.work.terminus-training", "abundant_ai.work.research-product-manager"]:
            self.assertEqual(self.routes[rid]["route_kind"], "other_record")

    def test_g2i_current_contract_has_separate_issuer_identity_and_terms(self):
        new = self.routes["g2i.work.senior-swe-training-7c54f48a"]
        past = self.routes["g2i.work.senior-swe-training"]
        posting = "https://jobs.ashbyhq.com/g2i/7c54f48a-bd33-491a-8130-f1c9b1dfccb1"
        self.assertEqual(past["url"], "https://jobs.ashbyhq.com/g2i/6ea6a53a-7689-45f2-b429-1146965d3cd7")
        self.assertEqual((past["status"], past["geography"]), ("historical", "Remote US"))
        self.assertEqual((new["status"], new["engagement_type"]), ("listed", "contract"))
        self.assertEqual(new["geography"], "Remote worldwide where supported")
        self.assertEqual(new["source_quote"], "$100-$200/hour depending on experience and location")
        self.assertEqual(new["hours"], "10–20 hours/week, flexible")
        self.assertEqual(new["claim_ids"], [])
        self.assertEqual((new["url"], new["last_route_check"]["application_check"]["url"]),
                         (posting + "/application", posting + "/application"))
        review = new["editorial_review"]
        self.assertEqual({action["purpose"]: action["url"] for action in review["actions"]},
                         {"description": posting, "application": posting + "/application"})
        terms = next(receipt for receipt in review["receipts"] if receipt["id"] == review["approved_terms_receipt_id"])
        self.assertEqual(set(terms["reviewed_fields"]), FIELD_NAMES)
        self.assertEqual(terms["reviewer"], "Codex source review")
        self.assertTrue(all(field["source_ids"] == [terms["source_id"]] for field in new["field_reviews"].values()))

    def test_five_mixed_arrangements_keep_both_published_possibilities(self):
        for rid in ["bespoke_labs.work.mts-post-training", "aixi.work.research-fellowship",
                    "abundant_ai.work.research-product-manager", "trajectory_labs_pbc.work.safety-careers",
                    "elorian.work.model-safety"]:
            with self.subTest(route=rid):
                self.assertTrue({"remote", "onsite"} <= set(self.routes[rid]["arrangements"]))
        self.assertEqual(self.routes["bespoke_labs.work.fulfillment-operations-associate"]["arrangements"], ["remote"])
        self.assertEqual(self.routes["afterquery.work.product-manager"]["arrangements"], ["onsite"])
        self.assertEqual(self.routes["afterquery.work.technical-content-writer-contract"]["arrangements"], ["remote"])

    def test_fellowship_workplace_and_empirical_qualification_have_scoped_receipt(self):
        row = self.routes["aixi.work.research-fellowship"]
        self.assertEqual(row["geography"], "Remote (worldwide), or Berkeley, US or London, UK")
        self.assertEqual(row["requirements"], [
            "A research background at the level of a current PhD student.",
            "For primarily empirical projects, a master’s-level command of the relevant mathematics paired "
            "with substantial industry or applied research experience can also qualify.",
        ])
        receipt = next(item for item in row["editorial_review"]["receipts"]
                       if set(item.get("reviewed_fields", ())) == {"location", "requirements"})
        self.assertTrue(receipt["approved"])
        self.assertEqual(receipt["scope"], "field_review")
        source = next(item for item in row["sources"] if item["id"] == receipt["source_id"])
        self.assertEqual(source["url"], "https://www.aixi.uk/team/opportunities/aixi-labs-fellowship/")
        self.assertEqual(source["accessed_on"], "2026-11-22")
        for field in receipt["reviewed_fields"]:
            self.assertEqual(row["field_reviews"][field]["source_ids"], [source["id"]])
            self.assertEqual(row["field_reviews"][field]["reviewed_on"], receipt["checked_on"])
        self.assertEqual(row["eligibility"], "Worldwide wording")
        self.assertEqual(row["pay_label"], "£2K–£3,500 / month")
        self.assertEqual(row["field_reviews"]["pay"]["reviewed_on"], "2026-12-19")
        self.assertNotIn("approved_terms_receipt_id", row["editorial_review"])

    def test_task_equivalents_and_mixed_pay_are_not_actual_hourly_payment(self):
        for rid in ["toloka.work.mindrift-code", "toloka.work.cad-simulation", "labelbox.work.mechanical-engineering", "terac.work.finance-experts"]:
            self.assertFalse(self.routes[rid]["pay_terms"]["hourly_comparable"], rid)
        self.assertEqual(self.routes["toloka.work.mindrift-code"]["pay_terms"]["unit"], "task")
        self.assertEqual(self.routes["toloka.work.cad-simulation"]["pay_terms"]["unit"], "hour_equivalent")
        self.assertTrue(self.routes["appen.work.sage-media"]["pay_terms"]["hourly_comparable"])
        self.assertEqual(self.routes["afterquery.work.research-scholar"]["engagement_type"], "unknown")
        self.assertEqual(self.routes["afterquery.work.technical-content-writer-contract"]["engagement_type"], "contract")

    def test_sage_has_actual_source_receipt_and_all_binding_conditions(self):
        sage = self.routes["appen.work.sage-media"]
        selected = next(item for item in sage["editorial_review"]["receipts"]
                        if item["id"] == sage["editorial_review"]["approved_terms_receipt_id"])
        self.assertTrue(selected["approved"])
        self.assertEqual(selected["approval_basis"], "source_content_review")
        self.assertEqual(selected["reviewer"], "Codex source review")
        self.assertEqual(selected["checked_on"], "2026-11-08")
        self.assertLessEqual(selected["checked_on"], self.release["as_of"])
        self.assertRegex(selected["response_sha256"], r"^[a-f0-9]{64}$")
        evidence = " ".join(str(item) for item in selected["evidence"])
        for term in ["$15", "United States", "MacBook Pro", "qualification tests", "identity"]:
            self.assertIn(term, evidence)
        self.assertEqual(sage["field_reviews"]["duration"]["state"], "source_not_stated")
        self.assertEqual(sage["terms_checked_on"], "2026-10-28", "retain the original batch receipt")
        self.assertEqual(sage["last_link_check"]["date"], "2026-10-28")

    def test_calibration_receipts_do_not_invent_successful_field_reviews(self):
        self.assertEqual(len(self.release["calibration_route_ids"]), 12)
        row = self.routes["turing.work.expert-network"]
        attempts = row["editorial_review"]["receipts"]
        earlier = [attempt for attempt in attempts if attempt["checked_on"] < "2026-11-22"]
        self.assertEqual(earlier[-1]["result"], "unreadable_shell")
        self.assertTrue(all(not attempt["approved"] for attempt in attempts if attempt["checked_on"] < "2026-12-25"))
        approved = [attempt for attempt in attempts if attempt["approved"]]
        self.assertEqual([(attempt["checked_on"], attempt["scope"], attempt["result"]) for attempt in approved],
                         [("2026-12-25", "key_terms", "readable")])
        self.assertEqual(row["editorial_review"]["approved_terms_receipt_id"], approved[0]["id"])
        self.assertEqual(row["status"], "program")
        self.assertEqual(row["last_link_check"]["date"], "2026-10-28")

    def test_invalid_provenance_cannot_pass_as_approved_content(self):
        work = copy.deepcopy(self.work)
        sage = next(row for row in work["routes"] if row["id"] == "appen.work.sage-media")
        approved = next(item for item in sage["editorial_review"]["receipts"] if item.get("approved"))
        approved["approval_basis"] = "automated_retrieval"
        with self.assertRaisesRegex(EditorialValidationError, "retrieval cannot approve facts"):
            self.validate(work=work)
        work = copy.deepcopy(self.work)
        work["routes"][0]["field_reviews"]["duration"] = {
            "state": "not_researched", "reviewed_on": self.release["as_of"], "source_ids": [], "basis": "not_reviewed"}
        with self.assertRaisesRegex(EditorialValidationError, "unresearched field cannot claim"):
            self.validate(work=work)

    def test_monitoring_200_challenge_never_changes_facts_or_claims_closure(self):
        route = copy.deepcopy(self.routes["turing.work.expert-network"])
        before = copy.deepcopy(route)
        body = b'<html><body>Request unsuccessful. Incapsula incident ID</body></html>'
        receipt = check_route(route, "2026-11-08T22:00:00Z", fetcher=lambda url: (200, url, body, False))
        self.assertEqual(receipt["result"], "blocked")
        self.assertFalse(receipt["approved"])
        self.assertTrue(receipt["editorial_review_required"])
        self.assertEqual(route, before)
        self.assertNotIn("closed", receipt.values())
        repeat = check_route(route, "2026-11-09T22:00:00Z", previous=receipt, fetcher=lambda url: (200, url, body, False))
        self.assertEqual(repeat["candidate_reason"], "unchanged_failure")
        self.assertFalse(repeat["approved"])

    def test_monitoring_uses_job_document_instead_of_rotating_chrome(self):
        job = {"@type": "JobPosting", "title": "Engineer", "description": "Review code", "employmentType": "CONTRACTOR"}
        def page(chrome):
            return ('<html><body>' + chrome + '<script type="application/ld+json">' + json.dumps(job) + '</script></body></html>').encode()
        first = source_summary(page("13 hired recently"))
        second = source_summary(page("14 hired recently"))
        self.assertEqual(first["stable_content_sha256"], second["stable_content_sha256"])
        self.assertTrue(first["readable"])
        receipt = check_route({"id": "fixture", "url": "https://example.test/job", "route_kind": "named_listing"},
                              "2026-11-08T22:00:00Z", previous=first,
                              fetcher=lambda url: (200, url, page("14 hired recently"), False))
        self.assertEqual(receipt["candidate_reason"], "unchanged")
        self.assertFalse(receipt["approved"])

    def test_monitoring_retains_rendered_observation_when_later_check_skips_it(self):
        url = "https://example.test/register"
        route = {"id": "fixture", "url": url}
        fetcher = lambda requested: FetchObservation(200, requested, b"Enable JavaScript to run")
        observed = RenderedObservation(url, "2026-11-22T05:00:00Z", "Oops! This URL might not be the one you were looking for.")
        before = check_route(route, "2026-11-22T05:00:05Z", fetcher=fetcher, rendered=observed)
        skipped = check_route(route, "2026-11-23T05:00:05Z", previous=before, fetcher=fetcher)
        self.assertEqual(skipped["candidate_reason"], "unchanged_failure")
        self.assertEqual(skipped["rendered_observation"], {**before["rendered_observation"], "reobserved": False})
        new_observation = RenderedObservation(url, "2026-11-24T05:00:00Z", "Create an account")
        result = check_route(route, "2026-11-24T05:00:05Z", previous=skipped, fetcher=fetcher, rendered=new_observation)
        self.assertEqual(result["candidate_reason"], "recheck_failed")
        self.assertEqual(result["result"], "unreadable_shell")
        self.assertIsNone(result["rendered_observation"]["review_signal"])

    def test_monitoring_requires_current_observation_and_exact_bound_application(self):
        url, form = "https://example.test/listing", "https://example.test/listing/apply"
        route = {"id": "fixture", "url": url, "sources": [{"url": form}]}
        fetcher = lambda requested: FetchObservation(200, requested, b"A public role description. " * 12)
        blocked = FetchObservation(403, form, "この求人は現在非公開になっています。応募することができません。".encode())
        wrong = LinkedApplicationObservation(url, "https://example.test/elsewhere", "2026-11-22T05:00:00Z", blocked)
        future = LinkedApplicationObservation(url, form, "2026-11-23T05:00:00Z", blocked)
        for invalid in (wrong, future):
            with self.subTest(observation=invalid):
                result = check_route(route, "2026-11-22T05:00:05Z", fetcher=fetcher, application=invalid)
                self.assertNotIn("application_check", result)
        valid = LinkedApplicationObservation(url, form, "2026-11-22T05:00:00Z", blocked)
        previous = check_route(route, "2026-11-22T05:00:05Z", fetcher=fetcher, application=valid)
        self.assertEqual(previous["application_check"]["retrieval_reason"], "application_unpublished")
        skipped = check_route(route, "2026-11-23T05:00:05Z", previous=previous, fetcher=fetcher)
        self.assertEqual(skipped["candidate_reason"], "unchanged")
        self.assertEqual(skipped["application_check"], {**previous["application_check"], "reobserved": False})

    def test_publication_preparation_is_reproducible_and_does_not_refresh_facts(self):
        original_work = copy.deepcopy(self.work)
        original_release = copy.deepcopy(self.release)
        staged_day = (date.fromisoformat(self.release["as_of"]) + timedelta(days=1)).isoformat()
        arguments = {"release_id": staged_day + ".1", "publication_as_of": staged_day + "T12:00:00Z",
                     "canonical_sha256": self.release["canonical_sha256"]}
        first = prepare_editorial_release(self.work, self.release, self.canonical, **arguments)
        second = prepare_editorial_release(self.work, self.release, self.canonical, **arguments)
        self.assertEqual(first, second)
        self.assertEqual(self.work, original_work)
        self.assertEqual(self.release, original_release)
        for before, after in zip(self.work["routes"], first[0]["routes"]):
            self.assertEqual(before["field_reviews"], after["field_reviews"])
            self.assertEqual(before["editorial_review"]["classified_on"], after["editorial_review"]["classified_on"])
            self.assertEqual(before["editorial_review"]["receipts"], after["editorial_review"]["receipts"])
        self.assertEqual(first[1]["canonical_sha256"], self.release["canonical_sha256"])
        with self.assertRaisesRegex(EditorialValidationError, "candidates cannot be promoted"):
            prepare_editorial_release({"status": "candidates_only", "receipts": []}, self.release, self.canonical, **arguments)

    def test_historical_work_checks_remain_a_complete_distinct_batch(self):
        self.assertEqual(self.work["verification"]["checked_on"], "2026-10-28")
        self.assertEqual(self.work["verification"]["routes_link_checked"], 135)
        original = [row for row in self.work["routes"] if row["last_link_check"]["date"] == "2026-10-28"]
        self.assertEqual(len(original), self.work["verification"]["routes_link_checked"])

    def test_real_job_security_language_is_not_a_bot_challenge(self):
        body = ('<html><body><h1>Security Engineer</h1>' +
                '<p>Evaluate security challenges, CAPTCHA robustness and human review workflows. ' * 8 +
                '</p></body></html>').encode()
        self.assertTrue(source_summary(body)["readable"])
        self.assertFalse(source_summary(body)["challenge"])

    def test_missing_role_page_keeps_old_terms_and_offers_a_separate_board(self):
        row = self.routes["terac.work.ml-scenarios"]
        self.assertEqual(row["status"], "historical")
        self.assertEqual(row["availability_label"], "Closed · employer confirmed")
        self.assertEqual(row["editorial_review"]["previous_values"]["status"], "listed")
        self.assertEqual(row["editorial_review"]["disposition"]["state"], "historical_page_unavailable")
        self.assertTrue(any(item.get("http_status") == 404 for item in row["editorial_review"]["receipts"]))
        self.assertEqual(row["pay_label"], "$90 / hour")
        self.assertEqual(row["last_link_check"]["date"], "2026-10-28")
        self.assertNotEqual(row["url"], row["editorial_review"]["alternative_destination"]["url"])
        correction = next(item for item in row["editorial_review"]["correction_history"]
                          if item["id"] == row["id"] + ".issuer-closure-review-2026-11-22")
        self.assertIn("not a claim that the employer stopped hiring", correction["previous_values"]["availability_note"])
        self.assertIn("This listing has closed", row["availability_note"])
        self.assertIn("The original Ashby posting returned HTTP 404", row["availability_note"])
        candidate = check_route(row, "2026-11-09T12:00:00Z", fetcher=lambda url: (404, url, b"Job not found", False))
        self.assertEqual(candidate["priority"], "low", "archived destinations must not displace actionable reviews")

    def test_scoped_availability_and_source_bound_actions(self):
        for rid, status, label, amount, old_pay_date in [
            ("terac.work.rl-environment-creation", "closed", "Closed", "$90 / hour", None),
            ("apto.work.ai-data-research-engineer", "historical", "Historical · application unpublished", "¥6M–¥15M / year", None),
            ("appen.work.sage-media", "historical", "Past listing · project intake superseded", "Up to $15 / hour", "2026-11-08"),
        ]:
            with self.subTest(route=rid):
                row = self.routes[rid]
                self.assertEqual((row["status"], row["availability_label"], row["pay_label"], row["field_reviews"]["pay"]["reviewed_on"]),
                                 (status, label, amount, old_pay_date))
                self.assertNotIn("disposition", row["editorial_review"])
                self.assertIn("status_review", row["editorial_review"])
        self.assertNotIn("appen.work.sage-media", self.release["homepage"]["work_candidate_route_ids"])
        apto = self.routes["apto.work.ai-data-research-engineer"]["last_route_check"]
        self.assertEqual(apto["http_status"], 200)
        self.assertEqual(apto["application_check"]["http_status"], 403)
        self.assertEqual(apto["application_check"]["retrieval_reason"], "application_unpublished")

        work = copy.deepcopy(self.work)
        archived = next(row for row in work["routes"] if row["id"] == "afterquery.work.research-engineer")
        disposition = archived["editorial_review"]["disposition"]
        other_404 = next(receipt for receipt in archived["editorial_review"]["receipts"]
                         if receipt.get("http_status") == 404 and receipt["id"] != disposition["posting_receipt_id"])
        disposition["posting_receipt_id"] = other_404["id"]
        with self.assertRaisesRegex(EditorialValidationError, "original posting receipt"):
            self.validate(work=work)

    def test_employer_periods_distinguish_salary_target_cash_and_awards(self):
        afterquery = [row for row in self.work["routes"] if row["company_id"] == "afterquery"
                      and any(receipt.get("source_id", "").endswith(".w1-employer-board-2026-11-22")
                              for receipt in row["editorial_review"]["receipts"])]
        self.assertEqual(len(afterquery), 25)
        annual = [row for row in afterquery if row["pay_terms"]["unit"] == "year"]
        self.assertEqual(sum(row["pay_basis"] == "annual_salary" for row in annual), 17)
        self.assertEqual(len(annual), 18)
        coding = self.routes["afterquery.work.strategic-projects-associate-coding"]
        self.assertEqual(coding["pay_label"], "$130,000 annual target cash")
        self.assertIn("up to $80,000", coding["pay_terms"]["note"])
        self.assertEqual(sum(row["pay_terms"]["unit"] == "conflicting" for row in afterquery), 2)
        self.assertEqual(sum(row["pay_basis"] == "monthly_salary" for row in afterquery), 3)
        award = self.routes["afterquery.work.research-scholar"]
        self.assertEqual(award["pay_terms"]["unit"], "one_time")
        self.assertIn("accepted for publication", award["pay_terms"]["note"])

    def test_afterquery_reconciliation_sources_eleven_annual_salary_periods(self):
        fixed_salary = {
            "business-operations-generalist": "$160,000–$250,000",
            "corporate-counsel": "$225,000–$250,000",
            "growth-associate": "$100,000–$130,000",
            "gtm-operations-lead": "$190,000–$250,000",
            "head-of-growth": "$150,000–$230,000",
            "marketing-lead": "$160,000–$220,000",
            "recruiter": "$150,000–$225,000",
            "sales-operations-associate": "$145,000–$175,000",
            "senior-software-engineer-security-infrastructure": "$200,000–$350,000",
            "technical-recruiter": "$150,000–$230,000",
        }
        source_suffix = ".board-reconciliation-ashby-2026-11-22"
        security = "senior-software-engineer-security-infrastructure"
        # The security role was read again on 25 December; its November pay review is kept in the correction history.
        november_pay = {row["id"]: row["field_reviews"]["pay"] for row in self.routes.values()}
        november_pay["afterquery.work." + security] = next(
            c for c in self.routes["afterquery.work." + security]["editorial_review"]["correction_history"]
            if c["id"].endswith(".source-review-2026-12-25"))["previous_values"]["field_reviews"]["pay"]
        rows = {
            row["id"].removeprefix("afterquery.work."): row
            for row in self.routes.values()
            if row["company_id"] == "afterquery" and
            row["id"] + source_suffix in november_pay[row["id"]]["source_ids"]
        }
        self.assertEqual(rows.keys(), fixed_salary.keys() | {"engagement-manager"})
        for slug, row in rows.items():
            with self.subTest(route=row["id"]):
                source_id = row["id"] + source_suffix
                review = row["editorial_review"]
                receipt = next(r for r in review["receipts"] if r["source_id"] == source_id and r["approved"])
                self.assertEqual(receipt["url"], "https://api.ashbyhq.com/posting-api/job-board/AfterQuery?includeCompensation=true")
                self.assertIn("pay", receipt["reviewed_fields"])
                period_evidence = ("USD one-year Salary range" if slug == "engagement-manager"
                                   else "Salary component with interval 1 YEAR and currency USD")
                self.assertTrue(any(period_evidence in item for item in receipt["evidence"]))
                pay_review = november_pay[row["id"]]
                self.assertEqual((pay_review["basis"], pay_review["reviewed_on"]), ("direct_source", "2026-11-22"))
                self.assertEqual(row["field_reviews"]["pay"]["reviewed_on"], "2026-12-25" if slug == security else "2026-11-22")
                correction = next(c for c in review["correction_history"]
                                  if c["id"] == row["id"] + ".board-reconciliation-correction-2026-11-22")
                self.assertEqual(correction["previous_values"]["pay_terms"]["unit"], "undisclosed")
                self.assertEqual(row["pay_basis"], "annual_salary")
                self.assertFalse(row["pay_terms"]["hourly_comparable"])
                self.assertEqual(row["pay_terms"]["currency"], "USD")
                if slug in fixed_salary:
                    self.assertEqual(row["pay_label"], fixed_salary[slug] + " annual salary")
                    self.assertEqual(row["pay_terms"]["unit"], "year")
                    self.assertEqual(pay_review["state"], "sourced")
                else:
                    self.assertEqual(row["pay_label"], "$225,000–$450,000 annual salary field (conflicting)")
                    self.assertEqual(row["pay_terms"]["unit"], "conflicting")
                    self.assertEqual(pay_review["state"], "conflicting")

    def test_review_timestamp_cannot_create_a_false_future_promotion(self):
        work = copy.deepcopy(self.work)
        sage = next(row for row in work["routes"] if row["id"] == "appen.work.sage-media")
        receipt = next(item for item in sage["editorial_review"]["receipts"] if item.get("approved"))
        future_day = (date.fromisoformat(self.release["as_of"]) + timedelta(days=1)).isoformat()
        receipt["checked_at"] = future_day + "T12:00:00Z"
        with self.assertRaisesRegex(EditorialValidationError, "timestamp differs"):
            self.validate(work=work)

    def later_pay_review(self):
        """SYNTHETIC future field review; never a source check or published data."""
        work = copy.deepcopy(self.work)
        row = next(r for r in work["routes"] if r["id"] == "mercor.work.expert-network")
        previous = copy.deepcopy(row["editorial_review"]["receipts"])
        old_terms_id = row["editorial_review"]["approved_terms_receipt_id"]
        day = (date.fromisoformat(self.release["as_of"]) + timedelta(days=1)).isoformat()
        source_id = row["id"] + ".synthetic-pay-source"
        row["sources"].append({"id": source_id, "url": "https://example.test/synthetic-pay",
                               "title": "SYNTHETIC test-only source"})
        receipt = {"id": row["id"] + ".synthetic-pay-review", "source_id": source_id,
                   "scope": "field_review", "result": "readable", "checked_on": day,
                   "checked_at": day + "T10:00:00Z", "response_sha256": "a" * 64,
                   "approved": True, "approval_basis": "source_content_review",
                   "reviewer": "SYNTHETIC test reviewer", "reviewed_fields": ["pay"],
                   "evidence": ["SYNTHETIC test-only evidence; no factual source assertion."]}
        row["editorial_review"]["receipts"].append(receipt)
        row["field_reviews"]["pay"] = {"state": "sourced", "basis": "direct_source",
                                       "reviewed_on": day, "source_ids": [source_id]}
        release = copy.deepcopy(self.release)
        release.update(as_of=day, release_id=day + ".1", publication_as_of=day + "T12:00:00Z")
        for route in work["routes"]:
            route["editorial_review"]["release_id"] = release["release_id"]
        return work, release, row, receipt, previous, old_terms_id

    def test_later_field_review_preserves_every_historical_approval_and_terms_clock(self):
        work, release, row, receipt, previous, old_terms_id = self.later_pay_review()
        self.validate(work, release)
        self.assertEqual(row["editorial_review"]["receipts"][:-1], previous)
        self.assertEqual(row["editorial_review"]["approved_terms_receipt_id"], old_terms_id)
        terms = next(r for r in row["editorial_review"]["receipts"] if r["id"] == old_terms_id)
        self.assertEqual(terms["checked_on"], "2026-12-25")
        self.assertEqual(set(terms["reviewed_fields"]), FIELD_NAMES)
        for field in FIELD_NAMES - {"pay"}:
            self.assertEqual(row["field_reviews"][field], self.routes[row["id"]]["field_reviews"][field])

    def test_current_direct_fields_require_exact_approved_source_date_and_field(self):
        def wrong_date(row, receipt):
            row["field_reviews"]["pay"]["reviewed_on"] = "2026-11-07"
        def wrong_source(row, receipt):
            row["field_reviews"]["pay"]["source_ids"] = [row["sources"][0]["id"]]
        def wrong_field(row, receipt):
            receipt["reviewed_fields"] = ["destination"]
        def unapproved(row, receipt):
            receipt["approved"] = False
        def retrieval_only(row, receipt):
            receipt.update(scope="retrieval", approved=False)
        def unreadable(row, receipt):
            receipt.update(result="unreadable_shell", approved=False)
        def extra_unreviewed_source(row, receipt):
            row["field_reviews"]["pay"]["source_ids"].append(row["sources"][0]["id"])
        for change in [wrong_date, wrong_source, wrong_field, unapproved, retrieval_only,
                       unreadable, extra_unreviewed_source]:
            with self.subTest(change=change.__name__):
                work, release, row, receipt, *_ = self.later_pay_review()
                change(row, receipt)
                with self.assertRaisesRegex(EditorialValidationError, "current direct-source field lacks"):
                    self.validate(work, release)

    def test_public_receipts_and_inline_sources_cannot_leak_private_capture_locations(self):
        for private in [{"raw_path": "capture.html"}, {"local_path": "capture.pdf"},
                        {"extracted_text_path": "capture.txt"},
                        {"structured_evidence": {"path": "/workspace/scratch/private/capture.json"}},
                        {"evidence": ["See (/workspace/scratch/private/capture.html) for text."]}]:
            for target in ["receipt", "source"]:
                with self.subTest(private=private, target=target):
                    work, release, row, receipt, *_ = self.later_pay_review()
                    (receipt if target == "receipt" else row["sources"][-1]).update(private)
                    with self.assertRaisesRegex(EditorialValidationError, "private capture"):
                        self.validate(work, release)

    def test_invalid_clock_and_post_publication_receipts_are_rejected(self):
        for value, message in [("T25:00:00Z", "invalid receipt timestamp"),
                               ("T12:00:01Z", "follows publication")]:
            with self.subTest(value=value):
                work, release, row, receipt, *_ = self.later_pay_review()
                receipt["checked_at"] = receipt["checked_on"] + value
                with self.assertRaisesRegex(EditorialValidationError, message):
                    self.validate(work, release)

    def test_capture_time_cannot_be_after_review_or_use_an_ambiguous_format(self):
        for value, message in [("T10:00:01Z", "capture follows review"),
                               ("T10:00:00+00:00", "explicit UTC timestamp"),
                               ("T25:00:00Z", "invalid retrieval timestamp")]:
            with self.subTest(value=value):
                work, release, row, receipt, *_ = self.later_pay_review()
                receipt["retrieved_at"] = receipt["checked_on"] + value
                with self.assertRaisesRegex(EditorialValidationError, message):
                    self.validate(work, release)


if __name__ == "__main__":
    unittest.main()
