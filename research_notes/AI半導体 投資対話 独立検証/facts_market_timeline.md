# 市場タイムライン ファクトシート(訂正反映済み・確定版)

- 作成日 2026-12-06(日)。直近の米国終値は 12-04(金)。対象は 2026-11-02〜12-04 の AI・半導体株の値動きの原因とマクロ・セクター環境(M1〜M6。主張の正誤ではなく背景情報で、判定はすべて「分析材料」)。
- 元資料: market_timeline.md(第1次メモ)と verification_market_timeline.md(再検証)。食い違いは再検証を優先。★ = 本セッションで開いた資料。
- 株価は price_data.md(Yahoo Finance chart API、2026-12-06 取得、二次)の終値。指数・金利・VIX・KOSPI は同 API を第1次と再検証が別々に取得した値(公式値と未照合。S&P500・Nasdaq総合・Dow は CNBC 記載値と一致)。以下「Yahoo」。
- 〔検〕= 検索結果の要約・見出しのみで本文未読(再検証でも未読)。それ以外の資料は開いて確認済み(「第1次のみ」は再検証で開き直していない)。
- 出典はキーで示す(キー → 資料・日付・URL・種別)。

## 出典一覧

| キー | 資料(日付) | URL | 種別 |
|---|---|---|---|
| N1 | NVIDIA 8-K Ex.99.1 CEO 交代(2026-11-12) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm | 一次 |
| N2 | NVIDIA 8-K Ex.99.1 Q3 FY2027 決算(2026-11-17) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm | 一次 |
| N3 | NVIDIA 8-K Ex.99.1 CEO 復帰(2026-11-23) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm | 一次 |
| N4 | NVIDIA Form NT 10-Q(2026-12-04) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm | 一次 |
| N5 | EDGAR NVIDIA 8-K 一覧(2026-12-06 閲覧) | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001045810&type=8-K&dateb=&owner=include&count=10 | 一次 |
| N6 | NVIDIA Newsroom Cerebras との協業発表(2026-12-01) | https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference | 一次 |
| F1 | 官報 91 FR 74970 遠隔利用規則(2026-11-19) | https://www.federalregister.gov/documents/full_text/text/2026/11/19/2026-23529.txt | 一次 |
| F2 | 官報 91 FR 76148 エンティティリスト追加(2026-11-25) | https://www.federalregister.gov/documents/full_text/text/2026/11/25/2026-23999.txt | 一次 |
| D1 | Fed 声明(2026-09-16) | https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm | 一次 |
| D2 | Fed 声明(2026-10-28) | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm | 一次 |
| D3 | FOMC カレンダー(2026-12-06 閲覧) | https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm | 一次 |
| T1 | TrendForce NAND 見通し(2026-11-19) | https://www.trendforce.com/presscenter/news/20261119-13314.html | 一次 |
| T2 | TrendForce DRAM シナリオ(2026-11-27) | https://trendforce.com/presscenter/news/20261127-13327.html | 一次 |
| A1★ | Anthropic FWP 日本向け目論見書英訳(2026-11-17) | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm | 一次 |
| C1 | CNBC 市況(2026-11-05) | https://www.cnbc.com/2026/11/04/stock-market-today-live-updates.html | 二次 |
| C2 | CNBC 市況(2026-11-20) | https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html | 二次 |
| C3 | CNBC Huang 氏復帰(2026-11-23、12-03 更新) | https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html | 二次 |
| C4★ | CNBC 市況(2026-12-04) | https://cnbc.com/2026/12/03/stock-market-today-live-updates.html | 二次 |
| C5★ | CNBC OpenAI の Q4 収益(2026-12-04) | https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html | 二次 |
| C6★ | CNBC NVDA 7 週連続安(2026-11-20) | https://www.cnbc.com/2026/11/20/nvidias-7-week-losing-streak-is-longest-since-2008-financial-crisis.html | 二次 |
| R1 | Reuters SEC 会計調査(The Print 転載、2026-11-20) | https://theprint.in/world/exclusive-nvidias-accounting-is-a-focus-of-us-sec-investigation-sources-say/3104790/ | 二次 |
| R2 | Reuters AI 関連債の分析(AOL 転載、2026-12-02) | https://www.aol.com/articles/analysis-ai-debt-selloff-exposes-050257000.html | 二次 |
| S1 | StockTitan 市況(2026-11-05) | https://www.stocktitan.net/articles/stock-market-today-live-november-5-2026 | 二次 |
| S2 | StockTitan 市況(2026-11-24) | https://www.stocktitan.net/articles/stock-market-today-live-november-24-2026 | 二次 |
| K1 | TIKR Eaton 記事(更新 2026-11-09) | https://www.tikr.com/blog/eaton-lost-23-in-a-month-rbc-sees-58-upside-from-here | 二次 |
| E1 | NPR(OPB 掲載、2026-11-04) | https://www.opb.org/article/2026/11/04/2026-midterms-democrats-win-the-senate/ | 二次 |
| E2 | NBC(2026-11-04 更新) | https://www.nbcnewyork.com/elections/democrats-control-of-congress/6567437/ | 二次 |
| E3 | KSAT テキサス州知事選(2026-11-03) | https://www.ksat.com/news/texas/2026/11/04/democrat-gina-hinojosa-topples-greg-abbott-to-become-first-latina-governor-of-texas/ | 二次 |
| AM | Admiral Markets NVDA 下落(2026-11-23) | https://admiralmarkets.com/analytics/traders-blog/why-is-nvidia-stock-down-november-2026 | 二次 |
| CH | Chase 11 月市場総括(2026-12-04) | https://www.chase.com/personal/investments/learning-and-insights/article/november-2026-stock-market-recap | 二次 |
| MF | Motley Fool NVDA(2026-12-04) | https://www.fool.com/coverage/stock-market-today/2026/12/04/stock-market-today-dec-4-nvidia-stock-sinks-8-as-sec-filing-fears-spark-a-semiconductor-sell-off/ | 二次 |
| KT | Korea Times(2026-12-04) | https://www.koreatimes.co.kr/economy/20261204/kospis-seven-day-rally-derailed-by-openai-revenue-concerns | 二次 |
| W1 | 24/7 Wall St. メモリ価格(2026-12-03) | https://247wallst.com/investing/2026/12/03/is-the-memory-chip-boom-over-nand-prices-just-cracked/ | 二次 |
| EE | EE Times Japan(2026-12-01) | https://eetimes.itmedia.co.jp/ee/spv/2612/01/news042.html | 二次 |
| FW★ | FourWeekMBA ロックアップ(424B4 を引用、2026-11-21) | https://fourweekmba.com/ai-lock-up-expiry-explained-anthropics-4-dates-worth-117b/ | 二次 |
| L1★ | Greenberg Traurig 解説(2026-11-18) | https://gtlaw.com/en/insights/2026/11/bis-interim-final-rule-targets-remote-access-to-advanced-semiconductors-rescinds-ai-diffusion-rule | 二次 |
| L2★ | Covington 解説(2026-12-01) | https://www.cov.com/en/news-and-insights/insights/2026/12/us-department-of-commerce-publishes-interim-final-rule-addressing-remote-access-to-advanced-semiconductors-and-rescinding-the-ai-diffusion-rule | 二次 |
| TR | Trefis Vertiv(2026-11-23) | https://www.trefis.com/stock/vrt/articles/627712/what-is-behind-the-fall-in-vertiv-stock/2026-11-23 | 二次 |
| HY | hyper.ai(CNBC 記事の転載系、2026-11-20 頃) | https://hyper.ai/en/stories/c3ef67752481b1d4f28994c3f06506e7 | 二次 |
| X1 | Motley Fool AMD 格上げ(2026-11-09) | https://www.fool.com/coverage/stock-market-today/2026/11/09/stock-market-today-nov-9-amd-jumps-on-oppenheimer-upgrade-and-google-cloud-chip-selection/ | 二次〔検〕 |
| X3 | TIKR Micron と CoreWeave(2026-11-11 頃) | https://www.tikr.com/blog/micron-jumps-12-as-coreweaves-breakout-quarter-revives-the-memory-trade | 二次〔検〕 |
| X4 | Semafor Megaspeed(2026-11-23) | https://www.semafor.com/article/11/23/2026/commerce-to-add-megaspeed-to-trade-blacklist | 二次〔検〕 |
| X5 | Admiral Markets BNP の Micron 目標(2026-11-24) | https://admiralmarkets.com/analytics/traders-blog/micron-stock-downgrade-bnp-paribas-775-target | 二次〔検〕 |
| X6 | GuruFocus SK hynix(2026-11-30) | https://www.gurufocus.com/news/9230136/sk-hynix-stocks-soar-1144-as-buyback-doubles-and-seoul-rallies | 二次〔検〕 |
| X7 | 24/7 Wall St. Cerebras(2026-12-05) | https://247wallst.com/investing/2026/12/05/the-nvidia-bump-is-mostly-gone-for-cerebras-stock/ | 二次〔検〕 |
| X8 | supercomputing.news Microsoft 設備投資(10/28 決算) | https://www.supercomputing.news/ai/microsoft-capex-third-party-gpu-delivery-risk | 二次〔検〕 |
| X9 | yieldtheory 2027 年設備投資予想 | https://www.yieldtheory.app/research/hyperscaler-capex-2027-forecast | 二次〔検〕 |
| X10 | Motley Fool 大手クラウド設備投資(2026-12-02) | https://www.fool.com/investing/2026/12/02/this-chart-highlights-the-biggest-debate-about-hyperscalers-right-now/ | 二次〔検〕 |
| X12 | StockTitan 決算カレンダー(12/7 の週) | https://www.stocktitan.net/articles/earnings-calendar-week-of-december-7-2026 | 二次〔検〕 |
| X14 | Yahoo Finance 司法省の召喚状(見出し) | https://finance.yahoo.com/technology/articles/nvidia-shares-fall-report-doj-111557195.html | 二次〔検〕 |
| X15 | EY 232 条関税(2026-01 布告) | https://globaltaxnews.ey.com/news/2026-0209-us-section-232-proclamation-imposes-25-percent-tariff-on-certain-semiconductors | 二次〔検〕 |
| X17 | CMC Markets 週間予定(12/7 の週) | https://www.cmcmarkets.com/en-gb/news-and-analysis/the-week-ahead-fed-meeting-us-cpi-broadcom-earnings | 二次〔検〕 |
| X18 | Broadcom IR 決算日程(検索結果の表示のみ) | https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026 | 一次〔検〕 |
| X19 | Yahoo Finance ライブ(2026-11-23) | https://finance.yahoo.com/markets/live/stock-market-today-monday-november-23-dow-sp-500-nasdaq-surge-after-nvidia-reinstates-jensen-huang-182039397.html | 二次〔検〕 |
| X26 | Admiral Markets Anthropic 初日(2026-11-19 頃) | https://admiralmarkets.com/analytics/traders-blog/anthropic-stock-ant-first-day-trading | 二次〔検〕 |

## 1. 最終判定表

| ID | PDFの主張(要約) | 最終判定(11/13 時点) | 正しい事実(訂正反映済み) | その後の変化(〜12/6) | 出典(資料日付) | 一次・二次 | 確度 |
|---|---|---|---|---|---|---|---|
| M1 | (背景)11/4〜5 の急落の原因 | 分析材料 | 引き金は 11/3 中間選挙で民主党が上下両院を制したこと [E1,E2] と、データセンター(DC)建設の規制で AI 投資が減速する懸念 [C1,S1,K1](因果は報道ベース)。11/4 は電力・冷却株が先行安(VRT −12.9%、ETN −9.9%)、S&P500 は +1.58%。11/5 終値: S&P500 −4.36%(7,353.73)、Nasdaq総合 −5.52%(24,315.00)、Dow −3.44%(51,523.06)[C1]、Nasdaq-100 −6.36%(26,629.81)、SOX −12.25%(9,011.14)。Mag 7 は最後の 1 時間に入る時点で当日の下落額が計 約 $900B、Nvidia は前日終値比 約 $374B 減 [C1]。個別企業の悪材料ではない(Qualcomm の弱い見通し −9% を除く)。金利は原因に挙げられていない | DC 規制懸念は残る(新議会とテキサス州新知事の就任は 2027年1月 [K1])。11/8 以降は Nvidia 固有の問題が主役 | C1(2026-11-05)、S1、K1、E1、E2 | 二次 | 値動き・選挙結果 高/因果 中 |
| M2 | (背景)11/6〜11 の反発の原因 | 分析材料 | 主因は急落後の自律反発。SOX 11/6 +4.21%、11/9 +6.85%、11/11 +5.66%(10,564.11)。11/9 までに 11/3→11/5 の下げ幅の 64% を回復。個別材料は AMD=Oppenheimer 格上げ(目標 $600)と Google Cloud 採用(11/9)[X1]、MU=CoreWeave 決算(受注残 $132.5B、11/11)[X3](どちらも〔検〕)。NVDA は 11/8 の取締役会調査開始 [N4] で逆行安(11/9 −4.27%、11/10 −5.47%)、11/11 引け後に Bernstein が格下げ(目標 $400→$200)[AM] | 反発は 11/12 まで。11/13 SOX −3.43%(10,146.32、選挙前 11/3 の 10,600.40 を 4.3% 下回る)。11/20 までに再急落 | X1(2026-11-09)、X3、AM、N4 | 二次(調査開始日のみ一次) | 値動き 高/個別材料 低〜中 |
| M3 | (背景)11/20 急落と 11/23 急騰の原因 | 分析材料 | 11/20: ① Reuters「SEC が Nvidia の会計慣行を調査(関係者 2 人)」[R1]。SEC 調査の存在は WSJ が 11/17 に先行報道、「会計が焦点」が新情報、② 11/12 公表の Huang 氏辞任(8-K の報告日は 11/11、提出 11/12)[N1] 後の不信、③ 11/19 上場の Anthropic が翌日 −8.5%、④ Cook 理事の追加利上げ発言 [C2]。終値: NVDA −14.0%($125.53)、S&P500 −3.70%(6,910.39)、Nasdaq総合 −5.28%(22,617.73)、Nasdaq-100 −5.61%(25,028.98)、SOX −10.73%(8,408.59)。VIX 終値 35.89(32.27 は 12:55 ET の値)、米10年債終値 4.91%。11/23 公表: 取締役会が Huang 氏を社長・CEO・取締役に復帰させた(8-K Item 5.02、報告日 11/22・提出 11/23。「全会一致」は Ex.99.1 の記載)[N3,N5]。NVDA +31.48%($165.05)、S&P500 +4.73%、Nasdaq-100 +6.86%、SOX +14.03% | 独立調査は継続 [N3]。12/4 の引け後(EDGAR 受理 16:45:13)に 10-Q 提出遅延と内部統制の重要な欠陥を開示 [N4]。NVDA 12/4 $138.81 は 11/23 比 −15.9% | N1(2026-11-12)、N3(2026-11-23)、R1・C2(2026-11-20) | 一次(8-K)+二次 | 高 |
| M4 | (背景)11/24〜25 の軟調、11/30〜12/1 の上昇、12/4 の下落の原因 | 分析材料 | 11/24: BIS が Megaspeed International など 7 社をエンティティリストに追加(11/23 発効、官報 11/25、EAR 対象全品目・原則不許可)[F2]、BNP Paribas が MU 目標 $1,700→$775 [X5〔検〕]。SOX −7.88%。11/30: SK hynix が自社株買い倍増、MSCI 比率引上げ [X6〔検〕] で +11.4%。12/1: Nvidia–Cerebras 協業の発表(発表文は Cerebras・AAOI・POET の項で確認。金額・出資・購入確約の記載はない)[N6] で CBRS +17.3%。12/4: Semafor が Nvidia の 10-Q 提出遅延の見込みを場中に報道 [C4](NT 10-Q [N4] の EDGAR 受理は引け後の 16:45:13 https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/0001045810-26-000095-index.htm で、重要な欠陥の開示は終値に反映されていない)、WSJ(12/3 夜)「OpenAI は Q4 の社内収益目標の達成に苦戦。11 月末の年換算売上 約 $50B は 2 か月前とほぼ同じで、目標を約 20% 下回る」[C4,C5]、11 月雇用統計 −6 千人 [C4]。NVDA −7.81%、SOX −6.40%、CBRS −17.7% | (ID 自体が 11/14 以降の出来事) | N4(2026-12-04)、F2(2026-11-25)、C4・C5(2026-12-04) | 一次(NT 10-Q、官報)+二次 | Nvidia・規制 高/OpenAI 中/BNP・SK hynix・Cerebras 低〜中 |
| M5 | (背景)セクター・マクロ環境(12/6 時点) | 分析材料 | S&P500 11/13 7,561.67(年初来 +10.5%)→12/4 7,297.07(+6.6%)。Nasdaq-100 27,943.74(+10.7%)→26,895.39(+6.5%)。SOX 10,146.32(+43.2%)→9,362.48(+32.2%)。米10年債 5.15%→5.02%。FF 金利は 2026-09-16 の利上げで 3.75〜4.00% [D1]、10/28 据え置き [D2]、12/9 は今局面 2 回目の利上げ見込み [C4]。大手クラウドの設備投資「削減」表明は確認できず(〔検〕中心)。NAND は 2Q27 から全品目下落見通し [T1]、DRAM は 2H27 横ばい・2028 年下落 [T2]。AI 関連債は DC・ネオクラウドでスプレッド急拡大 [R2]。数値は本文の 4.4 | 11/13→12/4: S&P500 −3.5%、Nasdaq-100 −3.8%、SOX −7.7% | D1、D2、T1(2026-11-19)、T2(2026-11-27)、R2(2026-12-02)、C4 | 一次(Fed、TrendForce)+二次 | 指数・金利・信用 高/設備投資 低〜中 |
| M6 | (背景)12/6 から 8 週間の予定 | 分析材料 | 12/8〜9 FOMC [D3]、12/9 Broadcom 決算 [X18〔検〕] と Nvidia 10-Q の延長期限(規則からの推定)[N4]、12/10 TSMC 11 月売上と米 CPI [X17〔検〕]、12/15・2027-01-05・01-19・02-02 Anthropic のロックアップ解除(最大 計 13.12 億株)[FW]、12/17 Micron 決算 [W1]、1 月 新議会・テキサス州新知事就任 [K1]。主な予定は本文の 11章 | (予定のため該当なし) | D3、N4、FW(2026-11-21)、A1(2026-11-17)、W1、K1 | 一次(Fed、NT 10-Q、FWP)+二次 | 日程 中〜高/ロックアップ株数 中 |

### 訂正済みタイムライン(騰落率は終値の前日比。price_data.md と Yahoo)

| 日付 | 出来事 | 主な値動き |
|---|---|---|
| 〜10/28 | SOX 終値高値 14,634.72(6/22)。米10年債 年内高値 5.31%(10/5)。S&P500 7,818.93・Nasdaq-100 31,224.47・NVDA $239.24 が年内終値高値(10/6)。10/21 Meta Q3: FCF マイナス、2026 年設備投資 $135〜145B に下限引上げ [K1]。10/28 Microsoft が暦年 2026 設備投資を約 $175B→約 $170B [X8〔検〕]、FOMC 据え置き [D2] | 10/22 ETN −6% [K1] |
| 11/3(火) | 米中間選挙。Eaton Q3(売上 +28% $8.9B、調整後 EPS $3.68、通期調整後 EPS 見通し $13.70〜13.80)[K1] | ETN +7.0%、AEHR +26.5% |
| 11/4(水) | 民主党の上下両院獲得が判明 [E1,E2]。テキサス州知事選で Hinojosa 氏が現職 Abbott 氏を破る [E3]。「新ルール成立まで DC 新規認可を停止」の公約は TIKR のみ [K1] | VRT −12.9%、ETN −9.9%、CAMT −9.7%(Camtek は同日に Q3 決算を発表: facts_camt_acmr_aehr_soph.md)。S&P500 +1.58%、MSFT +6.7%、AMZN +6.1%、SOX −3.13% |
| 11/5(木) | DC 建設減速懸念で全面安。Sanders 議員が全国 DC モラトリアムを要求、Qualcomm −9% [C1] | 指数は M1。NVDA −9.3%、AMD −17.3%、MU −17.5%、TSM −10.8%、AVGO −10.4%、VRT −14.0%、AAOI −20.9%。KOSPI −5.28%、SK hynix −9.5% |
| 11/6(金) | 米国は小反発、韓国は前日の米国安で続落 | SOX +4.21%、AMD +11.0%。KOSPI −6.02%、SK hynix −10.4% |
| 11/8(日) | Nvidia 取締役会が Huang 氏の独立調査を開始 [N4]。CNBC は同日 Huang 氏が不倫関係を認めたと報道 [C3] | — |
| 11/9〜10 | 11/9 AMD 格上げ・Google Cloud 採用 [X1〔検〕]。11/10 取締役会が独立委員会を設置、Wachtell Lipton を起用 [C3] | 11/9 S&P500 +2.35%、SOX +6.85%、AMD +13.3%、AVGO +8.8%、VRT +9.6%、NVDA −4.3%。11/10 NVDA −5.5% |
| 11/11(水) | CoreWeave 決算 [X3〔検〕]。引け後 Bernstein が NVDA 格下げ [AM] | SOX +5.66%、MU +11.9%、AAOI +15.6% |
| 11/12(木) | Huang 氏の社長・CEO・取締役の即時辞任を公表(8-K の報告日は 11/11、提出と公表が 11/12)、CFO Kress 氏が暫定 CEO。理由・調査への言及なし [N1] | NVDA −4.3%($166.19)、AVGO +5.5%、AMD +5.9% |
| 11/13(金) | **PDF の株価基準日** | NVDA −2.0%($162.85)、AMD −8.8%、SOX −3.43% |
| 11/16(月) | BIS が輸出規則を発表(この日付は検索要約のみ。官報掲載・発効は 11/19 [F1]) | NVDA −4.1%、TSM −6.3% |
| 11/17(火) | WSJ が SEC の Nvidia 調査を報道(焦点不明)、FT が地域別売上の開示変更(シンガポールが内訳から消えた)を報道(R1 の記述)。引け後 Nvidia Q3 FY2027 決算 [N2] | NVDA −0.4% |
| 11/18(水) | Jefferies・Wells Fargo が NVDA 目標 $300→$250、Summit Insights が Buy→Hold [AM]。Anthropic が IPO を $83 で値決め(仮条件 $70〜78 超、9.8 億株)[X26〔検〕] | NVDA −2.9% |
| 11/19(木) | Anthropic 上場(ANT)、終値 $97.17(公開価格比 +17.1%)。カリフォルニア州司法長官が Nvidia に召喚状 [C2]。輸出規則が官報掲載・発効 [F1] | S&P500 −2.02%、NVDA −3.3% |
| 11/20(金) | Reuters の SEC 会計調査報道 [R1]、Cook 理事発言、Nasdaq-100 は場中に弱気相場入り [C2]。NVDA は 7 週連続の週間下落(2008 年以来の長さ)[C6] | 指数は M3。NVDA −14.0%、AVGO −12.2%、MU −13.9%、AMD −13.2%、ANT −8.5%、VRT −10.1%(固有材料なし [TR]) |
| 11/23(月) | 11/21〜22 の協議で復帰を決定、NYT が交際相手と中国国家安全部職員の接触を報道(CNBC 経由)[C3]。11/23 Huang 氏復帰を発表(8-K の報告日は 11/22、提出 11/23)[N3]。Megaspeed など 7 社のエンティティリスト追加が発効 [F2](公表は同日午後 [X4〔検〕])。Bernstein が NVDA を Outperform に戻す [AM] | S&P500 +4.73%、SOX +14.03%。NVDA +31.5%、MU +19.0%、TSM +14.1%、VRT +12.1%、CBRS +19.2% |
| 11/24(火) | エンティティリスト追加と BNP の MU 目標引下げ [X5〔検〕] で半導体反落(StockTitan は原因を特定せず [S2]) | SOX −7.88%、MU −11.0%、AMD −8.9%、NVDA −5.9%。KOSPI +6.32% |
| 11/25〜27 | 11/25 米国が 14 の国・地域への新関税を提案(予告文のみ、内容未確認)[S2]。11/27 は短縮取引で AI 株反発 | 11/25 SOX −0.65%、KOSPI −6.16%、SK hynix −11.1%。11/27 SOX +4.69%、ANT +11.0% |
| 11/30(月) | SK hynix 自社株買い倍増(35 万→70 万株)、MSCI 比率 4.49%→4.61% [X6〔検〕]。128Gb MLC NAND の 11 月契約価格 −8.0% [W1] | KOSPI +6.21%(5,221.17)、SK hynix +11.4%、ANT +15.9% |
| 12/1(火) | Nvidia–Cerebras 協業発表(金額の開示なし)[N6,X7]。Huang 氏が下院委員会の非公開聴取(予定として報道)[C3] | CBRS +17.3%、AEHR +16.5%、AMD +8.4%、SOX +4.71% |
| 12/2〜3 | 12/2 Nvidia 法務責任者 Teter 氏の聴取、12/3 Huang 氏が上院銀行委で証言 [C3]。12/3 Nvidia が過去の内部統制評価への非依拠を決定 [N4]。12/3 夜 WSJ の OpenAI 報道 [C5] | 12/3 SOX +3.90%、ANT +8.3% |
| 12/4(金) | Nvidia NT 10-Q 提出 [N4](EDGAR 受理は引け後の 16:45:13。場中は Semafor が遅延見込みを先行報道 [C4])。11 月雇用統計 −6 千人(予想 +8.6 万人)、失業率 4.0%。週間では主要指数ほぼ横ばい [C4] | S&P500 −1.47%、Nasdaq総合 −2.37%(24,186.78)、Dow −0.77%(50,760.79)、Nasdaq-100 −2.59%、SOX −6.40%。NVDA −7.81%、AVGO −7.82%、AMD −8.01%、MU −4.5%、CBRS −17.7%、MSFT −3.7%、ANT +4.1%。CoreWeave −12.23%、Nebius −11.49%、ARM −10.15% [C5]。KOSPI −5.01%(5,241.55)、SK hynix −6.3% [KT] |

## 2. レポートで引用する主要数値

指数(Yahoo、二次。式は 終値 ÷ 基準値 − 1)
- S&P500: 2025 年末 6,845.50 → 11/13 7,561.67(+10.46%)→ 12/4 7,297.07(+6.60%)。11/13→12/4 −3.50%。高値 7,818.93(10/6)比で 12/4 −6.67%、11/20(6,910.39)−11.62%。
- Nasdaq-100: 25,249.85 → 27,943.74(+10.67%)→ 26,895.39(+6.52%)。11/13→12/4 −3.75%。高値 31,224.47(10/6)比で 12/4 −13.86%、11/20(25,028.98)−19.84%(終値では −20% に届かず)。
- SOX: 7,083.13 → 10,146.32(+43.25%)→ 9,362.48(+32.18%)。11/13→12/4 −7.73%。高値 14,634.72(6/22)比で 12/4 −36.03%、11/20(8,408.59)−42.54%。11/3 10,600.40 → 11/5 9,011.14 は 2 日で −14.99%。
- Nasdaq総合: 11/13 25,136.27(年初来 +8.15%)→ 12/4 24,186.78(+4.07%)。11/13→12/4 −3.78%(年初来は再検証の計算値)。
- 11/20 までの週: S&P500 −8.61%(2025年4月以来)、Nasdaq総合 −10.02%(6 年超ぶり)[C2]。11 月月間: S&P500 −3.10%(3 か月連続安)、Nasdaq総合 −3.77%、Dow −1.83%。S&P500 と Nasdaq は 2008 年以来最悪の 11 月、S&P500 は 11/12〜11/20 に 7 日続落、Nvidia は S&P500 の約 6% [CH]。
- 米10年債(^TNX 終値): 2025 年末 4.16% → 10/5 5.31% → 11/13 5.15% → 11/20 4.91% → 12/4 5.02%。

個別株(price_data.md)
- NVDA: 11/6 $186.64 → 11/20 $125.53(−32.74%。CNBC の「約 33%」[C3] と一致)。11/13 $162.85 → 11/20 −22.92%。11/20→11/23 $165.05(+31.48%)→ 12/4 $138.81(−15.90%)。11/13→12/4 −14.76%。高値 $239.24(10/6)比 −41.98%。CNBC によれば 7 週の下落局面で −46%、時価総額 約 $2.6 兆減 [C6]。12/4 の出来高 3.289 億株は 3 か月平均 1.943 億株を 69.3% 上回る [MF]。
- 11/3→11/5 の 2 日間: VRT −25.10%、MU −23.24%、ETN −16.51%、AMD −16.43%、TSM −12.77%、AVGO −12.22%、NVDA −12.14%、MSFT +2.87%。SK hynix は 11/3→11/6 で −19.03%。
- 11/13→12/4: AMD −15.53%、NVDA −14.76%、MSFT −14.10%、TSM −10.11%、AVGO −8.60%、MU −6.58%、VRT −5.21%、CBRS −3.09%、ETN −2.89%、SK hynix +3.04%。
- CBRS: 12/1 +17.29%($99.56→$116.77)、12/4 −17.71%($128.03→$105.36)。12/4 終値は 12/1 の上昇分の 66.3% を失った水準((116.77−105.36)÷(116.77−99.56))。
- ANT: 公開価格 $83 → 11/19 $97.17(+17.07%)→ 11/24 $81.91(−1.31%、終値の安値)→ 12/4 $126.00(+51.81%)。

Nvidia 決算(一次、GAAP)[N2]
- Q3 FY2027(2026-10-25 終了): 売上 $115.8B(前期比 +20%、前年比 +103%)、データセンター売上 $107.6B(+110%、売上の 92.9%)、GAAP EPS $2.70。Q4 売上見通し $130.0B ±3%($126.1〜133.9B、中央値は前期比 +12.2%(130.0 ÷ 115.844 − 1))。

金融政策・マクロ
- FF 金利誘導目標 3.75〜4.00%。2026-09-16 に 0.25% 利上げ(12 対 0)[D1]、10/28 据え置き(10 対 2、Cook・Hammack 両氏が利上げを主張)[D2]。12/9 に 0.25% 利上げなら 4.00〜4.25%。CME FedWatch の確率は 94% 超(12/4)[C4]。
- 11 月非農業部門雇用者数 −6 千人(予想 +8.6 万人)、失業率 4.0% [C4]。

信用(Reuters、過去 3 か月のスプレッド拡大幅)[R2]
- 中央値: DC 関連債 +118bp、大手クラウド +18bp、半導体 +30bp。Oracle +178bp(Alphabet・Amazon・Meta・Microsoft は +15bp)。CoreWeave 無担保債 4 本 +557bp で利回り約 17.5%(Nvidia チップ担保融資の見込み 7〜7.5% との差は約 10pt)。Galaxy +290bp。主要半導体 5 社では Broadcom のスプレッドが最大(123bp)。
- 年初来の AI 関連債務発行 $500B 超。大手クラウドだけで $279B(2025 年通年の 2.5 倍超)。

メモリ価格
- NAND: 4Q26 契約価格の上昇見通しを +8〜13% に引下げ、1Q27 は 0〜−5%、2Q27 から全品目下落 [T1]。旧見通し +15〜20% は 24/7 Wall St. の記述のみ。128Gb MLC の 11 月契約価格は −8.0% の $28.20(23 か月ぶりの下落)、PC 向け DDR4 8Gb は +1.8% の $28(8 か月連続上昇)[W1。DRAMeXchange の原データは未確認]。
- DRAM: TrendForce 原文は「2H27 に横ばい、2028 年に下落。弱気シナリオは 4Q27 から下落」[T2]。汎用 DRAM 契約価格 4Q26 +10〜15%、1Q27 +3〜8% は EE Times Japan が TrendForce の数値として記載 [EE]。

OpenAI(WSJ 12/3 夜の報道。CNBC 経由、原文未確認)[C5]
- 11 月末の年換算売上 約 $50B、2 か月前(9 月末)とほぼ同じ、社内の Q4 目標を約 20% 下回る。CNBC の表現は「falling behind internal revenue targets」[C5]、「struggling to meet its internal revenue targets」[C4]。Q4 は未了なので「未達」と断定しない。

Anthropic の株式供給(株数は二次)
- IPO: $83 × 9.8 億株 = $81.34B(追加オプションを除く [X26〔検〕]。$83 と 9.8 億株は価格決定 FWP https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm 2026-11-18 で一次確認済み。追加オプション 1.47 億株の全量行使後は 11.27 億株・$93.54B、同時私募 約 $26.0B を含む総額は 約 $119.5B: facts_anthropic_openai.md)。
- ロックアップ解除の上限: 12/15 3.03 億、1/5 3.03 億、1/19 3.53 億、2/2 3.53 億、計 13.12 億株 [FW](ほかに 11/19 から最大 3.15 億株が売却可能で、これを含む 2/2 までの累計は最大 16.27 億株 = facts_anthropic_openai.md の「約 1.63B 株」)。12/4 終値 $126.00 で $165.3B、IPO 基本株数の 1.34 倍。日付は Pricing Date(11/18)の 27・48・62・76 日後で、比率は 6.0%・6.0%・7.0%・7.0% [A1]。
- 最終解除: 一部株主と創業者以外の役職員は Q1 2027 決算発表後 2 営業日目か 180 日目(2027-05-17)の早い方、完全希薄化の 0.5% 超の株主と共同創業者は Q3 2027 決算発表後 2 営業日目か 365 日目(2027-11-18)の早い方。同時私募の株式はロックアップ対象外 [A1。11/17 付 FWP の条件、424B4 本体は未確認]。主幹事は早期解除が可能 [FW]。

## 3. シナリオ分析の起点データ(産業・市場レベル)

1. 半導体指数の変動幅: SOX は 2026-06-22 の高値から 12/4 に −36.0%、年初来は +32.2%。1 日で −12.25%(11/5)、−10.73%(11/20)、+14.03%(11/23)(Yahoo、2 章)。
2. 単一企業への集中: Nvidia は S&P500 の約 6% [CH]。11/6→11/20 に NVDA −32.7%、復帰当日 +31.5% で、同日 TSM +14.1%、MU +19.0%、VRT +12.1% と供給網が連動(price_data.md)。
3. AI 半導体の需要実績: Nvidia Q3 FY2027 売上 $115.8B(前年比 +103%)、Q4 見通し $130.0B ±3% [N2]。
4. 周辺需要(二次): Vertiv Q3 売上 +61% $4.31B、GE Vernova 受注 $29B(+96%)・受注残 $197B、Eaton Q3 売上 +28% $8.9B [K1]。CoreWeave 受注残 $132.5B [X3〔検〕]。Broadcom の 8〜10 月期見通し 約 $34.8B(うち AI 半導体 $21.7B)、Micron の 9〜11 月期見通し $61.5B ± $1.5B [X12〔検〕]。
5. 大手クラウドの 2026 年設備投資(検索結果の要約が中心): Microsoft 暦年 約 $170B [X8]、Alphabet $195〜205B、Amazon 約 $220B [X9]、Meta $135〜145B [K1]。単純合計 $720〜740B。2027 年の市場予想は 4 社で約 $934.5B(中央値 $730B 比 +28%)、JPMorgan は上位 5 社で 2027 年 +44%、2028 年 +10% [X9,X10]。4 社とも 2027 年の金額は未提示、削減表明は確認できず。
6. 資金制約の兆候: Meta の Q3 FCF がマイナス [K1]。Microsoft は外部 GPU 容量の納入が 2027年1〜6月にずれ $5B 下方修正(FY27 Q1 設備投資 $45.2B、予想 $50.67B)[X8〔検〕]。CoreWeave は 2027 年まで無担保の追加借入を避ける方針 [R2]。
7. 信用市場と金利: AI 関連債務発行 年初来 $500B 超、DC 関連債 +118bp、CoreWeave 無担保債 利回り約 17.5% [R2]。FF 3.75〜4.00% で利上げ局面 [D1,D2]、米10年債 5.02%(12/4)(2 章)。
8. メモリ・サイクル: NAND は 11 月に契約価格が下落、2Q27 から全品目下落見通し [T1,W1]。DRAM は 2H27 横ばい、2028 年(弱気 4Q27)から下落 [T2]。BNP は 2027 年半ばからの供給過剰の可能性を指摘 [X5〔検〕]。一方 Samsung・SK hynix の 2027 年 HBM 供給は完売と報道、SanDisk は長期契約が FY2027 生産の約 50%、FY2028 の約 3 分の 2 をカバー [W1]。
9. 輸出規制: 2026-11-19 発効の暫定最終規則でインドネシア・マレーシア・シンガポール・タイ・ブラジル向け先端半導体に許可義務(審査は案件ごと [L1])、海外 DC 経由の遠隔利用を規制、米国本社企業向けは報告義務つきで除外、AI Diffusion Rule を正式撤回 [F1]。11/23 に Megaspeed など 7 社をエンティティリストに追加 [F2]。
10. DC 建設の政治リスク: 民主党が上下両院を獲得 [E1,E2]、Sanders 議員が全国モラトリアムを要求 [C1]、テキサス州知事当選者が DC 規制を公約 [E3,K1]。送電遅延で Edged Compute のシカゴ施設の開業が 2028 年にずれ、S&P が担保付債を BB+→BB に格下げ [R2]。
11. 最終需要の不確実性: OpenAI の年換算売上は 11 月末 約 $50B で 2 か月横ばい(WSJ、二次)[C5]。12/4 に CoreWeave −12.23%、Cerebras −17.7%、Microsoft −3.7%。
12. 新規株式の供給: Anthropic IPO $81.3B、12/15〜2/2 の 4 回で最大 13.12 億株のロックアップ解除(11/19 解除分の最大 3.15 億株は別)[FW]、最終解除は遅くとも 2027-05-17 と 2027-11-18 [A1](2 章)。
13. 関税: 2026-01-14 の布告で一部の先端演算チップに 232 条関税 25%(1/15 発効)、製造装置などへ広げる第 2 段階の勧告あり [X15〔検〕]。
14. 景気: 11 月雇用 −6 千人、失業率 4.0% [C4]。雇用の悪化と利上げが同時に進んでいる。

## 4. 分析材料

競争優位とその限界
- Nvidia の動きが市場全体を左右する一方、経営トップの問題が出た 11/9〜11/12 には資金が AMD・Broadcom へ移った(11/12 NVDA −4.3%、AVGO +5.5%、AMD +5.9%)。AVGO の 11/9 +8.8% に固有材料の報道は見つかっていない(第1次メモ、検索要約)。11/20 前後には Google と AMD による AI チップ競争への懸念も指摘された [HY]。
- 12/1 の Nvidia–Cerebras 協業は金額の開示がなく、CBRS は 12/4 に上昇分の 3 分の 2 を失った [X7〔検〕]。

顧客・供給者の集中
- OpenAI 依存: 12/4 の下げは Cerebras、CoreWeave、Microsoft など OpenAI 依存度の高い銘柄で大きい [C5]。
- Nvidia 依存: 11/20 と 11/23 に供給網銘柄が連動。Vertiv の 11/20 −10.1% は固有材料なし、同業 17 社すべて下落 [TR]。
- Megaspeed は Nvidia の顧客とされ、司法省が Nvidia チップの中国への横流し疑いで捜査中、Nvidia は 2025年6月に同社を販売禁止先にしたと報道 [X4〔検〕]。取締役会調査の対象(Huang 氏と同社元幹部の関係)でもある [N4]。

希薄化・需給
- Anthropic のロックアップ解除と私募株の扱い(2 章)[FW,A1]。
- Cerebras: 12/1 の役員 3 件の売却 計約 $22.2M、Culper Research の指摘を引いた法律事務所の調査告知(12/3)[X7〔検〕]。

財務の強さ
- 大手クラウドのスプレッド拡大は +15〜18bp にとどまり、Oracle +178bp、CoreWeave +557bp と差が開いた。Broadcom は半導体 5 社で最大の 123bp [R2]。Reuters 記事は起債の中止・延期には触れていない。

規制・統治リスク
- Nvidia の独立調査(11/8 開始、継続中)[N4]。対象は (1) Huang 氏と Megaspeed International Pte. Ltd. 元幹部との関係が米国法・行動規範・利益相反規程に違反したか、(2) Huang 氏の社員との関係に関する規程違反、(3) Ajay K. Puri 氏と Super Micro Computer の元営業幹部との関係、(4) 輸出管理規則違反の有無。
- 内部統制の重要な欠陥(複数。経営上層部が適切な tone at the top を示さなかった)。2026-01-25 時点の内部統制に関する経営者の結論、PwC の内部統制監査報告、FY2027 Q1・Q2 の開示統制の結論は非依拠。過去の連結財務諸表の虚偽表示には至っていない。延長期間内に 10-Q を提出する意向 [N4]。
- 当局(報道ベース): SEC の調査(WSJ 11/17、Reuters 11/20。SEC はコメント拒否)[R1]、カリフォルニア州司法長官の召喚状(11/19)[C2]、下院の聴取(12/1、12/2)と上院銀行委公聴会(12/3)[C3]、司法省の召喚状(見出しのみ)[X14〔検〕]。
- 復帰時の取締役会: 米政府高官から意見を受け、復帰は「poses no national security risk」と確信、調査は結論まで継続 [N3]。
- 輸出規制、DC 規制、関税(3 章 9、10、13)。

日付の決まった今後の予定
- 12/8〜9 FOMC(経済見通しつき)[D3]。
- 12/9(水)引け後 Broadcom Q4 FY2026 決算 [X18〔検〕]。同日が Nvidia 10-Q の延長期限(期末 10/25 + 40 日 = 12/4、+5 暦日 = 12/9。会社は日付を示していない)[N4]。
- 12/10 TSMC 11 月売上、米 11 月 CPI(予想 前年比 3.7〜3.8%)[X17〔検〕]。
- 12/15、2027-01-05、01-19、02-02 Anthropic ロックアップ解除 [FW,A1]。
- 12/17(木)引け後 Micron Q1 FY2027 決算(説明会 14:30 山岳部時間)[W1]。
- 2027-01-19 輸出規則の意見募集期限 [F1]。01-26〜27 FOMC [D3]。1 月に新議会とテキサス州新知事が就任、Eaton の Q4 決算は 2 月 [K1]。

## 5. 第1次メモからの訂正点

1. 利上げ局面の開始(M5、確度 高): メモは「12/9 が初回か未確認」。Fed 声明で 2026-09-16 に 3.75〜4.00% へ利上げ、10/28 据え置きと確認。12/9 は 2 回目 [D1,D2]。
2. NT 10-Q の調査対象(M4、確度 高): メモの「Huang 氏の社内規程違反の疑い」は不足。第一の対象は Huang 氏と Megaspeed 元幹部との関係。欠陥は複数形 [N4]。
3. 輸出規則の日付と範囲(M5、確度 11/19 は高、11/16 は中): 官報掲載・発効は 11/19 [F1]。本セッションで法律事務所 2 社の解説を開いたが、どちらも 11/19 の掲載・発効だけを記し、11/16 の発表日は書いていない [L1,L2]。L1 は 11/18 付で官報掲載より前なので、規則文が 11/19 より前に公表されていたことまでは裏づけられる(当方の推論)。規則は 5 か国の許可義務のほか、遠隔利用の規制、米国本社企業の除外、AI Diffusion Rule の撤回を含む。
4. WSJ の OpenAI 報道(M4・M5、確度 中): 「未達」→「達成に苦戦」。本セッションで CNBC の専用記事を開き、「11 月末の年換算売上 約 $50B、2 か月前とほぼ同じ、社内 Q4 目標を約 20% 下回る、報道は 12/3(木)夜」と確認 [C5]。メモの「11 月の収益が目標を約 20% 下回った」は、年換算売上と Q4 目標の比較に改める。
5. SEC 調査の初報(M3、確度 高): 11/17 に WSJ が先行報道。11/20 の Reuters は「会計が焦点」が新情報 [R1]。タイムラインに 11/17 を追加。
6. Mag 7 の $900B(M1、確度 高): 「最後の 1 時間で失った」→「最後の 1 時間に入る時点での当日の下落額」[C1]。
7. VIX と 10 年債(M3、確度 高。終値は Yahoo で中): 32.27 は場中 12:55 ET の値で終値は 35.89(高値 40.03)。4.989% は早朝の値で終値は 4.91% [C2]。
8. Anthropic ロックアップ(M6、確度 中): 12/15 最大 3.03 億株と 2/2 最大 3.53 億株を追加、4 日程の合計は最大 13.12 億株 [FW]。最終期限は本セッションで FWP を開き、対象者により 180 日目(2027-05-17)と 365 日目(2027-11-18)の 2 種類があると確認。二次情報の食い違いはこの違いによる [A1]。
9. 軽微: Reuters の信用記事は起債の中止・延期に触れていない(「報告なし」ではない)[R2]。エンティティリストの官報本文は Nvidia・Alibaba・中国に言及せず、対象は EAR 全品目 [F2]。KOSPI の連騰は Yahoo では 6 営業日(Korea Times は 7 日)[KT]。
10. 裏づけが強まった点: Nvidia Q3 決算の数値は一次資料で確認 [N2]。Reuters の SEC 報道は転載で原文を確認 [R1]。NVDA の「7 週連続の週間下落、2008 年以来」[C6] と Semafor の 10-Q 遅延報道 [C4] は本セッションで CNBC を開いて確認(11/13 時点の「6 週連続」は C6 からの逆算)。

## 6. 不明・未確認

未解決
- BIS の規則発表日が 11/16 であること(検索要約のみ)。意見募集期限は官報と L1 が 2027-01-19、L2 は 2027-01-18。
- Hinojosa 氏の「DC 新規認可の停止」公約は TIKR のみ。KSAT は「DC の規制を議会に迫る」とするだけ [E3,K1]。
- NVDA +31.48% が「過去 3 番目、2003年5月以来」[X19〔検〕] は出典未読。
- Fed 議長名(第1次メモは Warsh)、12/10 の TSMC 月次売上と CPI、Broadcom IR の本文は未確認。
- 11/25 の新関税提案の内容。ANT の 11/30 +15.9% の原因。AEHR の 12/1 +16.5% は、同日発表の OpenLight Photonics からの FOX-XP 量産セル初受注が材料(facts_camt_acmr_aehr_soph.md。会社リリースの転載 https://www.valuethemarkets.com/news/press-releases/aehr-test-systems-receives-first-fox-xp-production-wafer-lev 2026-12-01、二次。整合性監査 2026-12-06 で追記)。SK hynix の 11/25 −11.1% の直接の説明(前日の MU 安の時差反映という推論のみ)。

二次情報のみ
- WSJ・Semafor・NYT・FT の原文(CNBC・Reuters 経由)。OpenAI の数字に一次情報はない。
- AMD(Oppenheimer、Google Cloud)、CoreWeave 受注残、BNP の Micron 目標、SK hynix の自社株買い・MSCI、Nvidia–Cerebras 協業の本文、Cerebras の役員売却は再検証でも未読。
- 大手クラウドの設備投資(再確認できたのは Meta の $135〜145B のみ)。Amazon の「約 $220B」は本シートでは出所が弱い。ただし facts_vertiv_eaton_alphabet_amazon.md が Amazon 約 $220B(現金ベース、Q3 リリース 2026-10-29)、Alphabet $195〜205B(Q3 リリース・説明会 2026-10-28)、Microsoft 暦年 約 $170B(説明会記録 2026-10-28)、Meta $135〜145B(Q3 リリース 2026-10-21)を会社資料で確認しており、4 社の数値は同シートの出典を使う(整合性監査 2026-12-06)。
- 232 条関税、司法省の召喚状、Anthropic のロックアップ株数(424B4 本体は未確認)、DRAMeXchange の 11 月契約価格、DRAM の +10〜15%/+3〜8% の原表。
- 指数は Yahoo の同一 API を 2 回取得した照合で、公式値とは未照合。
- 不採用: 「12/2 に SK hynix −7%(DRAM 価格カルテル訴訟)」は KRX 終値(+2.5%)と合わない。「11/20 の Nvidia 予想 PER 約 8.4 倍、AMD 29 倍」[HY] は算出根拠が不明。
