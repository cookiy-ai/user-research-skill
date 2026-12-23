# User Research by Cookiy Labs

Why do people order takeout when they planned to cook? Search real interviews
in 1M Voices, ask Cookiy to interview people who changed their dinner plans
this week, then survey a larger group to see how often it happens. You can
do all three in the same Claude conversation.

## Explore 1M Voices and plan a study without an account

Search [1M Voices](https://1mvoices.com/), Cookiy Labs’ public library of
interviews with people around the world. Ask Claude to compare groups, find
examples in respondents’ own words, and link back to the interviews. You can
also draft a research plan, a screening questionnaire, or an interview guide.
Neither search nor planning requires a Cookiy account or API key.

> Search 1M Voices for reasons people give for ordering food instead of
> cooking. Show me three contrasting examples with sources.

> Design a 20-minute interview about the last time someone changed their
> dinner plans. Include a screener and follow-up questions.

## Run interviews and surveys with a Cookiy account

**Ask your own follow-up questions.** Pilot the guide with synthetic
participants, then recruit real people through Cookiy or invite your own
customers. Cookiy conducts interviews in parallel and asks follow-ups based
on each person's answers. Review the study report in Claude or open the same
study in the [Cookiy web app](https://cookiy.ai/) to replay interviews.

> Find 10 people who switched from cooking to takeout this week. Show me the
> estimated recruitment cost and available pool before inviting anyone.

**Measure how often it happens.** Turn interview findings into a multilingual
survey with branching questions and check responses as they come in.

> Draft a survey to find out how often people switch from cooking to ordering
> food. Ask about delivery fees only if they ordered. Show me the draft before
> publishing.

## Setup and data

- **1M Voices** sends search terms and filters to `app.1mvoices.com`. Some
  full interview pages require sign-in. Claude may also fetch product
  information from `cookiy.ai`.
- **Cookiy studies** require Node.js 18+ and the Cookiy CLI. If the CLI is
  missing, the skill directs Claude to install `@cookiyai/cookiy-cli` globally
  from npm. `cookiy save-token` stores the sign-in token locally. Keep it out
  of chat. The CLI sends study inputs and requests to `s-api.cookiy.ai`.
- **Costs** may apply to recruitment, interviews, and other study operations.
  Review the scope and price before confirming a paid action.

If a request fails, check network access and, for Cookiy studies, your sign-in.
See the [setup guide](https://cookiy.ai/agent-skill/) or
[report a bug](https://github.com/cookiy-ai/user-research-skill/issues).
For account or privacy questions, email [support@cookiy.com](mailto:support@cookiy.com).

[Privacy policy](https://cookiy.ai/privacy/) · [Terms of service](https://cookiy.ai/terms/)
