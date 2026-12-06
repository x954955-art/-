export const meta = {
  name: 'ai-semis-report-review',
  description: '検証レポートの3方向査読(事実と出典・数値と計算・網羅性と論理)と、修正パッチの作成',
  phases: [
    { title: 'Critique', detail: '事実と出典、数値と計算、網羅性と論理の査読' },
    { title: 'Revise', detail: '指摘の検証と修正パッチの作成(適用は呼び出し側)' },
  ],
}

const ROOT = '/home/user/-'
const TITLE = 'AI半導体 投資対話 独立検証'
const NOTES_DIR = `${ROOT}/research_notes/${TITLE}`
const REPORT = `${ROOT}/reports/${TITLE}.md`
const SKILL = '/root/.claude/skills/synced/a5379ee4-cc85-448c-9934-8d3f964f3a64_69354bfd-6b10-4137-a06d-0b6e59728eb6/deep-research'
const PDF_TXT = '/tmp/claude-0/-home-user--/b9dc04b9-d7df-52ba-95a4-dfa9db6f4087/scratchpad/source/chatgpt_dialogue.txt'
const URL_CHECK = (args && args.urlCheck) || '(none supplied)'
const MECH_CHECK = (args && args.mechanicalCheck) || '(none supplied)'

const FINDINGS_SCHEMA = {
  type: 'object',
  properties: {
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string', description: 'F1, F2, ... for the facts critic; N1, ... for the numbers critic; L1, ... for the logic critic' },
          location: { type: 'string', description: 'section number and a short exact quotation that identifies the passage' },
          problem: { type: 'string' },
          fix: { type: 'string', description: 'the corrected text or the specific action to take' },
          evidence: { type: 'string', description: 'notes file and passage, or URL, that supports the correction' },
          severity: { type: 'string', enum: ['high', 'medium', 'low'] },
          inGeneratedPart: { type: 'boolean', description: 'true if the passage lies inside a mechanically generated part (between "generated:start" and "generated:end" comment markers: the verdict table in section 3.3, the scenario tables in section 9, 付録A, 付録B, 出典一覧)' },
        },
        required: ['id', 'location', 'problem', 'fix', 'evidence', 'severity', 'inGeneratedPart'],
      },
    },
    checkedCount: { type: 'number', description: 'how many statements or numbers you checked' },
    overall: { type: 'string' },
  },
  required: ['findings', 'checkedCount', 'overall'],
}

const CRITIC_CONTEXT = `A report has been assembled at
  ${REPORT}
It is an independent review (in Japanese) of a ChatGPT investment conversation dated 2026-11-14 about NVIDIA, AI semiconductors, related stocks, Anthropic and OpenAI; the conversation text is at ${PDF_TXT}. Sections 1 to 11 were written by several writers from the notes in ${NOTES_DIR}/ : corrected fact sheets (facts_*.md), consistency_audit.md (overrides the fact sheets where they differ), price_data.md (closing prices; valuation base date 2026-12-04), scenario_model.md (final scenario assumptions and computed results), analysis_*.md (analyses), plus the underlying first-pass notes (<area>.md) and verification records (verification_<area>.md). Parts of the report between HTML comment markers "generated:start" and "generated:end" (the table of verdicts in section 3.3, the scenario tables in section 9, 付録A, 付録B and 出典一覧) were inserted mechanically from scenario_model.md and the fact sheets; treat them as the reference for the prose, and report a problem inside them only if it is a real error (set inGeneratedPart to true). Today is 2026-12-06.
You are one of three independent critics. Do NOT edit the report or any other file; return findings only. Report only real problems that you have checked twice; do not pad the list with matters of taste. For each finding give the exact passage (quote it exactly so it can be located), what is wrong, the corrected text, and the evidence.`

const criticFacts = `${CRITIC_CONTEXT}

Your lens: facts and sources.
1. Read the whole report. For every factual statement in sections 3 and 4, and for the factual statements that carry weight in sections 1 and 5 to 11, check it against the fact sheets and consistency_audit.md (and the working papers when needed): figures, dates, names, definitions (GAAP or non-GAAP, basic or fully diluted, fiscal period, trailing or forward), verdict labels, and whether a press-report-only item is presented as established fact.
2. The table of verdicts in section 3.3 is compiled mechanically from the fact sheets (71 claims). Check that the tally in section 3.1 agrees with it, that section 3.2 covers every claim whose verdict is not 正確 and states each correction as the fact sheet does, and that no prose section contradicts a verdict.
3. Check the citations in the prose: each inline link must point to the source that actually supports the statement it is attached to (compare with the fact sheet that carries that URL); flag weighty statements of fact with no source. A mechanical check of the report's URLs against the notes gave this result: ${URL_CHECK}. Other mechanical checks (headings, tables, leftover placeholders, internal file names) gave: ${MECH_CHECK}
4. For the 15 statements you judge most consequential for the report's conclusions, open the cited source yourself and confirm (load WebFetch with ToolSearch "select:WebSearch,WebFetch"; it answers through a small model, so ask narrow questions and ask for exact quotations; Bash curl gets HTTP 403 from sec.gov; if a site refuses automated access do not try to get around it; never invent a URL).
5. Flag anything in the report that the notes do not support (possible fabrication or over-reading), and any important fact in the fact sheets — especially a correction or an "unknown" — that the report omits or softens.
Aim to check at least 80 statements.`

const criticNumbers = `${CRITIC_CONTEXT}

Your lens: numbers and arithmetic.
1. Read the whole report and extract every number in the prose and in the hand-written tables that is derived or reproduced: market capitalizations, multiples, growth rates, percentages, sums, differences, scenario assumptions, scenario prices and returns, expected returns, probabilities, required-growth figures, and the recalculations of the conversation's own arithmetic.
2. Every scenario number quoted in the prose (sections 1, 7, 8, 9, 10) must match scenario_model.md exactly (value, rounding, sign, unit, company, scenario, horizon). List every mismatch. Confirm also that the mechanically inserted scenario tables in section 9 are identical to those in scenario_model.md.
3. Recompute every other derived number with a Python script through Bash from the inputs stated in the report or the fact sheets (closing prices from price_data.md): flag differences above 1%, wrong units or currencies, percent versus percentage-point confusion, and numbers whose definition or date is not stated.
4. Check internal consistency: the same quantity must have the same value, date and definition everywhere in the report (share counts, market capitalizations, revenue figures, dates of events), including between the prose and 付録A.
5. Check the description of the scenario method in sections 2 and 9 against the formulas in scenario_model.md, and that the limits of the calculation are stated. Check the statements about the conversation's calculations in section 3.4 against analysis_pdf_calculations.md.
6. Verify independently, with your own script, at least six rows of the results table in scenario_model.md from its assumptions table (cover both calculation methods), to confirm the model arithmetic itself, and say which rows you verified.`

const criticLogic = `${CRITIC_CONTEXT}

Your lens: completeness, logic, independence and readability. You are the skeptical reader the report is written for: someone who asked for a strict third-party review and will act on it.
1. Completeness: does the report answer each of the five items of the request (page 1 of the conversation text) and each of the six open questions on its last page, directly and in substance? Does it list and correct the conversation's errors, mark unconfirmed items as 不明, and give sources with dates? Is anything the request asked for missing or only gestured at?
2. Logic: for each main conclusion, is it supported by the evidence presented? Look for inferences stated as facts, one-sided arguments with no counter-argument, conclusions that go beyond the evidence, contradictions between sections (the sections were written by different writers), and scenario stories or probabilities that conflict with the analysis text. Check that the comparison of expected returns is not presented with more precision or confidence than a three-point subjective scenario model can bear.
3. Independence and balance: does the report merely restate the conversation, or the consensus, anywhere it should have challenged them? Is Anthropic (the maker of the model that produced this review) treated with the same skepticism as the others, and is the conflict of interest disclosed? Is there any buy or sell recommendation or language that reads as one?
4. Currency: the review date is 2026-12-06 — does the report anywhere treat the situation of 2026-11-13 as current, or miss the consequence of a later development for one of its conclusions?
5. Readability: could a careful private investor who has not seen the notes follow every section? Flag undefined jargon, internal labels or file names, unexplained abbreviations, tables without explanation, duplicated passages between sections, inconsistent terms for the same thing, and passages too compressed to follow.
Read the analysis files as needed to judge whether the report represents them fairly.`

const REVISE_SCHEMA = {
  type: 'object',
  properties: {
    patches: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          findingIds: { type: 'string', description: 'the finding id or ids this patch resolves, e.g. "F3" or "F3,N7"' },
          old: { type: 'string', description: 'text copied exactly from the report (same characters, spaces and punctuation); must occur exactly once in the report; keep it as short as uniqueness allows' },
          new: { type: 'string', description: 'the replacement text (to insert new text, repeat the anchor text and add to it)' },
        },
        required: ['findingIds', 'old', 'new'],
      },
    },
    rejected: {
      type: 'array',
      items: {
        type: 'object',
        properties: { id: { type: 'string' }, reason: { type: 'string' } },
        required: ['id', 'reason'],
      },
    },
    forCoordinator: { type: 'array', items: { type: 'string' }, description: 'valid findings that cannot be fixed by a text patch — an error inside a mechanically generated part or in the underlying notes — with what should be done' },
    summary: { type: 'string' },
  },
  required: ['patches', 'rejected', 'forCoordinator', 'summary'],
}

function revisePrompt(findings) {
  return `You are the revising editor of a report at
  ${REPORT}
It is an independent review (in Japanese) of a ChatGPT investment conversation dated 2026-11-14 (text at ${PDF_TXT}). Sections 1 to 11 were written from the notes in ${NOTES_DIR}/ : corrected fact sheets (facts_*.md), consistency_audit.md (overrides the fact sheets where they differ), price_data.md, scenario_model.md (final scenario numbers), analysis_*.md, and the underlying working papers. Parts between HTML comment markers "generated:start" and "generated:end" (the verdict table in section 3.3, the scenario tables in section 9, 付録A, 付録B, 出典一覧) were inserted mechanically and must not be patched. First read ${SKILL}/references/report-writer.md so that your corrections keep to the style the report was written in (the project uses inline source links of the form ([issuer document, date](URL)) rather than numbered references).

Three independent critics (facts and sources; numbers and arithmetic; completeness, logic and readability) reviewed the report. Their findings are below as JSON. For each finding:
- Verify it yourself against the notes (and, for a disputed fact, the source) before acting.
- If it is right, write a patch: "old" copied exactly from the report as it stands (it must occur exactly once — include enough surrounding text to make it unique, but no more), and "new" with the corrected text. If the fix needs new text (a missing answer, a missing counter-argument, a definition, a source link), write it from the notes with sources and attach it to an anchor sentence or heading through a patch. When one correction affects other passages (the same number elsewhere, the conclusion, a table), give a patch for each so the report stays internally consistent. Patches are applied in the order you give them, each to the result of the previous ones, so two patches must not overlap.
- If the finding is wrong, or acting on it would make the report less accurate, reject it and say why.
- Never change a scenario assumption, price, return or probability except to make the prose match scenario_model.md. Never add a fact or a URL that is not in the notes. If a valid finding concerns a mechanically generated part or an error in the notes themselves, do not patch; list it under forCoordinator.
Do NOT edit the report or any other file yourself — in this environment subagents return text and the coordinator applies the patches.

FINDINGS (JSON):
${JSON.stringify(findings)}`
}

// ---------- run ----------
const critics = await parallel([
  () => agent(criticFacts, { label: 'critic:facts-sources', phase: 'Critique', agentType: 'general-purpose', schema: FINDINGS_SCHEMA, effort: 'high' }),
  () => agent(criticNumbers, { label: 'critic:numbers', phase: 'Critique', agentType: 'general-purpose', schema: FINDINGS_SCHEMA, effort: 'high' }),
  () => agent(criticLogic, { label: 'critic:logic-completeness', phase: 'Critique', agentType: 'general-purpose', schema: FINDINGS_SCHEMA, effort: 'high' }),
])
const names = ['facts', 'numbers', 'logic']
const missing = names.filter((n, i) => !critics[i])
if (missing.length) {
  log(`査読が未完了: ${missing.join(', ')}(再開で続行)`)
  return { failed: missing.map(m => `critic:${m}`) }
}
const findings = critics.flatMap((c, i) => (c.findings || []).map(f => ({ ...f, critic: names[i] })))
const count = sev => findings.filter(f => f.severity === sev).length
log(`査読の指摘: ${findings.length} 件(high ${count('high')} / medium ${count('medium')} / low ${count('low')})`)

let revision = { patches: [], rejected: [], forCoordinator: [], summary: '指摘なし' }
if (findings.length) {
  revision = await agent(revisePrompt(findings), { label: 'revise:patches', phase: 'Revise', agentType: 'general-purpose', schema: REVISE_SCHEMA, effort: 'high' })
  if (!revision) {
    log('修正パッチの作成が未完了(再開で続行)')
    return { failed: ['reviser'], findings, critics: critics.map((c, i) => ({ critic: names[i], checkedCount: c.checkedCount, overall: c.overall })) }
  }
}
log(`修正パッチ ${revision.patches.length} 件、却下 ${revision.rejected.length} 件、呼び出し側対応 ${revision.forCoordinator.length} 件`)

return {
  failed: [],
  critics: critics.map((c, i) => ({ critic: names[i], checkedCount: c.checkedCount, overall: c.overall, findings: (c.findings || []).length })),
  findings,
  revision,
}
