# AI主導の半導体設計・カスタムAIチップ(D1〜D9)検証ノート

(作業中の暫定版 — 2026-11-14 調査。随時更新)

## 検証サマリー表(暫定)

| ID | PDFの主張 | 判定 | 確認できた事実 | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|
| D1 | 2026年6月、OpenAIがBroadcomと開発したカスタムAIチップ「Jalapeño」を発表。設計の一部に自社AIモデルを使用、設計から製造準備まで9か月 | 概ね正確(暫定) | 2026-06-24発表。名称Jalapeño(初の"Intelligence Processor"、LLM推論用)。「OpenAI's own models helped speed up parts of the design process」。初期設計→テープアウトまで9か月。ファウンドリ/ノードは発表では非開示。2026年末までに初期展開予定 | https://openai.com/index/OpenAI-broadcom-jalapeno-inference-chip/ (403で本文未取得)/ https://the-decoder.com/openai-and-broadcom-unveil-jalapeno-a-custom-chip-built-for-llm-inference/ | 2026-06-24 | 一次(未開封)/二次(開封) |
| D2 | 2026年9月、GPT-OSS 120B の特定条件で NVIDIA GB200 比 最大約1.9倍の電力性能 | 概ね正確・日付は誤りの可能性(暫定) | OpenAIの結果公表は 2026-08-25(9月ではない可能性)。GPT-OSS 120B: 85,448 vs 44,960 mixed TPS/kW(約1.9x、対GB200)。パッケージTDP(700W vs 1,200W)で正規化、8K入力/1K出力の固定長単発、A0試作シリコン、自社計測 | https://openai.com/index/jalapeno-first-results/ (403で本文未取得)/ https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/ | 2026-08-25 | 一次(未開封)/二次(開封) |
| D3 | (調査中) | | | | | |
| D4 | (調査中) | | | | | |
| D5 | (調査中) | | | | | |

※ 以降の本文は順次追記。
