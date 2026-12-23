<!-- Part of the Cookiy user-research skill · https://github.com/cookiy-ai/user-research-skill -->

# Cookiy — End-to-End User Research via CLI

Cookiy automates the full user research lifecycle — both qualitative (via AI-moderated
interviews) and quantitative (via user surveys). Use the installed `cookiy` command from
`@cookiyai/cookiy-cli` for all platform operations.

## Setup

Requires Node.js 18+. If `cookiy` is unavailable, install it:

```bash
npm install -g @cookiyai/cookiy-cli
```

---

## Authentication

If sign-in is required, share the CLI's login URL. `cookiy save-token` saves the token locally.

---

## User Limits

Once per session before non-auth operations, run `cookiy user info` and check limits.

If a failure or request is limit-related, tell the user immediately and mention they can contact
support@cookiy.com to upgrade to enterprise.

Before creating a study from a detailed research plan, compare the planned interview duration with
the user's duration limit, if present. If the plan exceeds the limit, notify the user before
creation and ask whether to adjust the interview questions or study content.

---

## Modules

| Module | Reference | Covers |
|--------|-----------|--------|
| Qualitative Research | [`cookiy-qual.md`](cookiy-qual.md) | Study creation, discussion guides, real participant recruitment, synthetic user interviews, reports — the full interview study workflow |
| Quantitative Research | [`cookiy-quant.md`](cookiy-quant.md) | Survey form creation, real participant recruitment, report — the full survey workflow |
| Billing | [`cookiy-billing.md`](cookiy-billing.md) | Payment (costs) and billing related guidance and operations |

---

## Additional Information

For any issues, contact support@cookiy.com.
