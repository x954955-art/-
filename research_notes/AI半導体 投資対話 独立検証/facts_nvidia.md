# NVIDIA ファクトシート(訂正反映済み・確定版)

- 作成日 2026-12-06(日)。直近の米国終値は 2026-12-04(金)。対象: ChatGPT 投資対話(2026-11-14)の NVIDIA 関連の主張 N1〜N9。
- 元資料: nvidia.md(第1次メモ)と verification_nvidia.md(独立再検証)。食い違いは再検証を優先。本セッションで開いた資料は「★」。株価は price_data.md(Yahoo Finance chart API、2026-12-06 取得、二次)の終値。
- 会計年度: FY27 = 2027-01-31 終了年度。Q2 FY27 = 2026-07-26 終了、Q3 FY27 = 2026-10-25 終了、Q4 FY27 は14週。
- non-GAAP は Q1 FY27 から株式報酬費用を除外しない定義に変更(過去分も遡及修正)[P1]。
- 出典は下のキーで示す(キー → URL・資料日付・一次/二次)。

## 出典一覧

| キー | 資料(日付) | URL | 種別 |
|---|---|---|---|
| P1 | NVIDIA Q2 FY27 決算リリース(2026-08-26) | https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027 | 一次 |
| P2 | NVIDIA Q1 FY27 決算リリース(2026-05-20) | https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2027 | 一次 |
| P3★ | NVIDIA Q3 FY27 決算リリース、8-K Ex.99.1(2026-11-17) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm | 一次 |
| P4★ | NVIDIA Q3 FY27 CFO commentary、Ex.99.2(2026-11-17) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm | 一次 |
| P5★ | NVIDIA Supplemental Financial Information、Ex.99.3(2026-11-17) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/supplementalfinancialinfor.htm | 一次 |
| P6★ | NVIDIA Form 10-Q Q2 FY27(2026-08-26 提出) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm | 一次 |
| G1 | NVIDIA 取締役会声明(2026-11-08) | https://investor.nvidia.com/news/press-release-details/2026/Statement-from-NVIDIA-Board-of-Directors/default.aspx | 一次 |
| G2 | NVIDIA Form 8-K(Date of Report 2026-11-11、受理 11-12) | https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm | 一次 |
| G3 | NVIDIA Form 8-K Ex.99.1「NVIDIA Announces CEO Transition」(2026-11-12) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm | 一次 |
| G4 | NVIDIA Form 8-K(Date of Report 2026-11-22、受理 11-23) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm | 一次 |
| G5 | NVIDIA Form 8-K Ex.99.1 復職リリース(2026-11-23) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm | 一次 |
| G6 | NVIDIA Form NT 10-Q(12b-25、2026-12-04) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm | 一次 |
| G7★ | NVIDIA Form NT 10-Q の EDGAR 提出インデックス(2026-12-04) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/0001045810-26-000095-index.htm | 一次 |
| G8 | SEC EDGAR NVIDIA の提出書類一覧(2026-12-06 取得) | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=1045810&type=&dateb=&owner=exclude&count=40 | 一次 |
| M1★ | stockanalysis.com NVIDIA statistics(2026-12-06 取得、S&P Global 系) | https://stockanalysis.com/stocks/nvda/statistics/ | 二次 |
| M2★ | stockanalysis.com NVIDIA forecast(2026-12-04 更新) | https://stockanalysis.com/stocks/nvda/forecast/ | 二次 |
| M3★ | stockanalysis.com NVIDIA 財務諸表(2026-11-17 更新) | https://stockanalysis.com/stocks/nvda/financials/ (/income-statement/、/balance-sheet/、/cash-flow-statement/) | 二次 |
| M4★ | stockanalysis.com NVIDIA 配当履歴(2026-12-02 更新) | https://stockanalysis.com/stocks/nvda/dividend/ | 二次 |
| M5 | Yahoo Finance NVIDIA アナリスト予想(2026-12-06 取得) | https://finance.yahoo.com/quote/NVDA/analysis/ | 二次 |
| R1 | CNBC NVIDIA 決算記事(2026-11-17、11-18 更新) | https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html | 二次 |
| R2 | CNBC NVIDIA 7週連続安(2026-11-20) | https://www.cnbc.com/2026/11/20/nvidias-7-week-losing-streak-is-longest-since-2008-financial-crisis.html | 二次 |
| R3 | CNBC NVIDIA の投資 $99B(2026-09-04) | https://www.cnbc.com/2026/09/04/nvidia-ai-investments-99-billion.html | 二次 |
| R4 | CBS News 調査報道(2026-11-09 更新) | https://www.cbsnews.com/news/nvidia-jensen-huang-investigation-china-intelligence/ | 二次 |
| R5 | CBS News 時系列(2026-11-23 更新) | https://www.cbsnews.com/news/jensen-huang-nvidia-resignation-scandal-timeline/ | 二次 |
| R6 | Singju Post 電話会議書き起こし(Q3 FY27、第三者作成) | https://singjupost.com/nvidia-q3-fy27-earnings-call-transcript/ | 二次 |
| R7 | Wikipedia「Jensen Huang scandal」(一部のみ読了) | https://en.wikipedia.org/wiki/Jensen_Huang_scandal | 三次 |
| R8 | FourWeekMBA 持株記事(2026-11-12) | https://fourweekmba.com/ai-nvidia-ex-ceos-stake-is-126b-plan-bars-faster-vesting/ | 二次 |
| R9★ | Stocks Down Under(2026-12-04、14:37 ET 時点の記述) | https://stocksdownunder.com/nvidia-stock-falling-today-sec-filing-delay/ | 二次 |
| R10 | Yahoo Finance / GuruFocus(2026-12-03) | https://finance.yahoo.com/markets/stocks/articles/why-nvidia-stock-falling-today-153254413.html | 二次 |
| R11 | Yahoo Finance(2026-11-05) | https://finance.yahoo.com/markets/stocks/articles/nvidia-sinks-9-midterm-data-180809681.html | 二次 |
| T1 | NVIDIA NVLink Fusion 発表リリース(2025-05-18) | https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem | 一次 |
| T2 | NVIDIA Developer Blog(2025-05-18、「Dec. 8」更新) | https://developer.nvidia.com/blog/integrating-semi-custom-compute-into-rack-scale-architecture-with-nvidia-nvlink-fusion | 一次 |
| T3 | Tom's Hardware Marvell 出資(2026-04-02) | https://www.tomshardware.com/tech-industry/nvidia-invests-2-billion-in-marvell-whose-biggest-clients-are-trying-to-replace-nvidia-chips | 二次 |
| T4 | triton-lang/triton README(2026-12-06 閲覧) | https://github.com/triton-lang/triton | 一次 |
| T5 | PyTorch 公式ブログ、AMD 寄稿(2024-11-14 最終更新) | https://pytorch.org/blog/experience-power-pytorch-2.0/ | 一次 |
| T6 | AMD ROCm ブログ(2024-07-11) | https://rocm.blogs.amd.com/artificial-intelligence/torch_compile/README.html | 一次 |
| A1★ | Tom's Hardware カスタム ASIC(2026-05-21) | https://www.tomshardware.com/tech-industry/semiconductors/custom-ai-asics-examined-from-broadcom-to-mtia | 二次 |
| A2 | Counterpoint Research(日付未確認) | https://counterpointresearch.com/de/insights/AI-Server-Compute-ASIC-Shipments-to-Triple-by-2027 | 二次 |
| A3 | Omdia(2026-08、検索結果のみ) | https://omdia.tech.informa.com/blogs/2026/aug/2028-the-year-of-the-custom-asic-transition | 二次 |
| PX | price_data.md(2026-12-06 取得) | Yahoo Finance chart API | 二次 |

## 1. 最終判定表(判定は 2026-11-13 時点)

| ID | PDFの主張(要約) | 最終判定 | 正しい事実(定義つき) | その後の変化(〜2026-12-06) | 出典 | 一次/二次 | 確度 |
|---|---|---|---|---|---|---|---|
| N1 | Q2 FY27(2026年5–7月)売上 $96.2B、+106%、Data Center $89.0B(約92.5%) | 正確 | 売上 $96,221M(+106% YoY、+18% QoQ)、DC $89.0B(+117% YoY)= 売上の 92.5%。セグメントは Compute & Networking $88,299M、Graphics $7,922M。当時の Q3 見通しは売上 $108.0B ±2%、粗利率 74.0% ±50bp(GAAP・non-GAAP)、中国向け DC compute ゼロ前提 | Q3 FY27 売上 $115,844M(+103% YoY、+20% QoQ)、DC $107.6B(+110% YoY)。見通し上限 $110.16B を約 $5.7B 超過。Q4 見通し $130.0B ±3%(14週) | P1、P6、P3 | 一次 | 高 |
| N2 | 同期の粗利率 75.0% | 正確 | Q2 FY27 は GAAP 75.0% / non-GAAP 75.0%。推移(GAAP / non-GAAP): Q2 FY26 72.4/72.5 → Q3 FY26 73.4/73.5 → Q4 FY26 75.0/75.1 → Q1 FY27 74.9/75.0 → Q2 FY27 75.0/75.0 | Q3 FY27 74.8/74.9(Rubin 初期立ち上げ)。Q4 見通しは両基準とも 71.0–72.0%。「Q4 が底、FY28 は 72–73%」は書き起こしのみ(R6、二次) | P1、P2、P3、P4 | 一次 | 高 |
| N3 | 2026-11-11 に Jensen Huang が CEO 辞任、CFO Colette Kress が暫定 CEO | 正確(ただし 11/22 付で復職) | 8-K(Date of Report 11/11、受理 11/12 08:52:41、Item 5.02、accession 0001045810-26-000082): 取締役会が Jen-Hsun Huang 氏の President・CEO・取締役辞任を受理、即時発効。Colette M. Kress 氏(59、CFO 兼任)が interim CEO、Harvey C. Jones 氏(73)が初の Chair。理由・意見相違・報酬条件の記載なし。11/11 は取締役会が辞任を受理した日(8-K の報告日)で、公表と 8-K 提出は 11/12 | 11/22 付で復職(8-K 受理 11/23 08:57:54。「全会一致」「国家安全保障上のリスクなし」は Ex.99.1 の記載)。Kress 氏は CFO、Jones 氏は Chair を継続。独立委員会の調査は継続。12/04 引け後の NT 10-Q で重要な欠陥(複数、件数の明記なし)と過去の ICFR 結論の撤回を開示。Q3 10-Q は 12/06 時点で未提出 | G2、G3、G4、G5、G6、G8 | 一次 | 高 |
| N4 | 次回決算は 2026-11-17 | 正確 | 11/12 リリースが「11/17(火)約 1:20 p.m. PT 公表、2 p.m. PT 電話会議、予定どおり」と明記。8-K Item 2.02 は Date of Report 11/17 | Q3 FY27: 売上 $115,844M、粗利率 74.8/74.9、営業利益 GAAP $77,520M / non-GAAP $77,883M、純利益 $65,287M / $64,870M、希薄化後 EPS $2.70 / $2.68。Q4: $130.0B ±3%、粗利率 71.0–72.0%、中国 DC compute ゼロ前提。FY28 売上成長見通し 70% → 約75% は電話会議(R1、R6、二次) | G3、P3 | 一次 | 高 |
| N5 | 11/13 終値 $162.85、予想PER 13.5倍 | 概ね正確(定義・提供元に依存) | 終値は一致(PX)。13.46倍は stockanalysis の Forward PE(non-GAAP、今後4四半期合計とみられる=推定)で、11/14 時点の画面は1回目の調査の記録にしか残っておらず、再取得できない。同じ株価で: GAAP 実績 20.59倍(TTM EPS $7.91)、non-GAAP 実績 23.4倍、FY27 予想(non-GAAP $9.31〜9.32)17.5倍、FY28 予想($15.91、Yahoo「30日前」)10.2倍、FactSet 系の逆算 約11.4倍。時価総額 $162.85 × 24.15B = $3.93T | 12/04 終値 $138.81: GAAP 実績 14.91倍(TTM EPS $9.31)、Forward PE 9.59倍、FY27E $9.66 → 14.4倍、FY28E $16.61 → 8.4倍、時価総額 $3.35T | PX、M1、M2、M5 | 二次 | 中(株価と再計算は高、11/14 の表示値は再取得不可) |
| N6 | NVLink Fusion は他社のカスタム AI チップに NVIDIA の高速インターコネクトと DC 基盤を使わせる | 正確 | 2025-05-18(COMPUTEX)発表の半カスタム向け IP・シリコン。当初パートナー: MediaTek、Marvell、Alchip、Astera Labs、Synopsys、Cadence、Fujitsu、Qualcomm。AWS が Trainium4 のラックで採用(T2)。全プラットフォームに NVIDIA 製品を最低1つ含む条件、Broadcom は不参加(T3、二次) | 主張日以降の新規採用の一次情報なし。関連売上は非開示 | T1、T2、T3 | 一次(条件は二次) | 高 |
| N7 | torch.compile は Triton 経由で NVIDIA・AMD 両 GPU 向けコードを生成 | 概ね正確 | 既定バックエンド TorchInductor が Triton カーネルを生成。Triton README の対応は「NVIDIA GPUs (Compute Capability 8.0+)」「AMD GPUs (ROCm 6.2+)」。AMD 向けバックエンドは AMD が実装・保守。OpenAI 由来の Triton で、NVIDIA Triton Inference Server とは別物。両対応は性能・成熟度の同等を意味しない | 変更は確認していない | T4、T5、T6 | 一次 | 高 |
| N8 | (分析材料)CUDA の堀の持続性 | 分析材料 | Q3 FY27: Hyperscale $60.1B = DC の 55.9%。直接顧客3社が売上の 14%・11%・11%、売掛金は2社が 18%・17%(P5)。将来コミットメント $518B(うち供給 $390B)、別枠で条件付きネオクラウド契約 $32B と保証 $118.0B。ASIC シェア推計は二次で確度低 | Q4 粗利率見通しの低下、中国向け Hopper 出荷停止(R6)、投資・保証の「厳格な評価」発言(R1) | P4、P5 | 一次(推計は二次) | 高(推計は低) |
| N9 | (主張日以降)株価急変日の固有要因 | 分析材料 | 終値前日比(PX): 11/05 -9.3%(会社発表なし)、11/20 -14.0%(SEC の会計調査報道)、11/23 +31.5%(復職)、12/04 -7.8%(10-Q 期限未達の観測報道、OpenAI 売上報道、12/3 公聴会) | NT 10-Q の受理は 12/04 16:45:13(引け後)。時間外 $133.62(-3.74%)。延長期限は規則上 12/09(水) | PX、G7、R2、R9、M1 | 一次+二次 | 中〜高 |

## 2. レポートで引用する主要数値

業績(会社資料、一次)
- Q3 FY27(2026-10-25 終了): 売上 $115,844M。DC $107.6B = 107.6 ÷ 115.844 = 92.9%。Edge Computing $8.2B。DC 内訳は Hyperscale $60.1B(+71% YoY)、AI Clouds, Industrial & Enterprise $47.5B(+195% YoY)[P3、P4]。
- Q4 FY27 見通し: 売上 $130.0B ±3%($126.1B〜$133.9B)。前年同期 $68,127M(= FY26 $215,938M − 9か月 $147,811M)比 +90.8%。13週換算 130 × 13 ÷ 14 = $120.7B(+77.2%、単純按分)[P3、M3]。
- 9か月累計の粗利率: GAAP 74.9% / non-GAAP 75.0%(前年 69.3% / 69.4%)[P4]。
- 希薄化後 EPS(GAAP / non-GAAP): Q3 FY26 $1.30 / $1.27、Q4 FY26 $1.76 / $1.59、Q1 FY27 $2.39 / $1.87、Q2 FY27 $2.46 / $2.22、Q3 FY27 $2.70 / $2.68 [P1、P2、P3]。
- 市場予想との差(LSEG、R1 経由、二次): 調整後 EPS $2.68(予想 $2.48)、売上 $115.84B($109.10B)、Q4 見通し 約$130B($125.1B)。
- 中国: Q3 の DC Hopper 中国向け出荷 $2.4B。Q4 は中国 DC compute ゼロ前提 [P4、P3]。
- 在庫 $39.7B(前四半期 $31.6B)、売掛金 $81.0B、DSO 64日(同 60日)[P4]。

株価・倍率(株価は PX。倍率 = 株価 ÷ EPS)
- 終値: 11/13 $162.85、11/20 $125.53(期間安値)、11/23 $165.05、12/04 $138.81。11/13 → 12/04 は -14.8%、年初来 -25.6%、10/06 の高値 $239.24 から -42.0%。
- 12/04 の倍率: GAAP 実績 138.81 ÷ 9.31 = 14.91倍。non-GAAP 実績 138.81 ÷ 8.36 = 16.6倍。FY27 予想(non-GAAP)138.81 ÷ 9.66 = 14.4倍。FY28 予想 138.81 ÷ 16.61 = 8.4倍。stockanalysis Forward PE 9.59倍(逆算 EPS $14.47)[M1、M2]。
- 11/13 の倍率: GAAP 実績 162.85 ÷ 7.91 = 20.59倍。non-GAAP 実績 162.85 ÷ 6.95 = 23.4倍。FY27 予想 162.85 ÷ 9.31 = 17.5倍。FY28 予想 162.85 ÷ 15.91 = 10.2倍(Yahoo「30 Days Ago」)[M5]。12/4 時点の予想を当てると 16.86倍と 9.80倍。
- FactSet 系(R1、二次): 11/17 時点 10.84倍(AMD 30.4倍)。逆算 EPS 155.46 ÷ 10.84 = $14.34、11/13 換算 11.4倍。R2 の「約8.4倍」(11/20)は記事中で FactSet への帰属なし。
- PDF の「EPS 成長 +53%」: 20.59 ÷ 13.46 − 1 = +53.0% で算術は合うが、GAAP 実績と non-GAAP 予想の混在。non-GAAP 同士では 23.43 ÷ 13.46 − 1 = +74.1%。コンセンサスは FY27 +102.4%、FY28 +72.0% [M2]。
- 時価総額(発行済ベース): 11/13 162.85 × 24.15B = $3.93T。12/04 138.81 × 24.15B = $3.35T。11/23 の増加は 39.52 × 24.15B = 約 $954B。12/04 までに復職後の上昇分の 66.4% を失った。

コミットメント・保証(2026-10-25 時点、P4、一次)
- 将来コミットメント $518B = 供給・キャパシティ 390 + クラウドサービス契約 28 + 未開始のデータセンターリース 74 + 株式投資 20 + 設備投資 6。
- 供給 $390B の年度別: FY27 残り $69B、FY28 $203B、FY29 $92B、FY30 $10B、FY31 $8B、FY32 以降 $8B。供給コミットメントは Q1 $119B → Q2 $279B → Q3 $390B(主に複数年のメモリ調達)。
- $518B の外: 条件付きネオクラウド契約 $32B(ネオクラウドが資金調達できた場合などにのみ発効)。保証の最大エクスポージャー $118.0B = SB Energy 向け信用補完 105.0 + 電力・システム 9.5 + ネオクラウド向け土地・電力・建屋 3.5(支払い実績なし)。
- 合計 518 + 32 + 118 = $668B は TTM 売上 $361.8B の 1.85倍。

## 3. シナリオ分析の起点データ(NVDA)

| 項目 | 値 | 定義・時点・出典 |
|---|---|---|
| 終値 | $138.81 | 2026-12-04(PX)。時間外 $133.62 [M1] |
| 発行済株式数(basic) | 24.1B 株 | 2026-08-21 時点、Q2 10-Q 表紙(08-26 提出)[P6]。stockanalysis は 24.15B [M1] |
| 加重平均株式数 | basic 24,106M / 希薄化後 24,186M | Q3 FY27 の3か月 [P3]。完全希薄化後の期末株数は 不明 |
| 時価総額 | $138.81 × 24.15B = $3,352B(約 $3.35T) | 24.1B なら $3,345B、希薄化後 24,186M なら $3,357B |
| 現金・投資 | $97,731M | 2026-10-25。現金同等物 29,089 + 市場性債券 24,423 + 上場株式 44,219 [P3]。会社の「$53.5B」は前2者のみ [P4] |
| 有利子負債 | 長期債務 $32,371M(短期なし) | 2026-10-25 [P3]。リース負債 $5,777M を含めると $38,148M [M3] |
| 純現金 | 97,731 − 32,371 = $65,360M(リース込みで $59,583M) | 上場株式を除く狭義では 53,512 − 32,371 = $21,141M。企業価値は約 $3.29T [M1] |
| TTM 売上 | $361,808M | 293,681 + 215,938 − 147,811(Q3 FY27 までの4四半期)[P3、M3] |
| TTM 純利益(GAAP) | $226,257M | 183,297 + 120,067 − 77,107。TTM EPS(GAAP 希薄化後)$9.31、non-GAAP $8.36 |
| コンセンサス FY27(2027-01 期) | 売上 $423.80B(+96.3%)、EPS $9.66(non-GAAP、53名、$9.39〜$10.10) | S&P Global 系、12/04 更新、12/06 取得 [M2]。Nasdaq.com 系は EPS $9.60(19件、検証者が 12/06 取得、URL の記録なし) |
| コンセンサス FY28(2028-01 期) | 売上 $727.02B(+71.6%)、EPS $16.61(non-GAAP、+72.0%) | 同上 [M2]。Nasdaq.com 系は $16.31(18件、$12.27〜$17.3) |
| 予想倍率(12/04) | FY27 14.4倍、FY28 8.4倍(Nasdaq 系では 14.5倍、8.5倍) | 株価 ÷ non-GAAP 予想 EPS。PSR は TTM 9.3倍、FY27 予想 7.9倍、FY28 予想 4.6倍(時価総額 $3,352B ÷ 売上) |
| 配当 | 四半期 $0.25(年率 $1.00、利回り 0.72%) | 次回 12/23 支払、基準日 12/02 [P3]。2026年6月支払分から $0.01 → $0.25 [M4]。配当支払額は Q3 $6,026M、9か月 $12,316M [P3] |
| 自社株買い | Q3 $22,122M、9か月 $61,166M、TTM $73,358M(時価総額の 2.2%) | [P3、M3]。Q3 の還元総額 $28.1B。2026年9月に枠を $150B 増額、残り約 $227.3B [P3] |
| 株数の変化(3年) | 希薄化後加重平均 FY24 24,940M → TTM 24,323M(-2.5%)。basic 24,690M → 24,221M(-1.9%) | [M3、二次]。前年同期比は希薄化後 24,483M → 24,186M(-1.2%)[P3]。純減であり希薄化は生じていない。株式報酬費用は TTM $7,675M [M3] |
| 目標株価 | 平均 $239.11(63名、$130〜$369)、12/04 比 +72.3% | [M2]。Strong Buy 49名(10月)→ 39名、Hold 2名 → 12名 |

補足: FY27 コンセンサスが含意する Q4 は売上 423.80 − 293.68 = $130.1B、non-GAAP EPS 9.66 − 6.77 = $2.89 で、会社見通しとほぼ同水準。2026年6月に無担保優先債 $25.0B を発行(P6、本セッションで1回読み、確度 中)、Q3 に $1.0B を償還 [P4]。

## 4. 分析材料

競争優位とその限界
- 規模と成長: TTM 売上 $361.8B、GAAP 純利益率 62.5%、TTM FCF $148.7B [M1]。FY28 売上成長見通し 約75%(二次)[R1、R6]。Rubin は量産出荷の初四半期で「約 $20B」(二次)[R6]。
- システム化: ネットワーキング売上 Q3 $21B 超(DC の約2割、二次)[R6]。NVLink Fusion は ASIC 顧客からも接続・ラックで収益を得る仕組みだが、AWS の Trainium4 採用は演算チップ内製化の進行も示す [T1、T2]。
- ソフトの堀の限界: Triton により CUDA を直接書かずに NVIDIA・AMD の両方で動く層が PyTorch 内にある [T4、T5]。ただし AMD 側は自社保守で、性能数値は eager 比の AMD 自社測定(MI250 で最大 1.54倍、MI210 で ResNet-152 3.5倍超)。NVIDIA との第三者比較は未確認 [T5、T6]。
- ASIC(すべて推計、二次): ASIC ベースの AI サーバー出荷は 2026年に 27.8%、カスタム ASIC +44.6%、汎用 GPU +16.1%(A1。27.8% は TrendForce の 2026-03-18 リリース https://www.trendforce.com/presscenter/news/20260318-12976.html で確認でき、AI サーバー出荷台数基準で 4 月に約 27% へ修正: facts_ai_chip_design.md。+44.6% と +16.1% の出所は A1 のみ)。Counterpoint は 2027年に 2024年比3倍、2028年に 1,500万個超、Broadcom 約60% [A2]。Omdia は 2028年に ASIC 1,050万個が GPU 1,010万個を上回る(検索結果のみ)[A3]。
- 粗利率: 75% 前後から Q4 見通し 71.0–72.0% へ。要因別の内訳は一次資料に定量記載なし [P3]。

顧客・地域の集中(P5、一次)
- 売上の10%超の直接顧客: Q3 は3社(14%、11%、11%)、9か月累計は4社(13%、12%、12%、11%)。売掛金は2社が 18% と 17%。
- 地域別(直接顧客の本社所在地、Q3): United States $72,899M(62.9%)、Taiwan $30,295M(26.2%)、China(香港含む)$11,050M(9.5%)、Other $1,600M(1.4%)。
- フロンティアラボは今年の DC 売上の約15%(二次)[R1]。

供給側・資金供与
- 供給コミットメント $390B と、条件付き契約・保証を合わせ $668B(第2節)。需要鈍化時の固定費・偶発債務になる [P4]。
- 戦略投資: 上場株式 $44,219M(2026-01-25 は $12,886M)、非上場証券 $65,528M(同 $22,251M)[P5]。Q3 の株式関連損益は +$1.8B(非上場で $1.8B の減損を含む)[P4]。OpenAI $30B、フロンティアラボ計「約 $50B」などは二次 [R3]。
- 供給確保: メモリと先端パッケージングは確保済み、Kinsus・Samsung Electro-Mechanics・SPIL と新契約(二次)[R6]。

財務・資本政策
- 純現金 $59.6B〜$65.4B、長期債務 $32.4B、株主資本 $266,666M [P3、M3]。TTM の自社株買い $73.4B、配当は年率 $1.00 × 24.1B 株 = 約 $24B。加重平均株数は3年で 1.9〜2.5% 減。

規制・ガバナンス
- 取締役会の独立調査(11/08 開始、継続中。独立委員会の設置と Wachtell Lipton の起用は 11/10 と CNBC が報道、二次: facts_market_timeline.md): Huang 氏と Megaspeed International Pte. Ltd. 元幹部の関係、同氏と従業員の関係、Ajay K. Puri 氏と Super Micro Computer 元営業責任者の関係、輸出管理規則違反の有無 [G6、G1]。
- 内部統制: 統制環境(「appropriate tone at the top」の欠如、関係の未報告)と情報伝達(Speak Up Hotline の上申不備)の重要な欠陥。FY2026 10-K の ICFR 結論(経営者と PwC)と Q1・Q2 10-Q の開示統制の結論は「should no longer be relied upon」。過去の財務諸表の虚偽表示はないとする一方、追加の欠陥の可能性に言及。台湾での規制対象製品の出荷を再評価中 [G6]。
- 当局: 会社資料で確認できるのは「ongoing government investigations and inquiries」(機関名なし)まで [G5]。SEC の調査(WSJ 11/17 が存在を初報、Reuters 11/20 が会計を焦点と報道)は報道のみ [R2、R7]。司法省の召喚状は報道の見出しだけを確認した(Yahoo Finance https://finance.yahoo.com/technology/articles/nvidia-shares-fall-report-doj-111557195.html 、本文は未読。第1次メモの「NBC 12/1」は出所を特定できず削除)。BIS による Megaspeed International Pte. Ltd. など 7 社の Entity List 追加は官報で確認できる(91 FR 76148、11/23 発効、11/25 掲載、https://www.federalregister.gov/documents/full_text/text/2026/11/25/2026-23999.txt 、一次。facts_market_timeline.md、整合性監査 2026-12-06 で訂正)。
- 復職の条件: National Security and Export Control Committee(独立取締役のみ)を新設、Chief Compliance Officer を探索 [G5]。
- キーパーソン依存: 11/23 の +31.5% は時価総額で約 $954B。Huang 氏の持株は約 8.115億株(約3.4%、Form 4 は未読、二次)[R8]。
- 辞任理由(二次): Jones 議長は「会社の基準に反する個人的行為の開示を受けた自発的辞任」と説明し、11/17 時点では復職させない意向を示していた [R1、R6]。

今後の日付
- 2026-12-09(水): Q3 10-Q の延長期限(期末 10/25 + 40日 = 12/04、+5暦日。規則上の計算で、NT 10-Q に日付の明記なし)[G6]。
- 2026-12-23: 配当 $0.25 の支払 [P3]。
- 2027-01-31: Q4 FY27(14週)と FY27 の期末。決算発表日は 不明。
- 日付未定: 独立委員会の調査完了、Hugging Face 買収の完了 [P3]、2027年の議会の追加調査(二次)[R10]。

## 5. 第1次メモからの訂正点

1. 供給コミットメントの年度別(N8)。メモ(CNBC 引用)の「FY27 残り $92B、FY28 $87B、FY29 $88B」は一次資料と不一致。正しくは $69B / $203B / $92B [P4]。確度 高(本セッションでも表を再読し一致)。
2. $518B の内訳(N8)。ネオクラウド契約 $32B は $518B に含まれない別表の条件付き契約。「クラウド・リース $102B」は 28 + 74 [P4]。確度 高。
3. 12/04 の下落と NT 10-Q(N9、N3)。受理は 16:45:13 で引け後。終値 -7.8% は重要な欠陥の開示への反応ではない。本セッションで R9 を開き、記事が 14:37 ET 時点で「Reuters(Semafor 引用)が期限未達の見通しを報道」「理由は不明」と書き、12b-25 にも material weakness にも触れていないことを確認。確度: 再検証は中〜高。本セッションの確認で順序は裏づけられた(G7 に時間帯の表示がない点のみ留保)。
4. Q3 の顧客集中と地域別売上(N4、N8)。メモは「一次資料で確認できない」としたが、Ex.99.3 に記載あり [P5]。「直近3四半期、4社がそれぞれ 11〜13%」は「9か月累計で4社」が正確。確度 高。
5. 「重要な欠陥2件」→ 複数形だが件数の明記なし [G6]。確度 高。
6. 下院の非公開聴取は「約11〜12時間」(報道により差)[R7、R10]。
7. NYT の Alice Huang 氏に関する報道は 11/8 ではなく 10月(CBS は「last month」)。11/8 は従業員向けメッセージと取締役会声明の日 [R4、G1]。
8. TrendForce とされる推計のうち、2025年の ASIC 20.9%、GPU 75.9% → 69.7% は出典記事で確認できない [A1]。本セッションでも見当たらず(取得範囲は記事の一部)。
9. 「現金・有価証券 $53.5B」は現金同等物と市場性債券のみ。上場株式 $44,219M を加えた $97,731M が stockanalysis の「cash」[P3、P4]。
10. 軽微: ガイダンス上限の超過額は約 $5.7B(メモは約 $5.6B)。「全会一致」は 8-K 本文ではなく Ex.99.1 [G5]。R2 の 8.4倍に FactSet の帰属なし。11/23 の時価総額増「報道は $952B」は出典不明のため不採用(試算 $954B)。
11. 追加(訂正ではない): 有利子負債、純現金、TTM 純利益、配当履歴、自社株買い額、3年の株数推移を本セッションで取得 [P3、M1、M3、M4]。

## 6. 不明・未確認

- 未解決: 期末の正確な発行済株式数。10-Q 表紙 24.1B(08/21)、stockanalysis 24.15B、同サイト貸借対照表ページ 24,106M(Q3 の加重平均と同値)が並ぶ。時価総額への影響は 0.2% 程度。
- 辞任の正式な理由(SEC 提出書類に記載なし)。SEC・司法省の調査の範囲と正式・非公式の別。会社は機関名を挙げていない。
- 独立委員会の調査完了時期、10-Q の実際の提出日、追加の重要な欠陥の有無、12/04 引け後の開示に対する 12/07 以降の株価反応。
- Huang 氏の Form 4(11月以降)と、失効したとされる未確定株式報酬 約$108M の扱い(復職時の報酬条件は 8-K に記載なし)。
- 2026-11-14 時点の stockanalysis 画面(Forward PE 13.46倍)と同サイトの Forward PE の定義(NTM 四半期合計は推定)。
- Q2 10-Q の売上集中・地域別の表、12/3 上院証言の詳細、Reuters の原記事(H200 滞留、SEC 調査)。
- 二次資料のみ: FY28 成長見通し約75% と粗利率 72–73%、ネットワーキング $21B 超、Rubin 約 $20B、市場予想値、フロンティアラボ比率、個別の出資額(OpenAI、Intel 等。Anthropic 上場時の同時私募での取得 約 $10.0B は Anthropic の FWP 2026-11-17=一次に記載: facts_ai_chip_design.md)、ASIC シェア推計、SEC・司法省・BIS の動き、Huang 氏の持株、コンセンサスと倍率。
- Q4 粗利率低下の要因別内訳、推論・学習の売上構成比、NVLink Fusion の売上規模、次回決算日、完全希薄化後株数は 不明。
