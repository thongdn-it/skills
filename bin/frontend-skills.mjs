#!/usr/bin/env node
import { spawnSync } from "node:child_process";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const installerScript = resolve(__dirname, "..", "tools", "install_frontend_skills.py");

function usage() {
  console.log(`Usage: frontend-skills install [options]

Options:
  --dry-run                Print planned commands without modifying the project
  --json                   Output dry-run plan as JSON
  --project <path>         Target project directory (defaults to cwd)
  --global-link            Install globally and link skills into the project
  --agent <name>           Repeatable: codex, antigravity (default: codex)
  --framework <name>       Repeatable: react, nextjs, vue, angular, svelte, react-native, expo
                           (default when omitted: react + nextjs; expo includes react-native)
  --cloud <name>           Repeatable: vercel, cloudflare, aws, azure
  --profile <name>         Legacy profile mode: core, vercel, cloudflare, aws, azure, all
  --web-audit              Include web-quality-audit skill (web/mixed only)
  --ai-seo                 Include ai-seo and schema skills (web/mixed only)
  --aso                    Include App Store / Google Play aso skill
  --motion                 Include motion-framer skill (React/Next.js only)
  --gsap                   Include gsap-core + framework adapter (gsap-react/gsap-frameworks)
  --gsap-timeline          Include gsap-timeline skill (web/mixed)
  --gsap-scroll            Include gsap-scrolltrigger skill (web/mixed)
  --gsap-perf              Include gsap-performance skill (web/mixed)
  --analytics              Include analytics skill (does not include ads)
  --monitoring             Include Sentry monitoring skill
  --figma                  Include Figma implement-design skill
  --ci                     Include CI skill (and eas-workflows when expo is selected)
  --ads                    Include thongdn-it/skills ads-audit skill
  -h, --help               Show this help message
`);
}

const args = process.argv.slice(2);
if (args.length === 0 || args[0] === "-h" || args[0] === "--help") {
  usage();
  process.exit(0);
}

const [command, ...rest] = args;
if (command !== "install") {
  console.error(`Unknown command: ${command}\n`);
  usage();
  process.exit(2);
}

if (rest.includes("-h") || rest.includes("--help")) {
  usage();
  process.exit(0);
}

const usesLegacyProfile = rest.includes("--profile");
const pyArgs = [installerScript];
if (!usesLegacyProfile) {
  pyArgs.push("--mode", "bundle");
}
pyArgs.push(...rest);

const pythonBin = process.env.PYTHON || "python3";
const result = spawnSync(pythonBin, pyArgs, { stdio: "inherit" });

if (result.error) {
  console.error(`Failed to invoke ${pythonBin}: ${result.error.message}`);
  process.exit(1);
}

process.exit(result.status ?? 1);
