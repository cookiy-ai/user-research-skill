# 1M Voices (One Million Voices)

1M Voices is Cookiy Labs' public collection of multilingual interviews. No Cookiy account is needed to search or analyze them. The full source page may require access.

## Select the evidence

Call `voices_studies` with `view=list`. Match topic, audience and time period. Keep the same `study_id` for all calls within a study. If several studies apply, analyze each separately and organize the answer by finding. Never pool their counts or average their percentages.

- Use `overview` for dates, coverage and languages. Use `questions` to check wording, answered counts and separate follow-ups. Respondents can see different questions.
- Use `variables` with batches of one to five `question_codes` to check coding instructions, sample size and exact tag definitions. For truncated results, narrow the request. Use `schema` for column types and screener values. Reserve `describe` for a request for full metadata.
- If the topic is missing, say what is missing. Do not treat a nearby topic as direct evidence.

## Count respondents

Use `voices_query` with one read-only PostgreSQL SELECT. Verify identifiers against this study's schema. Use unqualified tables. Join `answer.interview_id` to `interview.id` and `answer.question_code` to `question.code`. Check labels in `variable_tag`. For example, to check question coverage:

```sql
SELECT question_code, count(DISTINCT interview_id) AS answered
FROM answer WHERE status = 'answered'
GROUP BY question_code ORDER BY question_code
```

For each group, count distinct eligible respondents with a usable answer and valid coding. Test membership in arrays with `'label' = ANY(column_name)`. Check nulls and empty arrays. Report numerator, denominator and percentage. Explain sampled coding, overlapping tags and small groups (especially under 30). Limit claims to the people studied.

Use aggregates for totals. Results can be truncated at 200 rows or earlier by size. Page with stable ordering and advance by rows received. Narrow large queries and respect retry delays.

## Find and cite examples

Use `voices_search` with a short English phrase, relevant question codes and optional keywords. Match the group with `cohort_sql` returning a single column of interview IDs. Ranked hits illustrate experiences. For an independent sample, draw respondents randomly with SQL and state the sample size.

Read related answers with `voices_interview` using the matching interview ID. Cite the returned `source_url` beside each example. Label excerpts as English renderings of spoken answers. Preserve uncertainty and context, distinguish moderator prompts from responses, and never combine speakers. Omit identifying details. Separate what respondents said from your interpretation.
