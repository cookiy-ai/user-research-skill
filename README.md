<!-- Part of the Cookiy user-research skill · https://github.com/cookiy-ai/user-research-skill -->

![Cookiy Labs](assets/logo.svg)

# User Research by Cookiy Labs

Search [1M Voices](https://1mvoices.com/), a public library of interviews with people around the world. Plan a study, recruit participants, and run AI-moderated interviews or surveys with Cookiy — without leaving your AI agent.

**The human layer in the AI stack** — give any AI agent direct access to real human opinions, experiences, and decision-making.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

> ### 👋 New here? Start at [**Cookiy.ai**](https://cookiy.ai)
>
> Want to see Cookiy in action before installing anything? [Open the Cookiy web app](https://cookiy.ai) to design a study, review your interview guide, and watch interviews as they happen.
>
> **Your agent and the web app share the same studies.** Start in Claude Code, Codex, or Cursor, then open Cookiy to review participants, replay interviews, and share the report with your team.

---

## Creators are talking about us 🎬

> **900K+ views** and **5,000+ comments** across creators putting this skill to work.

<table>
  <tr>
    <td width="50%">

https://github.com/user-attachments/assets/5f4b31e8-4cfe-4c96-bae2-511a1636c9c5

<sub><b>@maxjohnscn</b> · 106K views · 1,608 likes · 3,051 comments</sub>

</td>
    <td width="50%">

https://github.com/user-attachments/assets/04fbc50c-d57e-4cf9-9f5d-246d5d55fc72

<sub><b>@maxjohnscn</b> · 57.7K views · 1,176 likes · 1,314 comments</sub>

</td>
  </tr>
  <tr>
    <td width="50%">

https://github.com/user-attachments/assets/f5bf50b6-34e8-4747-bc48-6420fc62333e

<sub><b>@rishiexplainsai</b> · 142K views · 494 likes · 634 comments</sub>

</td>
    <td width="50%">

https://github.com/user-attachments/assets/78b2964d-e100-4ea1-b19d-3b51fab3ae1d

<sub><b>@carrie.researcher</b> · 610K views · 14,093 likes · 111 comments</sub>

</td>
  </tr>
</table>

---

## What is this?

**User Research by Cookiy Labs** is an open-source, MIT-licensed skill for running **qualitative interviews and quantitative surveys** in your AI agent. Describe what you want to learn in plain language, and your agent can take the study from research design to a shareable report.

**Start with what people have already said.** Search [1M Voices](https://1mvoices.com/) across countries and languages, compare groups, and follow each quote back to its interview. Turn what you learn into a research plan, screener, and interview guide. No Cookiy account or API key required.

**Need answers from your own audience?** [Connect to Cookiy](https://cookiy.ai/agent-skill/) to put that plan into action. Recruit real participants who match your criteria or invite your own customers. Cookiy moderates interviews, asks follow-up questions, and delivers a study report you can check against transcripts and recordings. Then run a multilingual survey to see how common each finding is.

For broad audiences, you could hear from your **[first respondent in about 30 minutes](https://cookiy.ai/intro-for-agent.txt)** and have results in hours. Timing depends on the audience and sample size.

---

## Capabilities

| | Capability | Description |
|---|---|---|
| **Search** | 1M Voices | Find interview excerpts, compare groups, and trace findings to their sources |
| **Plan** | Research design | Draft a research plan, screening questionnaire, and interview guide |
| **Pilot** | Synthetic interviews | Test the guide with AI personas and refine your questions before recruiting real people |
| **Qual** | AI-moderated interviews | Recruit real participants, run interviews in parallel, and review the study report alongside transcripts and recordings |
| **Quant** | Multilingual surveys | Screen respondents, branch questions based on earlier answers, and track results for each question |

---

## Search 1M Voices

Ask your agent to search [1M Voices](https://1mvoices.com/), a growing collection of real interviews across countries and languages from Cookiy Labs. No login or API key required.

> “Search 1M Voices for what shoppers say about choosing between price and quality.”

Want to know whether the same trade-off applies to **your product**? Keep going in the same conversation.

> “Turn those findings into a study for people who bought running shoes in the last month. Show me the interview guide, how many people match, and the recruitment cost before we launch.”

---

## Install

### Claude Cowork / Code Desktop

1. `Customize` > `Personal Plugins` > `+` > `Create Plugin` > `Add marketplace`, input `cookiy-ai/user-research-skill`, click `Sync`
2. `Plugins` > `Personal`, click `+` on `User Research by Cookiy Labs`
3. (**Claude Cowork only**) Enable network access: `Profile` (bottom left) > `Settings` > `Capabilities` > `Code execution and file creation` > turn on `Allow network egress`, then set `Domain allowlist` to `All domains` — or add `s-api.cookiy.ai`, `1mvoices.com`, and `app.1mvoices.com` under `Additional allowed domains`.

### Claude Chat Desktop

1. Download the [Skill ZIP file](https://github.com/cookiy-ai/user-research-skill/releases/download/latest/user-research-cookiy-skill.zip)
2. In the app: `Customize` > `Skills` > `+` > `Create Skill` > `Upload a skill`
3. Enable network access: `Profile` (bottom left) > `Settings` > `Capabilities` > `Code execution and file creation` > turn on `Allow network egress`, then set `Domain allowlist` to `All domains` — or add `s-api.cookiy.ai`, `1mvoices.com`, and `app.1mvoices.com` under `Additional allowed domains`.

### Claude Code Terminal

```bash
/plugin marketplace add cookiy-ai/user-research-skill
/plugin install cookiy-user-research@cookiy-ai
/reload-plugins
```

**Upgrading from `user-research`?** Run `/plugin marketplace update cookiy-ai` and `/reload-plugins`. If the plugin is missing, run the install command above with the new name.

**Optional — enable auto-update:** `/plugin`, then choose `Marketplaces` tab > `cookiy-ai` > `Enable auto-update`

### Codex / Cursor / OpenClaw / Other Agents

```bash
npx cookiy-ai
```

Or follow your agent's skill installation instructions to install manually.

---

## Usage

- In Claude Code, use `/cookiy-user-research:user-research-cookiy` for the plugin or `/user-research-cookiy` for a standalone skill install.
- Or just describe your research goal — your agent will load the skill automatically based on semantic matching.

---

## Examples

> *"I want to understand why users churn after onboarding"*
> — Designs a research plan, screener, and interview guide targeting early-stage drop-off.

> *"Interview 10 developers who recently switched CI/CD tools. What made them switch?"*
> — Previews the recruitment pool and cost. Once you approve, Cookiy recruits developers and conducts the interviews. Ask your agent for the study report and links to the recordings.

> *"Survey 200 users about feature satisfaction. Ask dissatisfied users what they would change."*
> — Builds a branching survey, recruits respondents after approval, and shows how answers break down by question.

---

## Star History

[![Star History Chart](assets/star-history.png)](https://www.star-history.com/#cookiy-ai/user-research-skill&Date)

---

## License

[MIT](LICENSE)
