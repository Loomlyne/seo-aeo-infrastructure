![Loomlyne agent skill — SEO & AEO Infrastructure](docs/images/cover.png)

**What happens after someone finds you on Google or in an AI answer?** This skill helps your coding agent trace that journey through your project, find gaps in the evidence and design a small experiment you can measure.

It works alongside **OpenSEO, OpenAEO, Treg, Google Search Console and PostHog**. Use the tools you already have. The agent checks what each source can tell you and flags anything it cannot verify.

[Install](#install) · [First run](#first-run) · [Animated example](#example) · [Integrations](#integrations) · [Inside the skill](#inside-the-skill)

## Install

From the root of your project, with Node.js and Git available, run

```sh
npx skills add Loomlyne/seo-aeo-infrastructure --skill seo-aeo-infrastructure
```

Select your agent and choose **project** to keep the skill with that repository, or **global** to reuse it across projects on the same machine.

<details>
<summary><strong>Install from a Codex chat</strong></summary>

Paste this into a session with the skill installer available.

```text
Use $skill-installer to install the skill from
https://github.com/Loomlyne/seo-aeo-infrastructure/tree/main/skills/seo-aeo-infrastructure
```

Start a new session if the skill does not appear immediately.

</details>

<details>
<summary><strong>Set up a cloud workspace or install manually</strong></summary>

1. Copy the entire [skill folder](skills/seo-aeo-infrastructure) into a directory your agent reads. For a Codex project, use `.agents/skills/seo-aeo-infrastructure/`.
2. Keep `SKILL.md`, `agents/`, `references/` and `scripts/` together. Include the folder in the repository your cloud workspace checks out, or restore it during workspace setup.
3. Start a fresh agent session in that project. Ask it to load `$seo-aeo-infrastructure` and identify the project before doing research.
4. Connect only the services you want the agent to use, through your environment’s approved sign-in or secret manager. Keep credentials out of the repository.

GitHub hosts the files. Your agent runs the workflow. A local installation does not sync account access to the cloud.

</details>

## First run

Open the project in your agent and paste this prompt.

```text
Use $seo-aeo-infrastructure to investigate this project.
Trace one search visit to a real business outcome.
Check which integrations work and use free checks only.
Ask me one decision at a time, then propose a measurable pilot.
Keep the live site unchanged.
```

The agent starts with your code, public pages and available data. It draws from [60 questions across nine areas](skills/seo-aeo-infrastructure/references/interview.md), skips settled decisions and asks follow-ups where your answers change the plan.

## Example

![An isometric scanner passes over a pricing page and reveals a break between the demo form and the sales record](docs/images/walkthrough.gif)

In this example, a software company has a 90-day sales cycle. Search Console shows clicks to the pricing page. The scanner illustrates what the agent discovers in the code and CRM records. The demo form drops the referral source, so the sales team cannot tell which visits led to qualified demos.

**The decision** — Should the team wait for signed contracts or measure qualified demos first?

**The pilot** — Preserve the referral source through one demo form. Verify that a test record reaches the CRM, count unknown sources separately and reconcile demos with revenue when deals close.

## Integrations

Every integration is optional. Start with the evidence available in your project.

| Question | Useful sources |
| --- | --- |
| Can search engines find the right pages? | Google Search Console, server responses and sitemaps |
| Which searches and competitors deserve attention? | OpenSEO, Treg and public search results |
| Which AI answers mention, recommend or cite you? | OpenAEO and accessible answer engines |
| Where do visitors drop out? | PostHog, GA4 or existing analytics |
| Which visits lead to real outcomes? | Your CRM, order system or subscription records |

Installation does not connect accounts, buy credits or schedule background jobs. Ask for a free-only investigation to keep paid checks out of scope.

## Inside the skill

| Resource | What it covers |
| --- | --- |
| [Skill instructions](skills/seo-aeo-infrastructure/SKILL.md) | How the agent investigates a project and guides the discussion |
| [Research protocol](skills/seo-aeo-infrastructure/references/research.md) | How to verify integrations, search results, AI answers and attribution |
| [Interview guide](skills/seo-aeo-infrastructure/references/interview.md) | How questions adapt to different products and audiences |
| [Delivery guide](skills/seo-aeo-infrastructure/references/delivery.md) | Owner summary, technical plan, success criteria and rollback steps, with or without GSD |

<details>
<summary><strong>Optional Python 3 project scanner</strong></summary>

After a Codex project installation, run this from the project root.

```sh
python3 .agents/skills/seo-aeo-infrastructure/scripts/map_project.py . --limit 5
```

The [scanner](skills/seo-aeo-infrastructure/scripts/map_project.py) lists candidate files and recognized dependencies locally. It does not execute project code or check live accounts. Review paths for sensitive information before sharing the output.

</details>
