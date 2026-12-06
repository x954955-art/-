export const meta = {
  name: 'ai-semis-report-write',
  description: '検証レポートの執筆(7つの章担当と、結論・方法・総括を書く統括担当)。本文はテキストで返し、保存は呼び出し側で行う',
  phases: [
    { title: 'Sections', detail: '章ごとの執筆(事実確認、計算と手法、対話後の変化、利益構造、企業の優位性、中小型株、シナリオ)' },
    { title: 'Lead', detail: '結論・方法・6つの問いへの回答・今後の確認点と、章間の整合' },
  ],
}

const ROOT = '/home/user/-'
const TITLE = 'AI半導体 投資対話 独立検証'
const NOTES_DIR = `${ROOT}/research_notes/${TITLE}`
const SKILL = '/root/.claude/skills/synced/a5379ee4-cc85-448c-9934-8d3f964f3a64_69354bfd-6b10-4137-a06d-0b6e59728eb6/deep-research'
const PDF_TXT = '/tmp/claude-0/-home-user--/b9dc04b9-d7df-52ba-95a4-dfa9db6f4087/scratchpad/source/chatgpt_dialogue.txt'
const TALLY = (args && args.verdictTally) || '(not supplied — count from the fact sheets)'

const QUESTION = `ChatGPTと行ったAI半導体・関連株の投資分析の記録(2026年11月14日作成、全15ページ)を、前提や結論を鵜呑みにせず、独立した第三者として厳しく検証する。具体的には、(1) 2026年11月時点の株価・PER・時価総額・決算・IPO情報・提携発表の事実確認、(2) AIが人間を超える半導体設計能力を獲得した場合に、CUDA・ASIC・EDA・製造・先端パッケージング・光通信・電力設備に残る利益の構造、(3) TSMC/ASML/Broadcom/NVIDIA/Alphabet/Amazon/Anthropic/OpenAI の経済的優位性、(4) CAMT/ACMR/AEHR/AAOI/POET/CBRS/SOPH の競争優位・成長率・希薄化・顧客集中・現在評価、(5) 5〜10年後の強気・基本・弱気シナリオを検証し、誤りを訂正したうえで、期待リターンと破綻条件を比較する。確認できない情報は不明と明記し、一次資料のURLと日付を示す。あわせて、記録の最終ページにある6つの未解決論点 — ①AIが設計・ソフトウェア移植・システム設計・検証・製造プロセス最適化まで自動化した時にCUDA・EDA・製造装置のどの参入障壁が残るか、②学習と推論を分けたときのGPU・独自ASIC・光接続・HBMの利益配分の変化、③NVIDIA・TSMC・ASML・Broadcomの企業価値に織り込まれている成長と株価が下がる前提、④中小型株のうち再現困難な技術・価格決定力・顧客の継続性・希薄化耐性を持つ企業、⑤OpenAI・Anthropicが生み出す価値の帰属先(モデル開発会社か、クラウド・半導体・アプリケーション・顧客か)、⑥元の会話にある数値・IPO・決算・提携・人物異動・出典の誤りの一覧と訂正 — に答える`

const PLAN = `1 結論 / 2 検証の方法と前提 / 3 事実確認の結果 / 4 対話の後に変わったこと(2026-11-14〜12-06)/ 5 AIが半導体設計で人間を超えた場合の利益構造 / 6 学習・推論の利益配分と、価値は誰に帰属するか / 7 主要企業の経済的優位性と、株価が織り込む成長 / 8 中小型7銘柄 / 9 5〜10年のシナリオ、期待リターン、破綻条件の比較 / 10 6つの問いへの回答 / 11 今後の確認点 / 付録A 主張別の判定と出典(every claim ID with its verdict, the correct fact, later changes and source URLs — compiled mechanically from the fact sheets, so the body need not repeat every URL) / 付録B シナリオの根拠と破綻条件(per company, compiled mechanically from scenario_model.md)/ 出典一覧(compiled mechanically from the links in the text)`

function common(assignment, sizeKb) {
  return `Read the notes in ${NOTES_DIR}/ and write part of a research report that answers: ${QUESTION}。

**As a first step, you must read ${SKILL}/references/report-writer.md for instructions on how to write your research report.**

You are one of eight writers producing a single report titled 「${TITLE}」. Your part: ${assignment}

The material. The document under review is the conversation record at ${PDF_TXT} (text extracted from the PDF; read the parts relevant to your section so you know exactly what is being reviewed). The notes directory is layered:
- Final material: the eight corrected fact sheets facts_*.md (final verdict on each claim, key figures with source URL and date, unknowns); consistency_audit.md (cross-file corrections and the unified list of key values — it overrides a fact sheet where they differ); scenario_model.md (the final scenario assumptions and computed results); analysis_pdf_calculations.md (audit of the conversation's arithmetic and methods); analysis_profit_structure.md, analysis_value_accrual.md (cross-cutting analyses); analysis_semis_largecap.md, analysis_platforms_labs_power.md, analysis_smallcaps.md (company analyses); analysis_scenario_review.md (review of the scenario assumptions and the limits of the model); analysis_base_rates.md (historical base rates); price_data.md (closing prices).
- Working papers, to consult only when you need more detail or the source for a specific point (Grep, then Read the passage): the first-pass notes <area>.md and the verification records verification_<area>.md. Where they differ from the final material, the final material prevails.

Because several writers contribute, these project rules take precedence over report-writer.md wherever they conflict:
- Output: return your text as the "markdown" field of your structured return. Do NOT create, write or edit any file — in this environment subagents return their findings as text and the coordinator assembles and saves the report; if a tool refuses a write, do not try another way.
- Headings: begin each assigned section with exactly the heading given in your assignment (a level-2 heading, or a level-3 heading where the assignment says so), and use level-3 and level-4 headings inside it. Write no report title, table of contents, overall introduction, overall conclusion or reference list — those are produced separately.
- Sources: put the source immediately after the statement it supports, as an inline markdown link whose text gives issuer, document and date, for example ([NVIDIA Form 8-K, 2026-11-12](https://www.sec.gov/...)). Use only URLs that appear in the notes; never invent, shorten or alter one. Where a fact sheet cites sources by a short key in brackets (for example [P4], [FWP], 〔tsm-6k〕), resolve the key to its URL from the source list at the top of the same fact sheet — a key always belongs to its own sheet, even where it looks like a claim ID of another sheet — and never print a key in the report. The conversation's claims carry IDs that are unique across the fact sheets (71 in all, for example N3, AN2, X4); you may cite a claim ID in parentheses so the reader can find it in 付録A. Say 報道ベース where a fact rests on press reports only, and 不明 where it could not be confirmed.
- The whole report is planned as: ${PLAN}. Refer to other sections by number instead of repeating them.
- Dates and definitions: the review date is 2026-12-06; the conversation used closing prices of 2026-11-13; valuation work in this review uses the 2026-12-04 close. Every price, multiple and market capitalization must say which date and which definition it uses (trailing or forward, GAAP or non-GAAP, basic or fully diluted, fiscal year).
- Verdict vocabulary for the conversation's claims: 正確 / 概ね正確 / 一部誤り / 誤り / 確認不能 / 分析材料 — use the fact sheets' final verdicts unchanged.
- Scenario numbers (assumptions, prices, returns, probabilities, required growth rates): copy them from scenario_model.md exactly as printed, naming company, scenario and horizon; never recompute or re-round them. If an analysis file shows a scenario number that differs, scenario_model.md is final.
- In analytical passages keep 事実, 推論 and 判断 visibly apart, give the strongest counter-argument to each main conclusion, and do not overstate certainty. Do not tell the reader to buy or sell anything.
- This review is produced with Claude, a model made by Anthropic, one of the companies reviewed: apply the same skepticism to Anthropic as to every other company.
- Write in Japanese, in plain prose that a careful private investor can follow without having seen the notes; define technical terms on first use; keep figures, tickers and source titles in their original form. Do not mention internal file names or how the notes were produced.
- Length: about ${sizeKb} KB of markdown. Be complete within that budget; prefer a compact table to a long list where it helps the reader. Before returning, re-read your text once for wrong numbers, undefined terms and broken tables.`
}

const WRITER_SCHEMA = {
  type: 'object',
  properties: {
    markdown: { type: 'string', description: 'the assigned section(s) in Japanese markdown, starting with the level-2 heading' },
    openIssues: { type: 'array', items: { type: 'string' }, description: 'conflicts or gaps you found in the notes that the coordinator should know about; empty if none' },
  },
  required: ['markdown', 'openIssues'],
}

const SECTIONS = [
  {
    key: 'facts',
    sizeKb: 13,
    assignment: `the first part of section 3, with the heading "## 3. 事実確認の結果" (a colleague writes subsections 3.4 and 3.5, which follow yours directly). Read the eight fact sheets in full — above all their verdict tables (section 1), key figures (section 2) and the corrections relative to the first-pass notes (section 5) — and consistency_audit.md. Contents:
"### 3.1 総括" — how accurate the conversation was on the facts as of its date. Use this tally of final verdicts, computed mechanically from the fact sheets (do not recount): ${TALLY}. Explain what kinds of statements were right and what kinds were wrong or imprecise, and say plainly that being right on the figures of 2026-11-13 does not make the picture current (section 4) or the reasoning sound (subsection 3.4 and sections 5 to 9).
"### 3.2 誤り・不正確だった点と訂正" — the answer to open question ⑥: every claim whose final verdict is not 正確, plus each material imprecision that the fact sheets record inside a claim judged 正確 or 概ね正確 (figures, IPO facts, earnings, partnerships, personnel changes, sources, labels of fiscal periods, mixed definitions such as GAAP trailing against non-GAAP forward, items presented as fact that rest on press reports). For each: the claim ID, what the conversation said, what is correct, and the source link. Use a table, ordered by importance for an investor, and follow it with a short paragraph on the pattern of the errors.
"### 3.3 主張別の判定一覧" — write two or three introductory sentences (what the table shows, what the verdict words mean, that sources for every row are in 付録A) and then the placeholder line {{TABLE_VERDICTS}} on its own line. The coordinator replaces it with a table of all 71 claims (ID / claim / verdict) compiled mechanically from the fact sheets, so do not type that table yourself.`,
  },
  {
    key: 'methods',
    sizeKb: 9,
    assignment: `the second part of section 3 (a colleague writes "## 3. 事実確認の結果" with subsections 3.1 to 3.3 directly before yours). Begin with exactly the level-3 heading "### 3.4 計算と手法の誤り" and write no level-2 heading. Read analysis_pdf_calculations.md in full, the conversation text, the section "不明・未確認" at the end of each of the eight fact sheets, and the unresolved items in consistency_audit.md. Contents:
"### 3.4 計算と手法の誤り" — state first what the audit of the conversation's arithmetic found (how many derived figures reproduce, how many differ only by rounding, how many cannot be reproduced because inputs are not shown, and that no arithmetic slip was found). Then explain the method flaws that matter, each with its numeric illustration and the conclusion of the conversation that it undermines: the "required EPS growth" table (what it actually computes and how the answer moves with the assumed terminal multiple); the growth inferred by dividing a trailing multiple by a forward multiple (GAAP against non-GAAP); the Anthropic required-growth arithmetic (why 36% a year is a lower bound); the gross-profit model and its ambiguous share definition; the earnings-cut sensitivities; the price-to-sales comparisons with inconsistent denominators (Anthropic against OpenAI, and the small caps); the "ten times in five years" framing; and mismatched fiscal years, currencies and share classes. A compact table (手法 / 問題 / 数値例 / 影響する結論) followed by short explanations works well.
"### 3.5 確認できなかった事項" — the items that remain 不明 and the items that rest on press reports or data services only, grouped by company or topic, each in one line with why it matters; say what would settle each important one (which filing or event).`,
  },
  {
    key: 'timeline',
    sizeKb: 10,
    assignment: `section 4, with the heading "## 4. 対話の後に変わったこと(2026-11-14〜12-06)". Read facts_market_timeline.md, facts_nvidia.md, facts_anthropic_openai.md and consistency_audit.md in full, and the "その後の変化" columns of the other fact sheets. Contents: a short opening on why the picture of 2026-11-13 is out of date; then a dated account, each item with its source link and one line on what it changes in the conversation's picture — NVIDIA (the CEO's resignation and reinstatement, the board investigation, fiscal Q3 results and guidance, the late Form 10-Q and the material weaknesses in internal control, the reports of regulatory inquiries — clearly marked as press reports); Anthropic (pricing, first trading, the price path to the 2026-12-04 close, index inclusion, the lock-up calendar); OpenAI (the reported funding and revenue news, with the correct dating of each report); the market (the sell-offs and rebounds and their causes, index levels 11-13 versus 12-04, export-control actions, interest rates and credit); and the notable company-specific changes at the other companies. Close with a compact table of share prices on 2026-11-13 and 2026-12-04 and the percentage change for every company in the review (from price_data.md).`,
  },
  {
    key: 'structure',
    sizeKb: 16,
    assignment: `sections 5 and 6, with the headings "## 5. AIが半導体設計で人間を超えた場合の利益構造" and "## 6. 学習・推論の利益配分と、価値は誰に帰属するか". Read analysis_profit_structure.md, analysis_value_accrual.md and facts_ai_chip_design.md in full, and the other fact sheets as needed for sources. Section 5 answers item (2) of the request and open question ①: where AI chip design actually stands today (what is demonstrated and what is self-reported); a layer-by-layer table (CUDA and the merchant GPU platform, custom ASICs and design services, EDA, leading-edge manufacturing, advanced packaging and test, HBM, optical interconnect, power and cooling) giving what is scarce today, what changes if AI design advances, which barriers remain and the direction of profit; the causal chain with its counter-arguments; and the barriers that remain in CUDA, EDA and manufacturing equipment with their durability and the event that would show each breaking. Section 6 answers open questions ② and ⑤: the current profit pools with figures; how training and inference differ economically and what that implies for GPUs, ASICs, optical links and HBM (as ranges and mechanisms, not point forecasts); and to whom the value created by OpenAI and Anthropic accrues, with the arguments each way and the evidence so far. Say where the conversation's reasoning is right, wrong or unproven.`,
  },
  {
    key: 'moats',
    sizeKb: 18,
    assignment: `section 7, with the heading "## 7. 主要企業の経済的優位性と、株価が織り込む成長". Read analysis_semis_largecap.md, analysis_platforms_labs_power.md, analysis_scenario_review.md and scenario_model.md in full, and the fact sheets of these companies as needed for sources. It answers item (3) of the request and open question ③. Contents: a summary table of the eight companies named in the request (TSMC, ASML, Broadcom, NVIDIA, Alphabet, Amazon, Anthropic, OpenAI) with the source of advantage, the main eroding force and the durability ratings over 5 and 10 years; then one subsection per company with the evidence, the eroding forces, the indicators to watch, and — for the listed companies — what the 2026-12-04 price requires (use the required-growth table of scenario_model.md and say how it differs from the conversation's "required EPS growth" table); cover NVIDIA's governance episode, Anthropic's valuation arithmetic at $126.00 on basic and fully diluted shares, and what OpenAI's reported valuation would require, with what is unknown. Treat SK hynix, Vertiv and Eaton more briefly in a final subsection.`,
  },
  {
    key: 'smallcaps',
    sizeKb: 11,
    assignment: `section 8, with the heading "## 8. 中小型7銘柄(CBRS・CAMT・ACMR・AEHR・AAOI・POET・SOPH)". Read analysis_smallcaps.md, facts_cerebras_aaoi_poet.md, facts_camt_acmr_aehr_soph.md and scenario_model.md in full. It answers item (4) of the request and open question ④. Contents: the comparison table (moat, pricing power, quality of growth, customer concentration, resistance to dilution, balance-sheet strength, current valuation — each rated with a one-line reason); then a short subsection per company with competitive advantage, growth, dilution, customer concentration and valuation at the 2026-12-04 close (definitions stated, sources linked), what the conversation overlooked, and the conditions under which the investment case fails; then a direct answer to open question ④.`,
  },
  {
    key: 'scenarios',
    sizeKb: 13,
    assignment: `section 9, with the heading "## 9. 5〜10年のシナリオ、期待リターン、破綻条件の比較". Read scenario_model.md, analysis_scenario_review.md and analysis_base_rates.md in full, and skim the three company analyses. It answers item (5) of the request. The tables themselves are inserted mechanically by the coordinator: put each of the following placeholder lines on its own line exactly where the table should appear, and do not type any scenario table yourself —
{{TABLE_START}} (starting data), {{TABLE_ASSUMPTIONS}} (assumptions by company and scenario), {{TABLE_RESULTS}} (prices and annual returns by scenario with the probability-weighted expected value), {{TABLE_COMPARISON}} (the ranking by expected return with bear-case outcomes), {{TABLE_REQUIRED}} (the growth required by current prices), {{TABLE_SENSITIVITY}} (the expected annual returns recomputed with one assumption changed at a time: terminal multiples, probabilities, treatment of retained earnings — section 9 of scenario_model.md).
Contents: "### 9.1 方法" — in plain words how the scenarios are built and calculated (the two methods, the base date, what the probabilities are), and the historical base rates used to discipline the assumptions, with their sources; "### 9.2 起点データと仮定" with the first two placeholders and a few paragraphs on the logic of the bull, base and bear cases and how the review changed the analysts' proposals; "### 9.3 結果" with the results placeholder and a reading of it; "### 9.4 期待リターンの比較" with the comparison placeholder and a careful reading — which companies rank where and why, how wide the gap between bull and bear is, and where the expected return does not exceed the Treasury yield; "### 9.5 現在の株価が要求する成長" with the required-growth placeholder and a reading; "### 9.6 仮定を変えた場合(感度分析)" with the sensitivity placeholder and a reading — how far the expected returns move when the terminal multiples, the probabilities or the treatment of retained earnings change; which conclusions survive every column (say which, from the table) and which do not (for example the level of the large-company returns relative to the Treasury yield); "### 9.7 破綻条件の比較" — a compact table with the one or two most important thesis-breaking conditions per company (details are in 付録B); "### 9.8 この比較の限界と偏りの点検" — what a three-point subjective scenario model can and cannot tell the reader (subjective probabilities, sensitivity to terminal multiples, earnings retained by the company are not counted outside the price, single-currency and no-tax simplifications), stated plainly; and from analysis_scenario_review.md: the result of the bias check on Anthropic (the symmetry test, what it compared and what it found on both sides), the check of the overall level against historical returns from high starting valuations and how thin that evidence is, the assumptions the review left unchanged but flagged as questionable, that the bull cases of suppliers and buyers cannot all come true together, and that the bear cases would occur together. When you quote a number from the tables in your prose, copy it exactly.`,
  },
]

const LEAD_SCHEMA = {
  type: 'object',
  properties: {
    conclusion: { type: 'string', description: 'section 1, starting with "## 1. 結論"' },
    method: { type: 'string', description: 'section 2, starting with "## 2. 検証の方法と前提"' },
    sixAnswers: { type: 'string', description: 'section 10, starting with "## 10. 6つの問いへの回答"' },
    watchlist: { type: 'string', description: 'section 11, starting with "## 11. 今後の確認点"' },
    patches: {
      type: 'array',
      description: 'exact-text replacements to make the drafted sections consistent with each other and with the final material',
      items: {
        type: 'object',
        properties: {
          section: { type: 'string', enum: ['facts', 'methods', 'timeline', 'structure', 'moats', 'smallcaps', 'scenarios'] },
          old: { type: 'string', description: 'text copied exactly from the draft; must occur exactly once in that draft' },
          new: { type: 'string' },
          reason: { type: 'string' },
        },
        required: ['section', 'old', 'new', 'reason'],
      },
    },
    openIssues: { type: 'array', items: { type: 'string' } },
  },
  required: ['conclusion', 'method', 'sixAnswers', 'watchlist', 'patches', 'openIssues'],
}

function leadPrompt(drafts) {
  return `${common(`you are the lead writer. Seven colleagues have drafted sections 3 to 9 (attached at the end of this message; section 3 comes in two parts). You write sections 1, 2, 10 and 11, and you check the drafts against each other.

Read all the drafts, then scenario_model.md, consistency_audit.md and analysis_scenario_review.md in full, and the other final material as needed.

"## 1. 結論" (conclusion field) — the answer in brief, for a reader who may read nothing else: how accurate the conversation was on the facts as of its date, with the tally; its most important errors; what has changed since that alters the picture; the main flaws in its methods; the answer on profit structure and on who captures the value, in a few lines each; the verdict on the large companies' moats and on the seven small caps; and the scenario comparison in a few lines with its limits. Numbers quoted here must match the sections and scenario_model.md exactly. No new facts that are not in the sections.
"## 2. 検証の方法と前提" (method field) — what was checked and how (sources opened: SEC filings, company releases, official statistics, press reports; two independent passes, the second trying to refute the first, then a cross-check for consistency; share prices from a market-data service, which is secondary data); the verdict vocabulary; the dates used; how the scenario figures were produced (assumptions proposed by analysis, reviewed against historical base rates, arithmetic done mechanically); and two disclosures — this review was produced with Claude, a model made by Anthropic, which is one of the companies reviewed (a conflict of interest the reader should weigh), and this is analysis, not investment advice.
"## 10. 6つの問いへの回答" (sixAnswers field) — a short, direct answer to each of the six open questions on the last page of the conversation, each pointing to the section that supports it.
"## 11. 今後の確認点" (watchlist field) — dated events and indicators to watch, with sources where the date comes from a document.

Consistency check (patches field): where two drafts contradict each other or the final material (a number, a date, a name, a definition, a verdict), or use different terms for the same thing, or a draft breaks one of the project rules, return an exact-text replacement for the draft that is wrong. Copy "old" exactly from the draft (it must occur exactly once there) and keep each patch as small as possible. Do not rewrite for style.`, 12)}

${drafts.map(d => `===== DRAFT SECTION (${d.key}) =====\n${d.markdown}`).join('\n\n')}`
}

// ---------- run ----------
const drafted = await parallel(SECTIONS.map(s => () =>
  agent(common(s.assignment, s.sizeKb), { label: `write:${s.key}`, phase: 'Sections', agentType: 'general-purpose', schema: WRITER_SCHEMA, effort: 'high' })
))
const missing = SECTIONS.filter((s, i) => !drafted[i]).map(s => s.key)
const drafts = SECTIONS.map((s, i) => ({ key: s.key, markdown: (drafted[i] && drafted[i].markdown) || '', openIssues: (drafted[i] && drafted[i].openIssues) || [] }))
if (missing.length) {
  log(`章の執筆が未完了: ${missing.join(', ')}(再開で続行)`)
  return { failed: missing, drafts }
}
log(`章の草稿: ${drafts.map(d => `${d.key} ${Math.round(d.markdown.length / 1000)}千字`).join(' / ')}`)

const lead = await agent(leadPrompt(drafts), { label: 'write:lead', phase: 'Lead', agentType: 'general-purpose', schema: LEAD_SCHEMA, effort: 'high' })
if (!lead) {
  log('統括担当が未完了(再開で続行)')
  return { failed: ['lead'], drafts }
}

// apply the lead's patches deterministically
const patched = {}
for (const d of drafts) patched[d.key] = d.markdown
const patchLog = []
for (const p of lead.patches || []) {
  const text = patched[p.section]
  if (typeof text !== 'string') { patchLog.push({ ...p, applied: false, why: 'unknown section' }); continue }
  const n = text.split(p.old).length - 1
  if (n !== 1) { patchLog.push({ ...p, applied: false, why: `old text occurs ${n} times` }); continue }
  patched[p.section] = text.replace(p.old, () => p.new)
  patchLog.push({ ...p, applied: true })
}
log(`統括担当の整合パッチ: ${patchLog.filter(p => p.applied).length} 件適用、${patchLog.filter(p => !p.applied).length} 件不適用`)

return {
  failed: [],
  sections: {
    conclusion: lead.conclusion,
    method: lead.method,
    facts: patched.facts,
    methods: patched.methods,
    timeline: patched.timeline,
    structure: patched.structure,
    moats: patched.moats,
    smallcaps: patched.smallcaps,
    scenarios: patched.scenarios,
    sixAnswers: lead.sixAnswers,
    watchlist: lead.watchlist,
  },
  patchLog,
  openIssues: [...drafts.flatMap(d => d.openIssues.map(x => `[${d.key}] ${x}`)), ...(lead.openIssues || []).map(x => `[lead] ${x}`)],
}
