import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import test from "node:test";

const cliPath = resolve("bin/frontend-skills.mjs");

function runCli(args) {
  return spawnSync(process.execPath, [cliPath, ...args], {
    encoding: "utf-8",
    env: { ...process.env, PYTHON: process.env.PYTHON || "python3" },
  });
}

test("help prints usage and exits 0", () => {
  const res = runCli(["--help"]);
  assert.equal(res.status, 0);
  assert.match(res.stdout, /frontend-skills install/);
});

test("unknown subcommand exits 2", () => {
  const res = runCli(["bogus"]);
  assert.equal(res.status, 2);
});

test("default dry-run selects react + nextjs + seo and skips i18n", () => {
  const dir = mkdtempSync(join(tmpdir(), "fs-cli-"));
  try {
    const res = runCli(["install", "--dry-run", "--json", "--project", dir]);
    assert.equal(res.status, 0, res.stderr);
    const data = JSON.parse(res.stdout);
    assert.deepEqual(data.frameworks, ["react", "nextjs"]);
    assert.equal(data.platform, "web");
    assert.equal(data.seo.included, true);
    assert.equal(data.i18n.included, false);
    assert.ok(data.skills.includes("design-taste-frontend"));
    assert.ok(data.skills.includes("anti-ui-slop"));
    assert.ok(data.skills.includes("playwright-cli"));
    assert.ok(data.skills.includes("security-review"));
    assert.ok(data.skills.includes("seo-audit"));
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("expo dry-run pulls react-native, skips seo/browser tools, detects i18next", () => {
  const dir = mkdtempSync(join(tmpdir(), "fs-cli-expo-"));
  try {
    writeFileSync(
      join(dir, "package.json"),
      JSON.stringify({ dependencies: { i18next: "^24.0.0" } }),
    );
    const res = runCli([
      "install",
      "--dry-run",
      "--json",
      "--project",
      dir,
      "--framework",
      "expo",
      "--agent",
      "codex",
      "--agent",
      "antigravity",
      "--ci",
      "--ads",
    ]);
    assert.equal(res.status, 0, res.stderr);
    const data = JSON.parse(res.stdout);
    assert.deepEqual(data.frameworks, ["expo", "react-native"]);
    assert.equal(data.platform, "native");
    assert.equal(data.seo.included, false);
    assert.equal(data.i18n.included, true);
    assert.ok(data.skills.includes("i18next-localization"));
    assert.ok(data.skills.includes("eas-workflows"));
    assert.ok(data.skills.includes("gh-fix-ci"));
    assert.ok(data.skills.includes("ads-audit"));
    assert.ok(!data.skills.includes("seo-audit"));
    assert.ok(!data.skills.includes("playwright-cli"));
    assert.ok(!data.skills.includes("web-perf"));
    assert.ok(!data.skills.includes("deploy-to-vercel"));
    assert.deepEqual(data.agents, ["codex", "antigravity"]);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("npm run works with --dry-run and legacy --profile", () => {
  const res = spawnSync(
    "npm",
    ["run", "--silent", "frontend-skills", "--", "install", "--profile", "core", "--dry-run", "--json"],
    { encoding: "utf-8" },
  );
  assert.equal(res.status, 0, res.stderr);
  const data = JSON.parse(res.stdout);
  assert.deepEqual(data.profiles, ["core"]);
  assert.equal(data.skills.length, 4);
});

test("packed CLI runs from a clean directory", () => {
  const dir = mkdtempSync(join(tmpdir(), "fs-package-"));
  try {
    const pack = spawnSync("npm", ["pack", "--silent", "--pack-destination", dir], {
      encoding: "utf-8",
    });
    assert.equal(pack.status, 0, pack.stderr);
    const archive = join(dir, pack.stdout.trim());
    const run = spawnSync(
      "npm",
      ["exec", "--offline", "--yes", `--package=${archive}`, "--",
        "frontend-skills", "install", "--dry-run", "--json", "--project", dir],
      { cwd: dir, encoding: "utf-8" },
    );
    assert.equal(run.status, 0, run.stderr);
    assert.deepEqual(JSON.parse(run.stdout).frameworks, ["react", "nextjs"]);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
