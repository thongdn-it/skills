---
name: frontend
description: Set up a curated frontend skill bundle by selecting frameworks and optional groups, then installing skills directly from their original repositories. Use when the user asks to install or preview frontend skills for a project.
license: MIT
compatibility: Requires Python 3.11+, Node.js with npx, and network access for installation.
---

# Frontend Skills

Match the user's language. Installing this coordinator with the Skills CLI
makes the guide and its catalog available. Upstream skills are downloaded
when the user asks to install the bundle.

## Workflow

1. Identify the target project directory and ask which agent and frameworks to
   use. Default to React and Next.js, and Codex. Offer Vue, Angular, Svelte,
   React Native and Expo. Expo includes React Native.
2. Offer optional cloud, ads, analytics, monitoring, Figma and CI groups.
   Cloud deployment and ads are opt-in. The installer detects i18next and
   includes SEO for web projects.
3. From this skill's directory, preview with Python. Replace the project path
   with the target project. Use the selected flags as needed.

   ```sh
   python3 scripts/install_frontend_skills.py --mode bundle --dry-run --json --project /path/to/app
   ```

   If the working directory differs, use the absolute path to this skill's
   `scripts/install_frontend_skills.py`. Repeat `--framework`, `--agent` and
   `--cloud` for multiple choices. Use `--analytics`, `--monitoring`,
   `--figma`, `--ci` and `--ads` for the corresponding groups.
4. Show the selected skills, pinned sources, destination and warnings.
   Obtain the user's approval for the installation, then run the same command
   without `--dry-run --json`. Report any failures or existing skill conflicts.
5. Verify the installed skill directories in the project and report the result.

The installer downloads into a temporary directory and refuses to overwrite
existing skills. Review upstream instructions before using them. Do not run
upstream scripts, connect cloud accounts or deploy as part of installation.
Loading this skill alone does not authorize installation.
