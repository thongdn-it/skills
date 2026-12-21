"""Check the example workflow gates and its local command with a fake CLI."""

import os
import subprocess
from pathlib import Path

import yaml

WORKFLOW = Path(__file__).resolve().parents[1] / "skills/frontend-ci/references/app-ci.yml"


def test_preview_job_requires_checks_and_trusted_push():
    workflow = yaml.safe_load(WORKFLOW.read_text())
    job = workflow["jobs"]["preview"]
    assert job["needs"] == "checks"
    assert "github.event_name == 'push'" in job["if"]
    assert "github.ref == 'refs/heads/develop'" in job["if"]
    assert "vars.PREVIEW_ENABLED == 'true'" in job["if"]
    assert job["environment"] == "preview"
    assert workflow["permissions"] == {"contents": "read"}


def test_preview_command_stops_before_deploy_without_configuration(tmp_path):
    workflow = yaml.safe_load(WORKFLOW.read_text())
    command = workflow["jobs"]["preview"]["steps"][-1]["run"]
    cli = tmp_path / "npx"
    cli.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$CALL_LOG"\n')
    cli.chmod(0o755)
    log = tmp_path / "calls"
    env = {"PATH": str(tmp_path) + os.pathsep + os.defpath, "CALL_LOG": str(log)}
    missing = subprocess.run(["sh", "-c", command], env=env, capture_output=True)
    assert missing.returncode != 0
    assert not log.exists()
    empty = {**env, "VERCEL_TOKEN": "", "VERCEL_ORG_ID": "", "VERCEL_PROJECT_ID": ""}
    assert subprocess.run(["sh", "-c", command], env=empty, capture_output=True).returncode != 0
    assert not log.exists()
    env.update(VERCEL_TOKEN="synthetic", VERCEL_ORG_ID="synthetic", VERCEL_PROJECT_ID="synthetic")
    subprocess.run(["sh", "-c", command], env=env, check=True, capture_output=True)
    calls = log.read_text().splitlines()
    assert len(calls) == 3
    assert "deploy --prebuilt" in calls[-1]
    assert "--prod" not in "\n".join(calls)
