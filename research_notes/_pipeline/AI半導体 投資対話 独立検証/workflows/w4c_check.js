export const meta = {
  name: 'ai-semis-report-final-check',
  description: '修正後レポートの最終確認(指摘の解消、新たな不整合、シナリオ数値の一致、体裁)と残件の修正パッチ',
  phases: [
    { title: 'Check', detail: '修正の確認と残件のパッチ作成(適用は呼び出し側)' },
  ],
}

const ROOT = '/home/user/-'
const TITLE = 'AI半導体 投資対話 独立検証'
const NOTES_DIR = `${ROOT}/research_notes/${TITLE}`
const REPORT = `${ROOT}/reports/${TITLE}.md`
const PDF_TXT = '/tmp/claude-0/-home-user--/b9dc04b9-d7df-52ba-95a4-dfa9db6f4087/scratchpad/source/chatgpt_dialogue.txt'
const FINDINGS = (args && args.findings) || []
const REVISION = (args && args.revision) || {}
const APPLY_LOG = (args && args.applyLog) || []

const CHECK_SCHEMA = {
  type: 'object',
  properties: {
    unresolved: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string', description: 'the original finding id, or NEW-1, NEW-2 for problems introduced by the revision or newly noticed' },
          location: { type: 'string' },
          problem: { type: 'string' },
          severity: { type: 'string', enum: ['high', 'medium', 'low'] },
        },
        required: ['id', 'location', 'problem', 'severity'],
      },
    },
    patches: {
      type: 'array',
      description: 'exact-text replacements that fix the unresolved items',
      items: {
        type: 'object',
        properties: {
          findingIds: { type: 'string' },
          old: { type: 'string', description: 'text copied exactly from the report; must occur exactly once' },
          new: { type: 'string' },
        },
        required: ['findingIds', 'old', 'new'],
      },
    },
    forCoordinator: { type: 'array', items: { type: 'string' }, description: 'problems that a text patch cannot fix (inside mechanically generated parts or in the notes)' },
    scenarioNumbersMatch: { type: 'boolean', description: 'true if every scenario number quoted in the prose matches scenario_model.md' },
    complete: { type: 'boolean', description: 'true if all sections 1 to 11, 付録A, 付録B and 出典一覧 are present, tables are well formed and nothing is truncated or left as a placeholder' },
    readyToDeliver: { type: 'boolean' },
    summary: { type: 'string' },
  },
  required: ['unresolved', 'patches', 'forCoordinator', 'scenarioNumbersMatch', 'complete', 'readyToDeliver', 'summary'],
}

const prompt = `You are the final checker of a report at
  ${REPORT}
It is an independent review (in Japanese) of a ChatGPT investment conversation dated 2026-11-14 (text at ${PDF_TXT}), written from the notes in ${NOTES_DIR}/ (facts_*.md, consistency_audit.md which overrides the fact sheets, price_data.md, scenario_model.md with the final scenario numbers, analysis_*.md, and working papers). Parts between HTML comment markers "generated:start" and "generated:end" (the verdict table in section 3.3, the scenario tables in section 9, 付録A, 付録B, 出典一覧) were inserted mechanically and must not be patched. Critics raised the findings below; a revising editor wrote patches or rejected findings; the coordinator applied the patches, with the result shown in the apply log (a patch marked not applied did not match the text and so was NOT made).

Your task, reading the report as it now stands:
1. For every finding of high or medium severity, confirm that the problem is fixed, or that the editor's rejection is justified by the notes. Treat every patch that was not applied as unresolved.
2. Check that the applied patches introduced no new error or inconsistency: read each changed passage in context, and look at other places where the same number or statement appears (including section 1 and section 10, which summarize the others).
3. With a Python script through Bash, compare every scenario number quoted in the prose of sections 1 and 7 to 10 with scenario_model.md, and compare the scenario tables in section 9 with scenario_model.md.
4. Confirm that the file is complete: sections 1 to 11, 付録A, 付録B and 出典一覧 present and in order, markdown tables well formed, no leftover placeholder such as "{{TABLE_", no truncated sentence, no internal file names in the prose, both disclosures (the conflict of interest and not-investment-advice) present.
5. Read section 1 (the conclusion) once more as the reader would: is every statement in it supported by the sections that follow, and does it avoid any buy or sell recommendation?
For everything that still needs fixing, give a patch ("old" copied exactly from the report, occurring exactly once; "new" the corrected text), written from the notes. Do NOT edit the report or any other file yourself — the coordinator applies patches. Never change a scenario number except to make the prose match scenario_model.md, and never add a fact or URL that is not in the notes.

FINDINGS (JSON):
${JSON.stringify(FINDINGS)}

EDITOR'S RETURN (JSON):
${JSON.stringify(REVISION)}

APPLY LOG (JSON):
${JSON.stringify(APPLY_LOG)}`

const check = await agent(prompt, { label: 'check:final', phase: 'Check', agentType: 'general-purpose', schema: CHECK_SCHEMA, effort: 'high' })
if (!check) {
  log('最終確認が未完了(再開で続行)')
  return { failed: ['checker'] }
}
log(`最終確認: 残件 ${check.unresolved.length} 件、追加パッチ ${check.patches.length} 件、納品可 ${check.readyToDeliver}`)
return { failed: [], check }
