# SEO & AEO Infrastructure

An agent skill for figuring out how people find your project on Google and in AI answers, and what happens after they click.

It helps you use tools such as OpenSEO, OpenAEO, Treg, Google Search Console and PostHog together. Each integration is optional. The skill works with the evidence your project can provide and tells you where the gaps are.

## Install

In a project with Node.js and Git, run

```sh
npx skills add Loomlyne/seo-aeo-infrastructure --skill seo-aeo-infrastructure
```

Choose the agent and installation scope when prompted. For a project you also work on in the cloud, choose a project install. Include the skill files in the workspace your cloud agent opens.

Alternatively, ask Codex to install the skill from [this GitHub folder](https://github.com/Loomlyne/seo-aeo-infrastructure/tree/main/skills/seo-aeo-infrastructure) using its skill installer.

### Cloud and manual setup

Copy the complete [skill directory](skills/seo-aeo-infrastructure) into a skill directory your agent reads. For a Codex project, the entry point should be `.agents/skills/seo-aeo-infrastructure/SKILL.md`. Keep the sibling directories with it. For an ephemeral environment, include the files in your project or restore them at setup. Start a new session if your agent needs to rediscover skills.

GitHub hosts the files. Your agent runs the workflow. Access to private repositories, analytics and paid services stays with your environment. Installation does not start scheduled jobs, connect accounts or grant permissions.

## Try it

```text
Use $seo-aeo-infrastructure to investigate this project before asking me
questions. Trace a search visit to a real business outcome. Check which
integrations actually work, use free checks only, and ask me one decision
at a time. Finish with a measurable pilot. Do not change the live site.
```

For example, if a software company gets traffic to its pricing page but closes sales offline, the skill can trace where attribution stops. It might ask whether qualified demos or signed contracts should guide the first experiment, given the length of the sales cycle.

## What happens

1. Map the product, public and private surfaces, existing decisions and data sources.
2. Check what visitors and crawlers can see, which AI answers mention or cite you, and where competitors appear. Label unavailable evidence.
3. Adapt [60 questions across nine areas](skills/seo-aeo-infrastructure/references/interview.md) to the project. Skip settled questions and follow up on gaps.
4. Produce an owner summary and a technical plan with evidence, integration status, costs, a pilot, success criteria and rollback steps. Use an existing GSD phase or standalone notes.

The optional Python 3 helper indexes candidate paths and recognized package names locally. It never executes project code. Review the output before sharing it because paths can contain private information. It cannot establish whether a live integration works.

```sh
python3 .agents/skills/seo-aeo-infrastructure/scripts/map_project.py . --limit 5
```

See the [research protocol](skills/seo-aeo-infrastructure/references/research.md) and [delivery guide](skills/seo-aeo-infrastructure/references/delivery.md). Results depend on your agent, available evidence and permissions. Search rankings and AI recommendations cannot be guaranteed.
