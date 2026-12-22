---
name: frontend
description: After installing this guide, ask your agent to install the frontend bundle. Use it to select frameworks and download skills from their original repositories.
license: MIT
compatibility: Requires Python 3.11+, Node.js with npx, and network access for installation.
---

# Frontend Skills

Match the user's language. Installing this coordinator with the Skills CLI
makes the guide and its catalog available. Upstream skills are downloaded
when the user asks to install the bundle. On first use, tell the user
“Ask your agent to install the frontend bundle.” Match the user’s language.

## Workflow

1. Identify the target project directory and ask which agent and frameworks to
   use. Default to React and Next.js, and Codex. Offer Vue, Angular, Svelte,
   React Native and Expo. Expo includes React Native. Offer project installation
   or global installation with links into the target project. Explain that
   global skills are shared across projects and changes affect all linked projects.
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
   `--figma`, `--ci` and `--ads` for the corresponding groups. Add
   `--global-link` to install skills under `~/.agents/skills` and link each
   into the project’s `.agents/skills`.
4. Show the selected skills, pinned sources, destination and warnings.
   Include the global path and project links if selected. Obtain the user's
   approval for the installation, then run the same command
   without `--dry-run --json`. Report any failures or existing skill conflicts.
5. Verify the installed skill directories in the project and report the result.

The installer downloads into a temporary directory and refuses to overwrite
existing skills. Global mode reuses skills previously installed by this tool
from the same pinned source. It refuses unknown or conflicting global skills.
Removing a global skill breaks its project links. Review upstream instructions before using them. Do not run
upstream scripts, connect cloud accounts or deploy as part of installation.
Loading this skill alone does not authorize installation.
