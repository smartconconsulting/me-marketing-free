# Install in one project

The skill works from its own directory. Use a folder you control. Inspect existing installations before adding another copy. Do not overwrite a different skill with the same name.

## From GitHub

Run these commands in the target project with Node.js and npm. Choose project scope if prompted.

```sh
npx skills add smartconconsulting/me-marketing-free --list
npx skills add smartconconsulting/me-marketing-free --skill me-marketing-free -a codex
npx skills list -a codex
```

Use the main branch for the six persuasion checks and the Pre-Suasion guide. The [v1.0.0 release](https://github.com/smartconconsulting/me-marketing-free/releases/tag/v1.0.0) predates both. For that fixed version, download its ZIP and SHA-256 file. On macOS, run `shasum -a 256 -c me-marketing-free-v1.0.0.zip.sha256` alongside the ZIP before extracting it.

## From a local copy

With Node.js and npm available, open the unpacked repository in a terminal. Confirm the contents before running any installer. The CLI may ask to download a package or select an installation method. Use project scope.

```sh
npx skills add . --list
npx skills add . --skill me-marketing-free -a codex
npx skills list -a codex
```

For another project, open that project and replace the source dot with the relative path to the unpacked repository. For instance, use `../me-marketing-free` if that is the name of the adjacent folder. The tested CLI release was 1.7.0. The installer can create a local lock file. Review it before committing project changes.

To skip the installer entirely, place just the `skills/me-marketing-free` directory under your project’s `.agents/skills` folder. Keep its contents together. No global settings are required.

## Check discovery

Start a fresh Codex session in the target project. Try an explicit request.

> $me-marketing-free Draft a short, polite request for feedback after a trial lesson.

In a separate session ask for a reply to a price objection without naming the skill. Confirm selection via an actual read of the entry file and its relevant guide. A good-looking answer alone does not prove selection. Use the explicit name if the agent misses a request. The CLI may omit descriptions by default. On Codex CLI 0.179.0 you can compare a single session with `codex -c features.omit_skill_descriptions=false`. This can increase context usage. No persistent change is needed.

Run the following from a project with the skill installed.

```sh
python3 .agents/skills/me-marketing-free/scripts/funnel.py enquiries=20 bookings=4
```

Look for 20 percent in the overall result. Python is optional for writing and strategy tasks.

## Remove and reinstall

For a CLI-managed project installation, use the following from the same project. Check that the named folder is gone before reinstalling.

```sh
npx skills remove me-marketing-free -a codex
```

For a manual installation, remove only the directory you added after checking for edits. To reinstall, repeat the installation steps and start a new session.

## Other hosts

- [Claude Code](https://code.claude.com/docs/en/skills) — place the folder at `.claude/skills/me-marketing-free` in a project. Start a fresh session and check `/me-marketing-free`. Untested.
- [Cursor](https://cursor.com/docs/skills) — from the unpacked project, the Skills CLI provides `npx skills add . --skill me-marketing-free -a cursor`. Inspect project skills after restarting. Untested.
- Other [Agent Skills](https://agentskills.io/specification) hosts — import the folder containing SKILL.md. Check relative file access before relying on the guides. Local execution permissions differ.

See [Codex skills](https://developers.openai.com/codex/skills/) and the [Skills CLI](https://github.com/vercel-labs/skills) for discovery paths, supported agents and installer behaviour. The CLI has its own telemetry preferences, including `DISABLE_TELEMETRY=1`.
