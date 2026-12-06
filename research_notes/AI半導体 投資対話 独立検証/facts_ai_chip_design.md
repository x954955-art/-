# ファクトシート: AI主導の半導体設計とカスタムAIチップ(D1〜D10)

作成: 2026-12-06。根拠: 第1次メモ(ai_chip_design.md)、独立再検証(verification_ai_chip_design.md)、本セッションで開封した出典。食い違う箇所は再検証を優先した。株価は price_data.md(Yahoo Finance chart API、2026-12-06 取得)の終値。直近の米国終値は 2026-12-04。
確度: 高 = 一次資料を本セッションで開封 / 中 = 二次資料を開封、または一次資料を別担当が開封 / 低 = 検索要約のみ・未開封。引用符内は原文(開封ツールの制約で 125 字以内の断片)。

## 1. 最終判定表

| ID | PDFの主張(要約) | 最終判定(11/13 時点) | 正しい事実(訂正反映済み) | その後の変化(〜12/6) | 出典URL(資料日付) | 一次・二次 | 確度 |
|---|---|---|---|---|---|---|---|
| D1 | 2026 年 6 月、OpenAI が Broadcom と開発したチップ「Jalapeño」を発表。設計・最適化の一部に自社 AI モデルを使用、設計から製造準備まで 9 か月 | 正確(会社発表の再述として) | 2026-06-24 発表。公式文言は「the use of OpenAI models to accelerate parts of the design and optimization process」「co-developed from initial design to manufacturing tape-out in just nine months」「designed for initial deployment by the end of 2026」。9 か月は会社発表値で、IEEE Spectrum によれば最初の RTL からテープアウトまで。構想から初回シリコンまでは 20 か月弱。ゲート以降の物理設計は Broadcom。ファウンドリとノードは公式に非開示(3nm は二次情報) | 12/2: OpenAI が SB Energy のデータセンターに約 300MW を置く協議(The Information 発、Reuters は未確認、条件未確定)。量産配備開始の公式発表は見当たらず。Broadcom 決算は 12/9 引け後 | https://openai.com/index/OpenAI-broadcom-jalapeno-inference-chip/ (2026-06-24) ; https://spectrum.ieee.org/llms-for-chip-design (2026-09-14) ; https://www.thestandard.com.hk/innovation/article/350204/OpenAI-eyes-SB-Energy-data-center-for-Jalapeno-AI-chips-The-Information-reports (2026-12-02) | 一次+二次 | 高(その後の変化は中) |
| D2 | 2026 年 9 月、「GPT-OSS 120B」の特定条件で NVIDIA GB200 比 最大約 1.9 倍の電力性能と OpenAI が発表 | 一部誤り(数値と条件は正確、公表は 9 月ではなく 2026-08-25) | GPT-OSS 120B: 85,448 対 44,960 mixed TPS/kW(≈1.9×、対 GB200)。条件は InferenceX、名目 8k/1k トークン、各チップの公表定格電力で正規化(Jalapeño 700W、GB200 1,200W、GB300 1,400W)。「we tested it on InferenceX」= OpenAI の自社計測。対 GB300 は 1.7×(DeepSeek R1)、1.5×(Kimi K2.5)。Vera Rubin との比較はない | 新しいベンチマーク開示なし。公式ページに追記・訂正なし | https://openai.com/index/jalapeno-first-results/ (2026-08-25) | 一次(独立検証なし) | 高 |
| D3 | AlphaChip はブロック配置を最適化、人間が数週間かける作業を数時間で実施、TPU 設計に使用 | 概ね正確(再現性論争は未決着) | 公式:「generates superhuman or comparable chip layouts in hours, rather than taking weeks or months of human effort」。直近 3 世代の TPU(v5e、v5p、Trillium)、Axion、MediaTek で利用。対象はマクロ配置という一工程。批判論文は 2026-03-10 に v3 へ改訂され「still-missing confirmations (e.g., of CT's scalability and pre-training methodology)」と記載。Google 側は 2024-11-15 に反論 | 新展開は見当たらず | https://deepmind.google/discover/blog/how-alphachip-transformed-computer-chip-design (2024-09-26) ; https://arxiv.org/abs/2302.11014 (v3 2026-03-10) ; https://arxiv.org/abs/2411.10053 (2024-11-15) | 一次 | 高 |
| D4 | 2026 年 8 月、Anthropic が自社チップ設計チームを設置すると報道 | 正確 | 2026-08-05、Business Insider への声明と求人(年俸 $320,000〜$485,000)で Anthropic が社内シリコンチームの組成を認めた。「multi-chip approach」を続け、AWS・Google・Nvidia・AMD が中核。前段: Reuters 2026-04-09(検討段階、専任チームなし)、The Information 2026-07-02(Samsung と製造協議)。製造先・ノード・時期は未公表。公式リリースはない | 11/3(11/13 より前): The Information が「約 15 人のチームが Claude を設計に利用」と報道。11/14 以降の公式発表なし | https://www.unite.ai/anthropic-confirms-it-is-building-an-in-house-silicon-team-for-claude/ (2026-08-05) ; https://thenextweb.com/news/anthropic-in-house-chip-team-custom-silicon-claude (2026-08-05) ; https://finance.yahoo.com/sectors/technology/articles/exclusive-anthropic-weighs-building-own-230013504.html (2026-04-09) | 二次(2 媒体以上。BI 原文は未開封) | 中 |
| D5 | Anthropic は Amazon の Trainium と Google/Broadcom の TPU を使用 | 正確(NVIDIA の GPU も使用。AMD は 2026-08-05 の声明で中核の供給者として言及) | 公式:「We train and run Claude on a range of AI hardware—AWS Trainium, Google TPUs, and NVIDIA GPUs」。Amazon(2026-04-20): 最大 5GW、10 年で $100B 超、Trainium2〜4、Trainium2 を 100 万個超使用、2026 年末までに 1GW 弱(「nearly 1GW」)。Google/Broadcom(2026-04-06): 複数 GW、2027 年から。Broadcom 8-K: 約 3.5GW、Anthropic の「continued commercial success」が条件、金額記載なし | 11/18 公開価格 $83、11/19 Nasdaq 上場(ANT)、11/20 同時私募完了。私募(Class N、合計 $26.0B)は Google 約 $10.0B、NVIDIA 約 $10.0B、AMD 約 $2.5B、Broadcom・Micron・Microsoft 各約 $1.0B、TSMC Partners 約 $0.5B。re:Invent: Trainium4 は 2027 年下期。新たな GW 契約の発表なし | https://www.anthropic.com/news/google-broadcom-partnership-compute (2026-04-06) ; https://www.anthropic.com/news/anthropic-amazon-compute (2026-04-20) ; https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm (2026-04-06) ; https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm (2026-11-17) | 一次 | 高($83 は本分野では二次だが、価格決定 FWP https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm 2026-11-18 で一次確認済み: facts_anthropic_openai.md) |
| D6 | (分析材料)AI 主導チップ設計の現状と参入障壁 | 分析材料 | EDA 3 社がエージェント製品を出したが、効果の数値はベンダーと顧客の申告のみ。判断は既存の検証ツールで確認し、人間が承認する。エージェントが仕様から GDSII まで作った CPU(Verkor)は学術用 PDK で実シリコンなし。チップ設計ベンチマークの最高点は 16.6% | Synopsys 決算 12/8 引け後。新製品発表は見当たらず | https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers (2026-09-30) ; https://arxiv.org/abs/2603.08716 (2026-02-06) | 二次+論文 | 中 |
| D7 | (分析材料)カスタム ASIC 対 GPU | 分析材料 | TrendForce: 2027 年の ASIC 出荷は北米 4 大 CSP で +85%、中国 4 大で +66% 超、GPU アクセラレータは約 +30%。AI サーバー出荷台数に占める ASIC 搭載機は 2026 年 27.8%(のち約 27%)、2030 年 40% 近く。JPMorgan(個数基準)は 2026 年 約 41%、2027 年 54%、2028 年 55%。金額基準の比率は未確認 | 12/4: TrendForce が 2027 年 AI サーバー出荷成長率を 36% → 約 30% に下方修正、2028 年は約 10% | https://www.trendforce.com/presscenter/news/20261204-13338.html (2026-12-04) ; https://www.trendforce.com/presscenter/news/20260318-12976.html (2026-03-18) | 推計(調査会社の原リリース) | 高(JPMorgan は低) |
| D8 | (分析材料)物理的ボトルネックと利益の所在 | 分析材料 | CoWoS: 2026 年 月 13 万枚超 → 2027 年 目標 月 20 万枚(台湾紙)、最大 20% の値上げを検討との報道。HBM 売上シェア 2Q26: SK hynix 50%、Samsung 33%、Micron 18%(Counterpoint)。CPO/NPO は 2028 年に 6,290 万個(TrendForce)。電力遅延の数値は未確認 | 12/4: TrendForce がデータセンター建設の遅延リスク(2028 年から、早ければ 2027 年下期)と部材の不揃いを指摘 | https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/ (2026-10-27) ; https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share (2026-09-02) | 二次・推計 | 中 |
| D9 | (分析材料)CUDA の乗り換えコスト | 分析材料 | エージェントによる GPU → TPU 移植: 10 件中 8 件が目標達成、ただし実行 70 回中 53 回(76%)が失敗し、うち 26 回(49%)はエラーを出さない。XStack では最良の Claude Opus 5 で合格率 75%、「remains unreliable」。ROCm は 10.2.0(2026-11-18)まで更新 | 11/18 ROCm 10.2.0 公開 | https://arxiv.org/abs/2610.34422 (v2 2026-10-29) ; https://arxiv.org/abs/2611.08472 (2026-11-05) ; https://rocm.docs.amd.com/en/latest/about/release-notes.html (2026-11-18) | 論文・公式文書 | 高 |
| D10 | (分析材料)11/14〜12/6 の動き | 分析材料 | 11/18 ROCm 10.2.0、11/18〜20 Anthropic の条件決定・上場・私募完了、11/30〜12/4 re:Invent(Trainium3SR、Trainium4 は 2027 年下期)、12/1 Marvell 決算、12/2 Jalapeño 300MW 協議の報道、12/4 TrendForce 下方修正。新規テープアウト・新ベンチマーク・EDA 新製品は見当たらず(不存在の証明ではない) | — | https://www.trendforce.com/presscenter/news/20261204-13338.html (2026-12-04) ; https://www.anthropic.com/news (2026-12-06 閲覧) ; https://news.lavx.hu/article/amazon-unveils-trainium3sr-trainium4-and-expanded-graviton5-lineup-at-re-invent-2026 (2026-12-05) | 一次+二次 | 中 |

## 2. レポートで引用する主要数値

Jalapeño(OpenAI)
- 発表 2026-06-24、初回結果 2026-08-25。定格 700W、実測の持続電力は 550W 以下(テストした処理)。出典: https://openai.com/index/jalapeno-first-results/ (2026-08-25、会社発表)
- 電力性能(ピーク時 mixed TPS/kW、定格電力で正規化、OpenAI 自社計測): GPT-OSS 120B 85,448 対 GB200 44,960 = 1.90 倍。DeepSeek R1 670B 19,641 対 GB300 11,781 = 1.67 倍。Kimi K2.5 1T 18,195 対 11,862 = 1.53 倍。式: 各社の値の比。出典: 同上
- 当方試算(公表値ではない): チップ 1 個当たりに戻すと 85,448×0.7kW = 59,814 対 44,960×1.2kW = 53,952 で約 1.11 倍。1.9 倍の大半は定格電力の差(1,200W/700W = 1.71 倍)による。
- 開発期間: 最初の RTL からテープアウトまで約 9 か月、構想から初回シリコンまで 20 か月弱、初回シリコンは 2026 年 5 月、チームは平均 100 人未満(Broadcom 除く)。AI の定量効果は行列乗算ユニットの面積 10% 減(Hot Chips)、一例でダイ面積 13% 超。出典: https://spectrum.ieee.org/llms-for-chip-design (2026-09-14、二次) ; https://thenextweb.com/news/openai-jalapeno-chip-richard-ho-ai-design (2026-10-05、二次)
- 配備見通し(Broadcom CEO、FY2026 Q3 説明会の書き起こし): 2027 年に 1.3GW、2028 年に Jalapeño と後継世代で 5GW 超。出典: https://www.webull.com/news/15511095937917952 (2026-09-02、二次)

Anthropic
- Amazon: 最大 5GW、10 年で $100B 超(単純平均 $10B/年、式: 100/10)、Amazon の出資は今回 $5B+将来最大 $20B(既存 $8B、合計最大 $33B)。出典: https://www.anthropic.com/news/anthropic-amazon-compute (2026-04-20)
- Google/Broadcom: 2027 年から Broadcom 経由で約 3.5GW(複数 GW の一部)。出典: https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm (2026-04-06、Item 8.01)
- ランレート売上 $30B 超(2026-04-06 時点)、2025 年末は約 $9B(3.3 倍、式: 30/9)。出典: https://www.anthropic.com/news/google-broadcom-partnership-compute (2026-04-06)
- 社内チップチーム 約 15 人(2026-11-03 報道)。OpenAI のチーム(約 100 人弱)の 15% 程度(式: 15/100)。出典: https://dealroom.co/news/169588-anthropic-tells-ipo-investors-its-15-person-chip-team-designs-custom-sil/ (2026-11-03、二次)
- 上場時の同時私募: Class N 普通株 合計 $26.0B(Google 10.0+NVIDIA 10.0+AMD 2.5+Broadcom 1.0+Micron 1.0+Microsoft 1.0+TSMC 0.5 = 26.0)。$74.00 前提の概算。出典: https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm (2026-11-17)
- ANT 終値 $126.00(2026-12-04)。公開価格 $83(価格決定 FWP 2026-11-18=一次、facts_anthropic_openai.md)比 +51.8%(式: 126.00/83−1)、初日終値 $97.17(11/19)比 +29.7%。出典: price_data.md
- 計算資源の契約総額 約 $900.9B(うち約 $451.6B が 2030 年末まで)は別ノートが 11/17 付目論見書で確認した値で、本分野の再検証では未確認(第 6 節)。

需要見通しと ASIC
- TrendForce(2026-12-04): 2027 年 AI サーバー出荷成長率 36% → 約 30%、2028 年 約 10%。上位 9 社の設備投資は 2027 年 約 $1.46 兆(前年比 約 +55%)、2028 年 約 $1.67 兆(+14.4%、式: 1.67/1.46−1)。出典: https://www.trendforce.com/presscenter/news/20261204-13338.html
- ASIC 出荷の伸び(2027 年): 北米 4 大 CSP +85%、中国 4 大 +66% 超、GPU アクセラレータ 約 +30%。出典: 同上
- Broadcom の AI 売上見通し(会計年度、11 月初め締め): FY2026 $58B、FY2027 約 $115B(+98%)、FY2028 約 $230B(+100%)。XPU 顧客 6 社。出典: https://www.webull.com/news/15511095937917952 (2026-09-02、書き起こし)
- Marvell(FY2027 Q3 = 2026 年 8〜10 月期): 売上 $3.155B(前年比 +52%)。カスタム事業は FY2027 に 20% 超の成長、FY2028 に倍増超、FY2029 に 3 倍超で $12B 超。出典: https://www.investing.com/news/transcripts/earnings-call-transcript-marvell-beats-q3-2026-estimates-but-shares-fall-after-hours-93CH-5059943 (2026-12-01、書き起こし)

株価(終値、2026-11-13 → 2026-12-04、式: 12/4 終値 ÷ 11/13 終値 − 1。出典: price_data.md)
- AVGO $347.01 → $317.18(−8.6%)、NVDA $162.85 → $138.81(−14.8%)、AMD $534.06 → $451.14(−15.5%)、SNPS $455.20 → $406.45(−10.7%)、CDNS $323.01 → $292.62(−9.4%)、MSFT $523.88 → $450.00(−14.1%)、GOOGL $295.77 → $285.39(−3.5%)、AMZN $266.66 → $254.52(−4.6%)。
- 時価総額と PER はこの分野では算出していない(株式数と EPS を取得していない)。

## 3. シナリオ分析の起点データ(業界・市場レベル)

1. AI サーバー出荷の伸びは鈍化方向: 2027 年 約 +30%(従来 +36%)、2028 年 約 +10%。https://www.trendforce.com/presscenter/news/20261204-13338.html (2026-12-04、推計)
2. 上位 9 社の設備投資: 2027 年 約 $1.46 兆、2028 年 約 $1.67 兆。伸び率は +55% から +14% へ低下。出典: 同上
3. ASIC は GPU より速く伸びる: 2027 年の出荷は北米 4 大 CSP で +85%、GPU は約 +30%。首位 Google、2 位 AWS。出典: 同上
4. AI サーバー出荷台数に占める ASIC 搭載機: 2026 年 27.8%(4 月に約 27% へ修正)、2030 年 40% 近く。台数基準で、金額基準ではない。https://www.trendforce.com/presscenter/news/20260318-12976.html (2026-03-18) ; https://udn.com/news/story/7240/9443477 (2026-04-15)
5. アクセラレータ個数に占める ASIC/XPU(JPMorgan 2026 年秋): 2026 年 約 41%、2027 年 54%、2028 年 55%。原レポート未確認、検索要約のみ。https://wallstreetcn.com/articles/3782070
6. 自社チップの日程: MTIA 450 は 2027 年初、MTIA 500 は 2027 年(Meta)。Maia 300 は 2027 年から複数 GW、TSMC N2P、950W(Microsoft)。Trainium4 は 2027 年下期でテープアウト前(AWS)。Jalapeño は 2027 年 1.3GW。https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/ (2026-03-11) ; https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/ (2026-10-12) ; https://www.investing.com/news/transcripts/aws-at-reinvent-2026-betting-on-the-agentic-cloud-93CH-5059875 (2026-12-01)
7. 設計サービスへの集中: Broadcom の XPU 顧客は 6 社、AI 売上は FY2026 $58B → FY2028 約 $230B の見通し。Anthropic は 2027 年に最大の XPU 顧客になる見込み。https://www.webull.com/news/15511095937917952 (2026-09-02)
8. 先端パッケージ: CoWoS は 2026 年 月 13 万枚超 → 2027 年 目標 月 20 万枚(+54%)。Goldman Sachs 推計は 2026 年 127.5 万枚、2027 年 273 万枚(+114%)、2028 年 348 万枚(+27%)。最大 20% の値上げ検討、ウエハー価格は 2027 年 1 月から 3〜6% 上げとの報道(会社の確認なし)。https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/ (2026-10-27)
9. HBM 売上シェア(Counterpoint): 2Q25 SK hynix 64%・Samsung 15%・Micron 21% → 2Q26 50%・33%・18%。カスタムチップも HBM4 を使う(Maia 300 は 8 スタック)。https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share (2026-09-02)
10. 光接続: CPO/NPO 光エンジンは 2028 年に 6,290 万個(2027 年の約 18 倍)、2027 年は「validation year」。https://cryptobriefing.com/trendforce-cpo-npo-optical-engines-2028/ (2026-12-04、TrendForce 予測の二次報道)
11. AI による設計の到達点: 最先端の実例(Jalapeño)でも AI はフロントエンド中心、物理設計は Broadcom、サインオフは標準ツール。責任者は「Well, I still don't 100% trust them」。https://thenextweb.com/news/openai-jalapeno-chip-richard-ho-ai-design (2026-10-05)
12. エージェント単独の設計: 219 語の仕様から 12 時間で RISC-V CPU を GDSII まで生成(1.48GHz、ASAP7、実シリコンなし)。チップ設計ベンチマークの最高点は 16.6%。https://arxiv.org/abs/2603.08716 (2026-02-06) ; https://dealroom.co/news/169588-anthropic-tells-ipo-investors-its-15-person-chip-team-designs-custom-sil/ (2026-11-03)
13. 移植の信頼性: エージェント移植は 10 件中 8 件成功、ただし実行の 76% が失敗し、その 49% は無言の失敗。最良モデルの合格率 75%。https://arxiv.org/abs/2610.34422 (2026-10-29) ; https://arxiv.org/abs/2611.08472 (2026-11-05)
14. 先端チップの設計費の目安: Reuters は「roughly half a billion dollars」と報道(業界関係者)。https://finance.yahoo.com/sectors/technology/articles/exclusive-anthropic-weighs-building-own-230013504.html (2026-04-09)
15. 需要の集中: Anthropic 1 社で Amazon 最大 5GW と Broadcom 経由 約 3.5GW、OpenAI は Jalapeño で 2028 年 5GW 超の見通し。https://www.anthropic.com/news/anthropic-amazon-compute (2026-04-20) ; https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm (2026-04-06)

## 4. 分析材料

競争優位とその限界
- Broadcom の優位は物理設計、ネットワーク(Tomahawk)、ファウンドリとの関係。Jalapeño の 9 か月は Broadcom の基盤に依存し、AI だけで新規参入者が同じ速度を出せる証拠はない。https://spectrum.ieee.org/llms-for-chip-design (2026-09-14)
- NVIDIA への対抗指標は自社申告が中心: Jalapeño 1.9 倍(定格電力基準、1 世代前の GB200 比)、Maia 300「40% more tokens per megawatt」(見込み)。第三者測定は確認できず。https://openai.com/index/jalapeno-first-results/ (2026-08-25) ; https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/ (2026-10-12)
- 新しい自社チップは推論向けが中心(Maia 300 は「inference-first architecture」、Trainium3SR はデコード専用)。https://news.lavx.hu/article/amazon-unveils-trainium3sr-trainium4-and-expanded-graviton5-lineup-at-re-invent-2026 (2026-12-05)
- EDA 企業: エージェントの効果は「up to」付きのベンダー申告で、Synopsys 自身が「human engineers will and must always be in the loop」。検証は Xcelium、Jasper、Questa、Calibre、Fusion Compiler など既存ツールに残る。https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers (2026-09-30)
- CUDA: 最大手の AI 企業は TPU・Trainium・自社チップを実運用しており、推論の乗り換えは進んだ。残る障壁は移植結果の検証(無言の失敗 49%)。https://arxiv.org/abs/2610.34422 (2026-10-29)
- AlphaChip: 効果は配置という一工程で、優位性の再現性は 2026 年 3 月時点でも学術的に争われている。https://arxiv.org/abs/2302.11014 (2026-03-10)

顧客・供給者の集中
- Broadcom の AI 売上は XPU 顧客 6 社に依存し、Anthropic が 2027 年に最大顧客となる見込み。Anthropic の利用は自社の「continued commercial success」が条件(8-K)。https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm (2026-04-06)
- Meta の MTIA、OpenAI の Jalapeño、Google の TPU はいずれも Broadcom が関与し、供給側の集中が進む。https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/ (2026-03-11)
- HBM は 3 社寡占で、首位のシェアは 1 年で 64% → 50% に低下。https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share (2026-09-02)

資金の循環・希薄化・財務
- Anthropic の供給者 6 社(Google、NVIDIA、AMD、Broadcom、Micron、TSMC)と Microsoft が上場時に合計 $26.0B の Class N 株を取得。売り手が買い手の株主になる構造。https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm (2026-11-17)
- Amazon は Anthropic に最大 $33B を出資(既存 $8B+$5B+最大 $20B)し、Anthropic は AWS に 10 年で $100B 超を支出。https://www.anthropic.com/news/anthropic-amazon-compute (2026-04-20)
- Jalapeño の配備先候補 SB Energy は数十億ドルの借入を協議中で、金利は「in the high teens」と報道(未確認)。https://www.thestandard.com.hk/innovation/article/350204/OpenAI-eyes-SB-Energy-data-center-for-Jalapeno-AI-chips-The-Information-reports (2026-12-02)

規制・ガバナンス上のリスク
- 米 BIS の新規則(第三国経由の積み替えと計算資源リースの制限)、中間選挙後の不確実性、州レベルの AI データセンター規制強化の可能性が、TrendForce の下方修正理由。https://www.trendforce.com/presscenter/news/20261204-13338.html (2026-12-04)
- 上流の GPU・CPU・基板不足による部材の不揃い、次世代 NVIDIA・AMD 機と一部 ASIC の立ち上げ遅延リスク。出典: 同上

今後の日付つきイベント
- 2026-12-08 引け後: Synopsys 4Q・通期決算。https://www.morningstar.com/news/pr-newswire/20261105sf90474/synopsys-announces-earnings-release-date-for-fourth-quarter-and-fiscal-year-2026 (2026-11-05、検索要約)
- 2026-12-09 引け後: Broadcom 4Q・通期決算(Jalapeño 出荷と FY2027 見通しの更新)。https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026 (2026-11-09、検索要約。ページは 403)
- 2026 年末: Jalapeño の初期配備期限(会社目標)、Synopsys AgentEngineer の一般提供予定、Anthropic の Trainium 1GW 弱。
- 2027 年: 1 月 TSMC 値上げ(報道)、年初 MTIA 450、Maia 300、Anthropic の TPU 約 3.5GW 開始、Jalapeño 1.3GW、下期 Trainium4。

## 5. 第1次メモからの訂正点

1. D7: 「TrendForce の ASIC 比率 2025 年 20.9%」は、メモの出典(Tom's Hardware 2026-05-21)にも TrendForce の 2026-03-18 リリースにもなく、未確認として外した。2026 年 27.8%(のち約 27%)と 2030 年 40% 近くは確認。
2. D5: 同時私募の内訳に NVIDIA 約 $10.0B(Google と同額)、AMD 約 $2.5B、Micron 約 $1.0B、TSMC Partners 約 $0.5B を追加(FWP 2026-11-17)。
3. D5: 「Claude を AWS AI Factories で提供」はメモの出典(Investing.com)の読めた範囲に記載がなく、GeekWire などの検索要約だけが根拠(確度 低)。https://www.geekwire.com/2026/aws-brings-claude-on-premises-racing-microsoft-and-google-for-customers-that-cant-use-the-cloud/
4. D5: 「年末までに約 1GW」→「1GW 弱(nearly 1GW)」。
5. D4: 「初報は The Information」「Clive Chan 氏の採用」の出典は Unite.AI ではなく TNW(2026-07-02)。https://thenextweb.com/news/anthropic-samsung-custom-ai-chip-talks
6. D1: 公式ページは配備パートナーとして Microsoft に言及(Broadcom CEO の発言)。Broadcom の「2028 年 5GW 超」は後継世代を含む。
7. D6: Cadence「40 倍超」は測定方法が不明、Synopsys「50 倍」は自社の非エージェント型フローとの比較と明記。
8. D7: Marvell の 8〜10 月期は FY2027 Q3(転載記事の題名「Q3 2026」は誤表記)。
9. 追加した試算: Jalapeño の 1.9 倍はチップ 1 個当たりでは約 1.11 倍(第 2 節)。
判定そのもの(D1 正確、D2 一部誤り、D3 概ね正確、D4 正確、D5 正確)は変更なし。

## 6. 不明・未確認

未解決
- Samsung 協議の初報時期: TNW と TechCrunch(ともに 2026-07-02)は 7 月初。検索要約に「6 月初」とする二次情報が 1 件ある。7 月初を採用するが、The Information 原文は未開封。
- (解決済み、整合性監査 2026-12-06)Broadcom とのリース額: 約 $125.2B(利息除く)は Broadcom 2026 Lease Arrangement 単体、約 $161.2B(利息除く)はそれを含む Broadcom・金融事業体との 5 年マスター機器リース全体で、対象範囲が違う(差 28.8%)。両方の数字が 424B4(2026-11-19 提出)にある。根拠: https://www.sec.gov/Archives/edgar/data/2130357/000162828026072952/anthropicpbc-fwpukmaterials.htm (FWP、2026-11-12 提出、7.7 項)と EDGAR 全文検索。
- Anthropic の Broadcom 経由の計算資源: 8-K(2026-04-06)は 2027 年から約 3.5GW、Broadcom の FY2026 Q3 説明会の書き起こし(2026-09-02、二次)は「another 5 gigawatts of TPU version 8i in 2027」。両者の関係は未解決(facts_tsmc_asml_broadcom_skhynix.md にも同じ未解決を記載)。

確認できなかったもの
- Jalapeño のファウンドリ・ノード(公式非開示。3nm、N3P は二次・有料情報)、2026 年末の初期配備の実績、1.9× の第三者測定。
- 配備先の名称「Freebird」とミラム郡 1.2GW は Wisevoter(DCD を引用)のみ。Reuters 配信記事には拠点名がない。
- Anthropic の契約総額 $900.9B と $451.6B(本セッションでは FWP の冒頭 10 万字のみ読了)。
- TrendForce の 2025 年 ASIC 比率、金額基準の ASIC 比率。
- 電力制約の数値(ERCOT 474GW、計画容量の 30〜50% 遅延)、Bernstein の 3Q26 HBM 推計、AlphaChip の配線長改善率(3.2%、6.2%)。
- Synopsys の会社予想数値、IBS の設計費推計($725M など)、MediaTek の ASIC 売上見通し、Counterpoint のカスタムチップ予測(1,500 万個、Broadcom 60%)。

二次情報のみに依存する点
- Anthropic のチップチーム(Business Insider、The Information の原文は有料で未開封。Anthropic の公式リリースなし)。
- Jalapeño の設計の内訳(IEEE Spectrum、The Next Web、VentureBeat)、Broadcom と Marvell の説明会発言(自動書き起こし)。
- CoWoS の能力と値上げ(台湾紙と証券会社推計の引用)、CPO/NPO 予測(二次報道)、JPMorgan の比率(検索要約)。
- Synopsys と Broadcom の決算日(会社発表の検索要約)。公開価格 $83 と 11/19 上場は、本分野では報道の検索要約のみ(Anthropic 公式一覧では題名と日付のみ確認)だが、facts_anthropic_openai.md が価格決定 FWP と 8-K(一次)で確認済み。
