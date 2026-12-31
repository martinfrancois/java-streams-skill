#!/usr/bin/env python3
"""Offline regression coverage for the eval command-line scripts."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from assert_eval_with_context import parse_json_payload
from classify_eval_result import classify


SCRIPTS = Path(__file__).resolve().parent
# A Git hook exports GIT_DIR, which would send the fixture commit to the real checkout.
ENV = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
ENV.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")


def run_script(script: str, *args: object) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *map(str, args)],
        capture_output=True, text=True, check=False, env=ENV,
    )


def solution(variant: str, score: int, maximum: int = 100) -> dict:
    return {
        "variant": variant,
        "assessmentResults": [{"score": score, "maxScore": maximum}],
    }


def scenario(task: str, *solutions: dict) -> dict:
    return {"name": task, "task": task, "solutions": list(solutions)}


def payload(*scenarios: dict) -> dict:
    return {"data": {"attributes": {"scenarios": list(scenarios)}}}


class WithContextTests(unittest.TestCase):
    def test_parse_json_after_logs(self) -> None:
        expected = {"scenarios": []}
        self.assertEqual(parse_json_payload(json.dumps(expected)), expected)
        self.assertEqual(
            parse_json_payload("log {not JSON}\n" + json.dumps(expected)),
            expected,
        )

    def test_no_json_object(self) -> None:
        with self.assertRaisesRegex(ValueError, "No valid JSON object"):
            parse_json_payload("log {not JSON}")

    def test_cli_requires_full_with_context_score(self) -> None:
        cases = [
            ("full", scenario("full", solution("usage-spec", 100)), 0, "PASS"),
            ("partial", scenario("partial", solution("with-context", 99)), 1, "below 100%"),
            ("missing", scenario("missing", solution("baseline", 100)), 1, "missing with-context"),
            ("zero maximum", scenario("zero", solution("usage-spec", 0, 0)), 1, "missing with-context"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "run.json"
            for name, item, code, message in cases:
                with self.subTest(name=name):
                    path.write_text(json.dumps(payload(item)), encoding="utf-8")
                    result = run_script("assert_eval_with_context.py", path, "--suite", "main")
                    self.assertEqual(result.returncode, code, result.stderr)
                    self.assertIn(message, result.stdout if code == 0 else result.stderr)
            path.write_text("garbage", encoding="utf-8")
            result = run_script("assert_eval_with_context.py", path)
            self.assertEqual(result.returncode, 2)
            self.assertIn("unable to read eval JSON", result.stderr)


class ClassificationTests(unittest.TestCase):
    def test_recommendations_at_policy_boundaries(self) -> None:
        cases = [
            (None, (0, 100), False, "fix-required"),
            ((99, 100), (0, 100), False, "fix-required"),
            ((0, 0), (0, 100), False, "fix-required"),
            ((100, 100), (0, 100), True, "regression"),
            ((100, 100), None, False, "reference"),
            ((100, 100), (0, 0), False, "reference"),
            ((100, 100), (100, 100), False, "regression"),
            ((100, 100), (70, 100), False, "main"),
            ((100, 100), (71, 100), False, "reference"),
        ]
        for with_score, without_score, dependent, expected in cases:
            with self.subTest(with_score=with_score, without_score=without_score, dependent=dependent):
                suite, reason = classify(
                    with_score=with_score,
                    without_score=without_score,
                    skill_context_dependent=dependent,
                    main_delta_floor=30.0,
                )
                self.assertEqual(suite, expected)
                self.assertTrue(reason)

    def test_cli_uses_scenario_metadata_and_selection(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "run.json"
            first = scenario("first task", solution("usage-spec", 100), solution("baseline", 20))
            first["shortDescription"] = "First task"
            second = scenario("second task", solution("usage-spec", 100), solution("baseline", 20))
            second["shortDescription"] = "Second task"
            path.write_text(json.dumps(payload(first, second)), encoding="utf-8")
            no_selection = run_script("classify_eval_result.py", path)
            self.assertEqual(no_selection.returncode, 1)
            self.assertIn("multiple scenarios", no_selection.stderr)
            (root / "criteria-meta.json").write_text(
                json.dumps({"metadata": {"evidence_type": "skill_context_dependent"}}),
                encoding="utf-8",
            )
            result = run_script(
                "classify_eval_result.py", path, "--scenario", "second task",
                "--scenario-dir", root,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("scenario: Second task", result.stdout)
            self.assertIn("recommended-suite: regression", result.stdout)


class EvidenceTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.state = self.root / "state.json"
        self.run_json = self.root / "run.json"
        self.skill = self.root / "skill"
        self.skill.mkdir()
        (self.skill / "SKILL.md").write_text("initial", encoding="utf-8")
        for suite in ("evals", "evals-reference", "evals-regression"):
            (self.root / suite).mkdir()
        for name in ("clean", "partial"):
            directory = self.root / "evals" / name
            directory.mkdir()
            (directory / "task.md").write_text(name, encoding="utf-8")

    def evidence(self, command: str, *args: object) -> str:
        result = run_script("eval_evidence.py", command, *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def state_args(self, fingerprint: str) -> list[object]:
        return ["--file", self.state, "--fingerprint", fingerprint, "--repo-root", self.root]

    def test_ingest_remaining_status_and_invalidation(self) -> None:
        fingerprint = self.evidence("fingerprint", "--skill-dir", self.skill)
        args = self.state_args(fingerprint)
        self.assertEqual(
            self.evidence("remaining", *args, "--suite", "main").splitlines(),
            ["clean", "partial"],
        )
        self.run_json.write_text(
            json.dumps(payload(
                scenario("clean", solution("usage-spec", 100)),
                scenario("partial", solution("usage-spec", 99)),
                scenario("unrecognized task", solution("usage-spec", 100)),
            )),
            encoding="utf-8",
        )
        self.assertEqual(
            self.evidence("ingest", *args, "--suite", "main", "--run-json", self.run_json),
            "clean",
        )
        self.assertEqual(self.evidence("remaining", *args, "--suite", "main"), "partial")
        status = self.evidence("status", *args)
        self.assertIn("main: 1/2 validated", status)
        self.assertIn("missing: partial", status)

        (self.root / "evals" / "clean" / "criteria.json").write_text("{}", encoding="utf-8")
        self.assertEqual(
            self.evidence("remaining", *args, "--suite", "main").splitlines(),
            ["clean", "partial"],
        )
        self.assertIn("main: 0/2 validated", self.evidence("status", *args))

        self.run_json.write_text(
            json.dumps(payload(scenario("clean", solution("usage-spec", 100)))),
            encoding="utf-8",
        )
        self.assertEqual(
            self.evidence("ingest", *args, "--suite", "main", "--run-json", self.run_json),
            "clean",
        )
        self.assertEqual(self.evidence("remaining", *args, "--suite", "main"), "partial")
        (self.skill / "SKILL.md").write_text("changed", encoding="utf-8")
        changed = self.evidence("fingerprint", "--skill-dir", self.skill)
        self.assertNotEqual(changed, fingerprint)
        self.assertEqual(
            self.evidence("remaining", *self.state_args(changed), "--suite", "main").splitlines(),
            ["clean", "partial"],
        )

    def test_ingest_with_no_passing_scenarios_does_not_create_state(self) -> None:
        self.run_json.write_text(
            json.dumps(payload(scenario("partial", solution("usage-spec", 99)))),
            encoding="utf-8",
        )
        self.assertEqual(
            self.evidence("ingest", *self.state_args("fingerprint"), "--suite", "main",
                          "--run-json", self.run_json),
            "",
        )
        self.assertFalse(self.state.exists())


class ImpactTests(unittest.TestCase):
    def test_rank_and_limit_on_temporary_repository(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill_dir = root / "skills" / "java-streams"
            skill_dir.mkdir(parents=True)
            skill = skill_dir / "SKILL.md"
            skill.write_text("original\n", encoding="utf-8")
            for suite, name, content in [
                ("evals", "aggregation", "aggregate collector summary"),
                ("evals-reference", "filter", "collector filter"),
                ("evals-regression", "unrelated", "network socket"),
            ]:
                folder = root / suite / name
                folder.mkdir(parents=True)
                (folder / "task.md").write_text(content, encoding="utf-8")

            env = dict(ENV, GIT_AUTHOR_NAME="Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
                       GIT_COMMITTER_NAME="Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid")
            # Commit only throwaway fixture data, never the contribution checkout.
            for command in (["init", "-q"], ["add", "."],
                            ["-c", "commit.gpgsign=false", "-c", f"core.hooksPath={os.devnull}",
                             "commit", "-qm", "fixture"]):
                subprocess.run(["git", *command], cwd=root, env=env, check=True,
                               capture_output=True, text=True)
            args = ["--repo-root", root, "--base-ref", "HEAD"]
            untouched = run_script("eval_impact.py", *args)
            self.assertEqual(untouched.returncode, 0, untouched.stderr)
            self.assertEqual(untouched.stdout, "")
            skill.write_text("aggregate collector summary\n", encoding="utf-8")
            ranked = run_script("eval_impact.py", *args)
            self.assertEqual(ranked.returncode, 0, ranked.stderr)
            self.assertEqual(ranked.stdout.splitlines(), ["main:aggregation", "reference:filter"])
            limited = run_script("eval_impact.py", *args, "--limit", "1", "--explain")
            self.assertEqual(limited.returncode, 0, limited.stderr)
            label, score, path = limited.stdout.strip().split("\t")
            self.assertEqual(label, "main:aggregation")
            self.assertGreater(float(score), 0)
            self.assertEqual(Path(path), Path("evals/aggregation"))
            high_threshold = run_script("eval_impact.py", *args, "--min-score", "1000")
            self.assertEqual(high_threshold.returncode, 0, high_threshold.stderr)
            self.assertEqual(high_threshold.stdout, "")


if __name__ == "__main__":
    raise SystemExit(unittest.main())
