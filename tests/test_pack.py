"""Tests for the Student Career Pack: plan generator, splits, tracker, templates."""

import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from plangen import SPLITS, generate_plan, split_hours  # noqa: E402
from track import parse_plan  # noqa: E402

TEMPLATES = [
    "resume_template.md",
    "star_worksheet.md",
    "referral_message.md",
    "cold_outreach.md",
    "interview_checklist.md",
]


class TestPlanGeneration(unittest.TestCase):
    def test_backend_beginner_eight_weeks(self):
        plan = generate_plan(weeks=8, hours=2, role="backend", level="beginner")
        self.assertEqual(plan.count("## Week "), 8)
        # Backend matched projects appear.
        self.assertIn("REST API Service with a Database", plan)
        self.assertIn("Caching, Jobs, and Deployment", plan)
        # Phases present: resume week and application weeks.
        self.assertIn("Resume and LinkedIn", plan)
        self.assertIn("Applications and Interviews", plan)
        # Pattern rotation starts at Arrays.
        self.assertIn("## Week 1: Arrays", plan)

    def test_ai_intermediate_six_weeks(self):
        plan = generate_plan(weeks=6, hours=3, role="ai", level="intermediate")
        self.assertEqual(plan.count("## Week "), 6)
        self.assertIn("RAG Document Q&A Tool", plan)
        self.assertIn("Multi-Step AI Agent Workflow", plan)
        self.assertIn("Easy 30% / Medium 60% / Hard 10%", plan)

    def test_deterministic(self):
        first = generate_plan(weeks=5, hours=2, role="data", level="beginner")
        second = generate_plan(weeks=5, hours=2, role="data", level="beginner")
        self.assertEqual(first, second)

    def test_software_and_data_projects(self):
        software = generate_plan(weeks=8, hours=2, role="software", level="beginner")
        self.assertIn("Full Stack Task Manager", software)
        data = generate_plan(weeks=8, hours=2, role="data", level="intermediate")
        self.assertIn("Data Cleaning and SQL Analysis", data)
        self.assertIn("Dashboard and ML Basics Project", data)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            generate_plan(weeks=2, hours=2, role="backend", level="beginner")
        with self.assertRaises(ValueError):
            generate_plan(weeks=8, hours=0.5, role="backend", level="beginner")
        with self.assertRaises(ValueError):
            generate_plan(weeks=8, hours=2, role="unknown", level="beginner")


class TestDailySplits(unittest.TestCase):
    def test_splits_sum_to_hours(self):
        for week_type in SPLITS:
            for hours in (1, 1.5, 2, 2.5, 3, 4):
                parts = split_hours(hours, week_type)
                self.assertAlmostEqual(sum(v for _, v in parts), hours, places=2,
                                       msg=f"{week_type} at {hours}h")
                self.assertTrue(all(v > 0 for _, v in parts))

    def test_plan_daily_split_lines_sum(self):
        plan = generate_plan(weeks=8, hours=2.5, role="backend", level="beginner")
        # Every "Daily split" block lists parts that sum to 2.5.
        blocks = plan.split("**Daily split (2.5h per day):**")[1:]
        self.assertEqual(len(blocks), 8)
        for block in blocks:
            total = 0.0
            for line in block.splitlines()[1:]:
                if line.startswith("- ") and line.rstrip().endswith("h"):
                    total += float(line.rsplit(":", 1)[1].strip().rstrip("h"))
                elif line.startswith("- ["):
                    break
            self.assertAlmostEqual(total, 2.5, places=2)


class TestTracker(unittest.TestCase):
    def test_mark_and_report(self):
        plan = generate_plan(weeks=8, hours=2, role="backend", level="beginner")
        with tempfile.TemporaryDirectory() as tmp:
            plan_path = os.path.join(tmp, "plan.md")
            with open(plan_path, "w", encoding="utf-8") as fh:
                fh.write(plan)
            result = subprocess.run(
                [sys.executable, os.path.join(ROOT, "track.py"), plan_path, "--done", "1,2"],
                capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Progress: 2 of 8 weeks done.", result.stdout)
            self.assertIn("Week 3:", result.stdout)
            self.assertIn("Next milestone (Week 3)", result.stdout)
            self.assertNotIn("Week 1:", result.stdout.split("Remaining weeks:")[1])
            store = plan_path + ".progress.json"
            with open(store, encoding="utf-8") as fh:
                self.assertEqual(json.load(fh)["done"], [1, 2])
            # A second run without --done keeps the stored progress.
            again = subprocess.run(
                [sys.executable, os.path.join(ROOT, "track.py"), plan_path],
                capture_output=True, text=True)
            self.assertIn("Progress: 2 of 8 weeks done.", again.stdout)

    def test_parse_plan_extracts_milestones(self):
        plan = generate_plan(weeks=6, hours=2, role="ai", level="beginner")
        weeks = parse_plan(plan)
        self.assertEqual(sorted(weeks), [1, 2, 3, 4, 5, 6])
        self.assertTrue(all(w["milestone"] for w in weeks.values()))

    def test_tracker_rejects_unknown_week(self):
        plan = generate_plan(weeks=4, hours=2, role="backend", level="beginner")
        with tempfile.TemporaryDirectory() as tmp:
            plan_path = os.path.join(tmp, "plan.md")
            with open(plan_path, "w", encoding="utf-8") as fh:
                fh.write(plan)
            result = subprocess.run(
                [sys.executable, os.path.join(ROOT, "track.py"), plan_path, "--done", "9"],
                capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)


class TestTemplates(unittest.TestCase):
    def test_templates_exist_and_are_substantial(self):
        for name in TEMPLATES:
            path = os.path.join(ROOT, "templates", name)
            self.assertTrue(os.path.exists(path), name)
            self.assertGreater(os.path.getsize(path), 1000, name)

    def test_templates_have_examples_and_placeholders(self):
        def read(name):
            with open(os.path.join(ROOT, "templates", name), encoding="utf-8") as fh:
                return fh.read()
        self.assertIn("Filled example", read("star_worksheet.md"))
        self.assertIn("Filled example", read("referral_message.md"))
        self.assertIn("Filled example", read("cold_outreach.md"))
        self.assertIn("[", read("resume_template.md"))
        self.assertIn("- [ ]", read("interview_checklist.md"))


if __name__ == "__main__":
    unittest.main()
