# 市場タイムライン(2026-11-02〜12-04)とAIインフラ投資サイクルの現況(2026-12-06時点)

調査日: 2026-12-06(日)。直近の米国市場終値は 2026-12-04(金)。
- 個別株の終値・騰落率はすべて「Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md」。
- 指数(^GSPC, ^NDX, ^SOX, ^IXIC, ^TNX, ^KS11)は同じ Yahoo Finance chart API を 2026-12-06 に追加取得して計算(二次データ。取引所・指数算出会社の公式値とは未照合。S&P500 と Nasdaq総合の値は CNBC の記事記載値と一致)。
- 出典の後ろの記号: 【開】= ページを開いて確認、【検】= 検索結果の要約・見出しのみ(本文未確認、確度は一段低い)。
- M1〜M6 はいずれも「主張の正誤判定」ではなく背景情報の収集なので、判定はすべて「分析材料」。

| ID | PDFの主張 | 判定(11/13時点) | 確認できた事実 | その後の変化(〜12/6) | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|---|
| M1 | (主張ではなく背景)11/4〜11/5の急落の原因 | 分析材料 | 引き金は 11/3 米中間選挙。民主党が上下両院を制し、データセンター(DC)建設への規制・反発で AI 投資が減速するとの懸念。11/4 は電力・冷却株(VRT −12.9%、ETN −9.9%)が先に下げ、11/5 に全面安(S&P500 −4.36% 7,353.73、Nasdaq総合 −5.52% 24,315.00、Nasdaq-100 −6.36%、SOX −12.25%)。個別企業の悪材料ではない(Qualcomm の弱い見通しを除く) | DC 規制懸念はその後も残る(新議会とテキサス州新知事の就任は 2027年1月)。11/13 以降は Nvidia 固有の問題が主役に交代 | https://www.cnbc.com/2026/11/04/stock-market-today-live-updates.html 【開】 | 2026-11-05 | 二次 |
| M2 | (背景)11/6〜11/11 の反発の原因 | 分析材料 | 主因は急落後の自律反発(SOX 11/6 +4.21%、11/9 +6.85%、11/11 +5.66%)。個別材料は AMD=Oppenheimer の格上げ(目標 $600)と Google Cloud 採用(11/9)、MU=CoreWeave 決算(受注残 $132.5B、11/11)。AVGO の 11/9 +8.8% は固有材料なし。NVDA は 11/8 の取締役会調査公表で逆行安(11/9 −4.3%、11/10 −5.5%)、競合へ資金移動 | 反発は 11/12 で終了。11/13 の SOX は −3.43%、11/20 までに再び急落 | https://www.fool.com/coverage/stock-market-today/2026/11/09/stock-market-today-nov-9-amd-jumps-on-oppenheimer-upgrade-and-google-cloud-chip-selection/ 【検】 | 2026-11-09 | 二次 |
| M3 | (背景)11/20 急落と 11/23 急騰の原因 | 分析材料 | 11/20: ①「SEC が Nvidia の会計問題の可能性を調べている」との Reuters 報道、② 11/12 の Huang CEO 辞任後の不信、③ 11/19 上場の Anthropic(ANT)が翌日 −8.5%、④ 利上げ懸念。NVDA −14.0%、S&P500 −3.70%(6,910.39)、Nasdaq-100 −5.61%、SOX −10.73%。11/23: Nvidia 取締役会が全会一致で Huang を CEO に即日復帰(8-K、Item 5.02)。NVDA +31.5%、S&P500 +4.73%、SOX +14.03% | 復帰後も調査は継続。12/4 に 10-Q 提出遅延(NT 10-Q)と内部統制の重要な欠陥を開示。NVDA は 12/4 終値 $138.81 で 11/23 終値 $165.05 から −15.9% | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm 【開】 | 2026-11-23 | 一次 |
| M4 | (背景)11/24〜25 の軟調、11/30〜12/1 の上昇、12/4 の下落の原因 | 分析材料 | 11/24: 商務省が Nvidia 顧客 Megaspeed など 7 社をエンティティリストに追加(公表は 11/23 午後)、BNP Paribas が MU 目標株価を $1,700→$775。11/30: SK hynix が自社株買いを倍増、MSCI 組入比率引上げで +11.4%。12/1: Nvidia と Cerebras の協業発表で CBRS +17.3%。12/4: Nvidia が NT 10-Q を提出(内部統制の重要な欠陥、PwC の内部統制監査報告に依拠不可)、WSJ「OpenAI が社内の Q4 収益目標に未達」報道、11月雇用統計 −6千人。NVDA −7.8%、SOX −6.40%、CBRS −17.7% | (この ID 自体が 11/14 以降の出来事) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm 【開】 | 2026-12-04 | 一次 |
| M5 | (背景)セクター・マクロ環境(12/6 時点) | 分析材料 | 指数: S&P500 11/13 7,561.67(年初来 +10.5%)→12/4 7,297.07(+6.6%)。Nasdaq-100 27,943.74(+10.7%)→26,895.39(+6.5%)。SOX 10,146.32(+43.2%)→9,362.48(+32.2%)。米10年債 5.15%→5.02%。FF 金利 3.75〜4.00%、12/9 に利上げ見込み。設備投資の削減表明は確認できず(Microsoft の暦年2026 $175B→$170B は納入遅延)。DRAM 契約価格は上昇鈍化(4Q26 +10〜15%→1Q27 +3〜8%)、NAND は下落開始。AI 関連債は DC・ネオクラウドで急拡大(CoreWeave 無担保債 +557bp、利回り約 17.5%) | 11/13 比で S&P500 −3.5%、Nasdaq-100 −3.8%、SOX −7.7% | https://www.aol.com/articles/analysis-ai-debt-selloff-exposes-050257000.html 【開】(Reuters 配信記事) | 2026-12-02 | 二次 |
| M6 | (背景)12/6 から 8 週間の予定 | 分析材料 | 12/8〜9 FOMC(12/9 結果)、12/9 Broadcom 決算(引け後)、12/9 頃 Nvidia 10-Q の延長期限、12/10 TSMC 11月売上と米 11月 CPI、12/15 Anthropic 最初のロックアップ解除、12/17 Micron 決算、2027-01-05・01-19 Anthropic の大口解除、1月 新議会・テキサス州新知事就任 | (予定のため該当なし) | https://www.chase.com/personal/investments/learning-and-insights/article/november-2026-stock-market-recap 【開】 | 2026-12 初旬(記事に日付表示なし、11月の月次総括) | 二次 |

## 全体タイムライン(日付順)

| 日付 | 出来事(確認済みの事実) | 主な値動き(終値ベース) | 出典 |
|---|---|---|---|
| 10/6 | S&P500・Nasdaq-100・NVDA が年内の終値高値(7,818.93 / 31,224.47 / $239.24) | — | Yahoo API |
| 10/15 | AI 資金調達への懸念で世界的なハイテク安、メモリ株は中国と 2029 年の供給過剰懸念で下落(CNBC 見出し) | — | https://www.cnbc.com/2026/10/15/sk-hynix-samsung-softbank-stocks-asia-tech-rout-ai-funding-worries.html 【検】 |
| 10/21 | Meta Q3 決算。FCF がマイナスに転じ、2026 年設備投資の下限を引き上げ $135〜145B に | 10/22 ETN −6% | https://www.tikr.com/blog/eaton-lost-23-in-a-month-rbc-sees-58-upside-from-here 【開】 |
| 10/28 | Microsoft が暦年 2026 の設備投資見通しを約 $175B→約 $170B に(外部事業者の GPU 納入が 2027年1〜6月にずれ込み)。Vertiv Q3 売上 +61% の $4.31B | — | https://www.supercomputing.news/ai/microsoft-capex-third-party-gpu-delivery-risk 【検】、TIKR 上記【開】 |
| 11/3(火) | 米中間選挙。Eaton Q3 決算(売上 +28% の $8.9B、調整後 EPS $3.68、通期 EPS $13.70〜13.80) | ETN +7.0%、AEHR +26.5% | TIKR 上記【開】 |
| 11/4(水) | 民主党が上下両院を制したことが判明。テキサス州知事当選者 Gina Hinojosa が「新ルール成立まで DC 新規認可を停止」と公約 | VRT −12.9%、ETN −9.9%、CAMT −9.7%。一方 S&P500 +1.58%、MSFT +6.7%、AMZN +6.1% | TIKR 上記【開】、Yahoo API |
| 11/5(木) | DC 建設減速懸念で AI・半導体が全面安。Sanders 上院議員が全国的な DC モラトリアムを要求。Qualcomm は弱い見通しで −9% | S&P500 −4.36%、Nasdaq総合 −5.52%、Nasdaq-100 −6.36%、SOX −12.25%。NVDA −9.3%、AMD −17.3%、MU −17.5%、TSM −10.8%、AVGO −10.4%、VRT −14.0%、AAOI −20.9%。KOSPI −5.28%、SK hynix −9.5% | https://www.cnbc.com/2026/11/04/stock-market-today-live-updates.html 【開】 |
| 11/6(金) | 米国は小反発。韓国は前日の米国安を受けて続落 | SOX +4.21%、AMD +11.0%。KOSPI −6.02%、SK hynix −10.4% | Yahoo API |
| 11/8(日) | Nvidia 取締役会が Huang 氏に対する独立調査を開始(NT 10-Q に明記)。CNBC は同日 Huang 氏が不倫関係を認めたと報道 | — | NT 10-Q【開】、https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html 【開】 |
| 11/9(月) | AMD を Oppenheimer が格上げ(目標 $600)、Google Cloud が AMD チップ採用。Broadcom が決算日(12/9)を確定 | S&P500 +2.35%、SOX +6.85%。AMD +13.3%、AVGO +8.8%、VRT +9.6%。NVDA −4.3% | Fool 記事【検】 |
| 11/10(火) | Nvidia 取締役会が独立委員会を設置し Wachtell Lipton を起用(CNBC) | NVDA −5.5% | CNBC 11/23 記事【開】 |
| 11/11(水) | CoreWeave 決算(受注残 $132.5B)。引け後 Bernstein が NVDA を格下げ(目標 $400→$200) | SOX +5.66%、MU +11.9%、AAOI +15.6% | https://www.tikr.com/blog/micron-jumps-12-as-coreweaves-breakout-quarter-revives-the-memory-trade 【検】 |
| 11/12(木) | Nvidia が Huang 氏の社長・CEO・取締役の即時辞任を発表。CFO Colette Kress が暫定 CEO(8-K、Item 5.02) | NVDA 寄り付き −14%→終値 −4.3%($166.19)。AVGO +5.5%、AMD +5.9% | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm 【開】 |
| 11/13(金) | **PDF の株価基準日**。NVDA は 6 週連続の週間下落 | NVDA −2.0%($162.85)、AMD −8.8%、SOX −3.43% | Yahoo API |
| 11/16(月) | 先端 AI チップのインドネシア・マレーシア・シンガポール・タイ・ブラジル向け出荷に許可を義務づける規則が公表(検索要約) | NVDA −4.1%、TSM −6.3% | https://www.technology.org/2026/11/25/megaspeed-entity-list-alibaba-apex-nvidia-chip-diversion/ 【検】 |
| 11/17(火) | 引け後 Nvidia Q3 FY2027 決算(8-K Item 2.02)。売上 $115.8B(前年比 +103%)、Q4 売上見通し $130.0B ±3% | — | https://admiralmarkets.com/analytics/traders-blog/why-is-nvidia-stock-down-november-2026 【開】(8-K の存在は EDGAR で確認、数値は二次) |
| 11/18(水) | Jefferies・Wells Fargo が NVDA 目標 $300→$250、Summit Insights が Buy→Hold。Anthropic が IPO を $83 で値決め(仮条件 $70〜78 を上回る、9.8 億株) | NVDA −2.9% | admiralmarkets 上記【開】、https://admiralmarkets.com/analytics/traders-blog/anthropic-stock-ant-first-day-trading 【検】 |
| 11/19(木) | Anthropic が Nasdaq 上場(ANT)。始値 $111.50、終値 $97.17(公開価格比 +17%)。カリフォルニア州司法長官が Nvidia に召喚状(先端チップの中国流入の有無) | S&P500 −2.02%、NVDA −3.3% | CNBC 11/20 記事【開】 |
| 11/20(金) | Reuters「SEC が Nvidia の会計問題の可能性を調査」。Fed の Cook 理事が追加利上げに言及。VIX 32.27 | S&P500 −3.70%(6,910.39)、Nasdaq総合 −5.28%、Nasdaq-100 −5.61%、SOX −10.73%。NVDA −14.0%($125.53)、AVGO −12.2%、MU −13.9%、AMD −13.2%、ANT −8.5% | https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html 【開】 |
| 11/21〜22 | Huang 氏と取締役会が協議、11/22 に復帰を決定(CNBC)。NYT が交際相手と中国国家安全部職員の接触を報道(CNBC 経由) | — | CNBC 11/23 記事【開】 |
| 11/23(月) | Nvidia が Huang 氏の社長・CEO・取締役への復帰を発表(全会一致、即日)。午後、商務省が Megaspeed など 7 社をエンティティリストに追加と公表。Bernstein が NVDA を再び Outperform に | S&P500 +4.73%、Nasdaq総合 +6.51%、SOX +14.03%。NVDA +31.5%($165.05)、MU +19.0%、TSM +14.1%、VRT +12.1%、CBRS +19.2% | 8-K EX-99.1【開】、https://www.semafor.com/article/11/23/2026/commerce-to-add-megaspeed-to-trade-blacklist 【検】 |
| 11/24(火) | エンティティリスト追加を受け半導体が反落。BNP Paribas が MU 目標を $1,700→$775(2027年半ばからのメモリ供給過剰の可能性) | SOX −7.88%、MU −11.0%、AMD −8.9%、NVDA −5.9% | https://admiralmarkets.com/analytics/traders-blog/micron-stock-downgrade-bnp-paribas-775-target 【検】 |
| 11/25(水) | 米国が 14 の国・地域への新関税を提案(詳細未確認)。Nasdaq-100 が場中に高値から −20% に接近(Reuters、検索要約) | SOX −0.65%。KOSPI −6.16%、SK hynix −11.1% | https://www.stocktitan.net/articles/stock-market-today-live-november-24-2026 【開】(予告文のみ) |
| 11/27(金) | 感謝祭翌日の短縮取引で AI 株が反発 | SOX +4.69%、ANT +11.0% | Yahoo API |
| 11/30(月) | SK hynix が当日の自社株買いを 35 万株→70 万株に倍増。MSCI が新興国指数の組入比率を 4.49%→4.61% に。128Gb MLC NAND の 11 月契約価格が −8.0%(23 か月ぶりの下落) | KOSPI +6.21%(5,221.17)、SK hynix +11.4%、ANT +15.9% | https://www.gurufocus.com/news/9230136/sk-hynix-stocks-soar-1144-as-buyback-doubles-and-seoul-rallies 【検】 |
| 12/1(火) | Nvidia と Cerebras が協業を発表(金額の開示なし)。Huang 氏が下院委員会の非公開聴取(予定) | CBRS +17.3%、AEHR +16.5%、AMD +8.4%、SOX +4.71% | https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference 【開: 一覧ページで見出しと日付を確認】 |
| 12/3(木) | Huang 氏が上院銀行委員会で公開証言(予定どおりと報道)。Nvidia が同日、過去の内部統制評価に依拠すべきでないと決定(NT 10-Q 記載) | SOX +3.90%、ANT +8.3% | NT 10-Q【開】 |
| 12/4(金) | Nvidia が NT 10-Q 提出。WSJ「OpenAI が Q4 の社内収益目標に未達」。11 月雇用統計 −6 千人(予想 +8.6 万人)、失業率 4.0% | S&P500 −1.47%(7,297.07)、Nasdaq総合 −2.37%、Nasdaq-100 −2.59%、SOX −6.40%。NVDA −7.8%、AVGO −7.8%、AMD −8.0%、CBRS −17.7%、MSFT −3.7%。KOSPI −5.01%、SK hynix −6.3% | https://cnbc.com/2026/12/03/stock-market-today-live-updates.html 【開】 |

## M1: 2026-11-04〜11-05 の急落は何が引き金か

### Takeaway
引き金は 11/3 の米中間選挙の結果(民主党が上下両院を獲得)で、データセンター建設への規制強化・地元の反発で AI 設備投資が減速するという政治リスクが一気に織り込まれた。企業業績の悪化ではなく、直前の Eaton・Vertiv の決算はむしろ好調だった。

### Cited Findings
- 11/5 の終値: S&P500 −4.36% の 7,353.73、Nasdaq総合 −5.52% の 24,315.00、Dow −1,833.06 ドル(−3.44%)の 51,523.06。CNBC は原因を「データセンター建設の減速懸念でハイテク株から資金が逃げた」とし、中間選挙での民主党の議会制覇と州知事選の結果に結びつけている — [CNBC 2026-11-05](https://www.cnbc.com/2026/11/04/stock-market-today-live-updates.html)【開】
- 同記事: Sanders 上院議員が全国的なデータセンター・モラトリアムを要求。Qualcomm は決算は予想超えだが見通しが弱く −9%。Mag 7 は最後の 1 時間で合計約 $900B の時価総額を失い、うち Nvidia が約 $374B — [CNBC 2026-11-05](https://www.cnbc.com/2026/11/04/stock-market-today-live-updates.html)【開】
- 「民主党の勝利でデータセンター向け AI 支出が減速する懸念」「複数州の選挙結果を受けたデータセンターへの反発を警戒」。MU 終値 $656.39(−17.46%)、AMD $404.40(−17.26%)。いずれも個別材料の記載なし。QQQ −6.49% — [StockTitan 2026-11-05](https://www.stocktitan.net/articles/stock-market-today-live-november-5-2026)【開】
- 11/4 の Eaton −10% は中間選挙結果と、テキサス州知事当選者 Gina Hinojosa の「議会が新ルールを通すまで DC の新規認可を停止する」公約が原因とされる。Eaton は前日 11/3 に Q3 決算(売上 +28% の $8.9B、調整後 EPS $3.68、通期 EPS 見通し $13.70〜13.80 に引き上げ)で +7% だった。同日 RBC は目標株価を $526→$539 に引き上げ(Outperform 維持) — [TIKR(日付は 11/6 終値を基準に記述)](https://www.tikr.com/blog/eaton-lost-23-in-a-month-rbc-sees-58-upside-from-here)【開】
- Vertiv は 11/5 に −14.0%。当日 Vertiv からの発表・決算・提出書類はなかった — [Trefis 2026-11-06](https://www.trefis.com/stock/vrt/articles/623340/what-is-behind-the-drop-in-vertiv-stock/2026-11-06)【検】
- 指数(Yahoo API、2026-12-06 取得): 11/4 S&P500 +1.58%、SOX −3.13%。11/5 Nasdaq-100 −6.36%(26,629.81)、SOX −12.25%(9,011.14)。KOSPI 11/5 −5.28%、11/6 −6.02% — price_data.md と同じ取得元
- 韓国: SK hynix は 11/5 に約 −9%、KOSPI −5.28%。「民主党議会がデータセンターに厳しい制限を課す懸念」 — [StockTitan 2026-11-05](https://www.stocktitan.net/articles/stock-market-today-live-november-5-2026)【開】(同記事は −9.03% と記載、Yahoo 終値では −9.5%)

### Inferences
- 11/4 は S&P500 が上昇し MSFT +6.7%、AMZN +6.1% だった一方で電力・冷却株だけが急落している。「DC 建設が減速すれば大手クラウドの資金負担は軽くなるが、設備の納入業者には逆風」という選別が先に起き、翌 11/5 に半導体全体へ売りが広がったと読める(StockTitan も「AI 減速は最大手に有利と見られた」と記述)。
- SK hynix の 11/6 −10.4% は、前日の米国市場の全面安(SOX −12.25%)を時差で織り込んだものとみるのが自然(個別材料の報道は見つからず)。
- 10 月から下落基調だった(10/6 が指数の高値、10/15 に AI 資金調達懸念、10/21 に Meta の FCF マイナス転落)ところへ政治リスクが重なった。

### Gaps
- 11/4 当日の市況記事(CNBC 等)は開いていない。Vertiv −12.9% の一次的な説明は TIKR と検索要約に依拠。
- テキサス州知事当選者の公約の一次情報(本人の声明)は未確認。
- SOX の公式終値(Nasdaq 公表値)とは未照合。

## M2: 2026-11-06〜11-11 の反発は何が支えたか

### Takeaway
基本は急落後の買い戻しで、そこに AMD の格上げと Google Cloud 採用、CoreWeave の好決算という個別材料が加わった。Nvidia だけは 11/8 に始まった経営トップの問題で逆行安となり、資金が AMD・Broadcom に移った。

### Cited Findings
- 11/9: AMD 終値 $508.58(+13.26%)。Oppenheimer が Outperform に格上げ(目標 $600)、Google Cloud が AMD チップを採用 — [Motley Fool 2026-11-09](https://www.fool.com/coverage/stock-market-today/2026/11/09/stock-market-today-nov-9-amd-jumps-on-oppenheimer-upgrade-and-google-cloud-chip-selection/)【検】
- AMD は 11/6 にも材料なしで +10.9% しており、上昇の大半は反発買い。Broadcom は新しい材料なし。「半導体株は前週の急落の 5 分の 3 を取り戻した」 — [Quantisnow](https://www.quantisnow.com/articles/chip-rebound-mostly-bounce-amd-jumped-before-oppenheimer-upgrade-broadcom-no-news)【検】
- 11/11: Micron +11.9%($811.30)。CoreWeave の好決算と受注残 $132.5B が AI 支出への不安を和らげた。Micron 自身の発表はなし — [TIKR](https://www.tikr.com/blog/micron-jumps-12-as-coreweaves-breakout-quarter-revives-the-memory-trade)【検】、[Trefis 2026-11-12](https://www.trefis.com/stock/mu/articles/624709/why-is-micron-stock-going-up/2026-11-12)【検】
- Nvidia: 11/8(日)に取締役会が独立調査を公表、11/9 −4.27%、11/10 −5.47%。11/11 引け後に Bernstein が Outperform→Market Perform、目標 $400→$200 — [Admiral Markets](https://admiralmarkets.com/analytics/traders-blog/why-is-nvidia-stock-down-november-2026)【開】
- 11/12 は Huang 氏辞任で「Nvidia の競合へ資金が移動」、Broadcom +5%、AMD +7%(場中) — [Rolling Out 2026-11-12](https://rollingout.com/2026/11/12/broadcom-amd-rise-nvidia-huang/)【検】
- 指数(Yahoo API): SOX 11/6 +4.21%、11/9 +6.85%、11/11 +5.66%(10,564.11)。S&P500 11/9 +2.35%、11/11 +1.31%。11/13 は SOX −3.43%。

### Inferences
- AVGO の 11/9 +8.8% と VRT の +9.6% は固有材料のない反発で、11/5 の下げ(−10.4%、−14.0%)の一部を戻しただけ。
- 11/13 時点(PDF の基準日)の株価は「選挙ショックからの反発が一巡し、Nvidia の CEO 辞任(11/12)直後」という位置にある。SOX は 11/3 の 10,600 に対し 11/13 は 10,146 で、選挙前の水準をまだ下回っていた。

### Gaps
- Fool・TIKR・Quantisnow の本文は開いていない(検索要約のみ)。Google Cloud の採用内容(製品・規模)は未確認。
- CoreWeave の受注残 $132.5B は同社の一次資料で未確認。

## M3: 2026-11-20 の急落と 11-23 の急騰の引き金

### Takeaway
どちらも Nvidia の経営トップをめぐる事件が中心。11/20 は Huang 氏辞任後の不信に「SEC が会計問題を調査」という Reuters 報道が重なって NVDA が −14.0%、11/23 は取締役会が Huang 氏を CEO に復帰させたことで +31.5% となった(一次資料は 11/12 と 11/23 の 8-K)。

### Cited Findings
- 【一次】11/12 付プレスリリース(8-K EX-99.1、提出 2026-11-12、報告対象日 11/11): 「Jensen Huang has resigned as President, Chief Executive Officer, and a member of the Board, effective immediately.」Colette Kress が暫定 CEO。辞任理由と調査への言及はなし。Q3 決算は 11/17 に発表と記載 — [SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm)【開】
- 【一次】11/23 付プレスリリース(8-K EX-99.1、提出 2026-11-23、報告対象日 11/22): 「effective immediately, Jensen Huang has been reinstated as President and Chief Executive Officer, and as a member of the Board」「The Board of Directors voted unanimously」「the Board received input from senior levels of the United States government」「Mr. Huang's reinstatement poses no national security risk.」「the committee's investigation will proceed to conclusion」 — [SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm)【開】
- 【一次】Nvidia の 8-K 提出日: 2026-11-12(Item 5.02, 9.01)、11-17(Item 2.02, 9.01)、11-23(Item 5.02, 9.01) — [SEC EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001045810&type=8-K&dateb=&owner=include&count=10)【開】
- 経緯(CNBC): 11/8 に Huang 氏が不倫関係を認める → 11/10 取締役会が独立委員会を設置し Wachtell Lipton を起用(機密・国家安全保障への影響も調査対象)→ 辞任 → 取締役会は数週間「復帰は検討していない」としていたが 11/21〜22 の協議で復帰決定。NYT は交際相手が中国国家安全部の職員と接触していたと報道。株価は 11/8 から復帰までに約 33% 下落 — [CNBC 2026-11-23](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html)【開】(同記事の要点欄は辞任日を 11/13 とするが、一次資料は 11/12)
- 11/20 の市況: S&P500 −3.7% の 6,910.39、Nasdaq総合 −5.28% の 22,617.73(年初来マイナス圏)、Dow −949.73 ドル(−1.93%)の 48,147.33、Nasdaq-100 は −5.6% で場中に弱気相場入り。週間では Nasdaq 約 −10%(6 年超ぶり)、S&P500 −8.6%(2025年4月以来)。原因として挙げられたのは、Anthropic の IPO が「AI 相場を再点火するどころか利益確定を誘った」こと(ANT は +17% の初日の後 −8.5%)、Reuters の「SEC が Nvidia の会計問題の可能性を調べている」との報道、Huang 氏の退任と中間選挙、設備投資の伸びの鈍化の兆し、Fed の追加利上げ懸念(Cook 理事の発言)。VIX は場中 32.27。10 年債利回りは 4.989% に低下 — [CNBC 2026-11-20](https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html)【開】
- 同記事: カリフォルニア州司法長官が 11/19 に召喚状を出し、Nvidia の先端チップが中国に渡ったかを調査 — 同上【開】
- 11/17 引け後の Q3 FY2027 決算: 売上 $115.8B(前年比 +103%)、Q4 売上見通し $130.0B(±3%)。11/18 に Jefferies と Wells Fargo が目標 $300→$250、Summit Insights が Buy→Hold。11/20 終値 $125.53(−14.01%)、週間 −22.9%、7 週連続下落。11/23 に Bernstein が Outperform に再格上げ — [Admiral Markets](https://admiralmarkets.com/analytics/traders-blog/why-is-nvidia-stock-down-november-2026)【開】
- 「予想を上回る決算でも売りは止まらなかった」。Google と AMD による AI チップ競争への懸念も指摘。11/20 時点で Nvidia の予想 PER は約 8.4 倍、AMD は 29 倍と記載(算出根拠は未確認) — [hyper.ai(CNBC 記事の転載系)](https://hyper.ai/en/stories/c3ef67752481b1d4f28994c3f06506e7)【開】
- 11/23 の市況: NVDA は +33% で寄り付き +31.48% の $165.05 で終了(過去 3 番目の上昇率、2003年5月以来)。S&P500 +4.7%、Nasdaq +6.5% — [Yahoo Finance ライブ 2026-11-23](https://finance.yahoo.com/markets/live/stock-market-today-monday-november-23-dow-sp-500-nasdaq-surge-after-nvidia-reinstates-jensen-huang-182039397.html)【検】、[Chase 11月総括](https://www.chase.com/personal/investments/learning-and-insights/article/november-2026-stock-market-recap)【開】
- Bloomberg は Nvidia の +31% が Russell 1000 Growth 指数の上昇の 5 分の 2 超を占めたと報道 — [Bloomberg 2026-11-23](https://www.bloomberg.com/news/articles/2026-11-23/nvidia-s-comeback-exposes-the-trap-gripping-stock-investors)【検】
- Vertiv の 11/20 −10.1% は固有材料なし(前日に Solenis との提携発表はあったが決算・提出書類なし)。同業 17 社すべてが下落、Bloom Energy −15.3%。11/23 は Huang 氏復帰で反発 — [Trefis 2026-11-23](https://www.trefis.com/stock/vrt/articles/627712/what-is-behind-the-fall-in-vertiv-stock/2026-11-23)【開】

### Inferences
- 11/20 の下げは「業績」ではなく「統治・法的リスク」と「需給(超大型 IPO による資金吸収)」と「金利」の複合。Nvidia の決算自体は売上 +103% で、11/23 の +31.5% は 11/20 までに織り込んだ経営空白リスクの巻き戻しと解釈できる。
- TSM(+14.1%)、MU(+19.0%)、VRT(+12.1%)など Nvidia の供給網・周辺銘柄が 11/23 に連れ高したのは、Nvidia の製品計画と発注の継続性への安心感による(固有材料の報道は見当たらない)。
- NVDA は 11/23 の急騰後も 11/6 終値 $186.64 を回復していない(12/4 $138.81)。復帰で解決したのは「経営空白」だけで、調査・輸出規制・会計の問題は残った。

### Gaps
- Reuters の「SEC が会計問題を調査」報道の原文は未確認(CNBC と転載記事経由)。SEC・Nvidia の公式確認はない。
- Nvidia Q3 決算の数値は 8-K(2026-11-17)の添付資料を直接開いておらず、二次情報。Kress 氏の「来年度売上 +75% 成長」発言は検索要約のみ。
- Huang 氏の「不倫関係の告白」や NYT 報道の内容は CNBC 経由の二次情報で、一次資料(社内書簡など)は未確認。
- 辞任日の表記が CNBC の要点欄(11/13)と一次資料(11/12)で食い違う。一次資料を採用した。

## M4: 11-24〜25 の軟調、11-30〜12-01 の上昇、12-04 の下落

### Takeaway
11/24 は輸出規制(Megaspeed などのエンティティリスト追加)とメモリの格下げ、11/30〜12/1 は SK hynix の自社株買いや Nvidia–Cerebras 協業など個別の好材料、12/4 は Nvidia の 10-Q 提出遅延と内部統制の欠陥の開示に OpenAI の収益未達報道が重なった。12/4 の Nvidia の件は SEC 提出書類で確認できる。

### Cited Findings
- 11/24: Micron −11.01% の $629.79。BNP Paribas が目標株価を $1,700→$775 に引き下げ、2027 年半ばからのメモリ供給過剰の可能性を指摘 — [Admiral Markets](https://admiralmarkets.com/analytics/traders-blog/micron-stock-downgrade-bnp-paribas-775-target)【検】
- 11/24: 米政府が Nvidia の顧客 Megaspeed と Alibaba 系のシンガポール法人を取引禁止リストに追加し、先端 AI チップの購入を禁止。半導体 33 社中 31 社が下落(Micron に決算・提出書類なし) — [Trefis 2026-11-25](https://www.trefis.com/stock/mu/articles/628971/what-pulled-micron-stock-down/2026-11-25)【検】
- エンティティリスト: 商務省 BIS がシンガポール・マレーシア・タイの 7 社(Megaspeed International、Apex Enterprise Solutions (Singapore) など)を追加。公表は 11/23(月)午後、官報掲載は 11/25 予定。許可申請は原則不許可。司法省は Megaspeed が Nvidia チップを中国に流した疑いで捜査中。Nvidia は 2025年6月に同社を販売禁止先にしていた — [Semafor 2026-11-23](https://www.semafor.com/article/11/23/2026/commerce-to-add-megaspeed-to-trade-blacklist)【検】、[Fox Business](https://www.foxbusiness.com/politics/trump-admin-adds-megaspeed-commerce-department-trade-blacklist-after-nvidia-scandal)【検】
- 11/24 の終値ベース: QQQ −1.99%、Micron −11.01%、AMD −8.86%、Intel −8.15%、Nvidia −5.86%、Broadcom −3.98%、Analog Devices −17.37%。記事自体は原因を特定せず「月曜に上げた銘柄が火曜に反落」とのみ。翌 11/25 は「半導体主導で下げた後、午前の下げの大半を取り戻した」「米国が 14 の国・地域に新関税を提案」 — [StockTitan 2026-11-24](https://www.stocktitan.net/articles/stock-market-today-live-november-24-2026)【開】
- 11/30: SK hynix +11.44% の 1,237,000 ウォン、KOSPI +6.21% の 5,221.17。MSCI の 11 月見直しで新興国指数の比率が 4.49%→4.61%、当日の自社株買いを 35 万株→70 万株に倍増、外国人の買い越し 1 兆 3,805 億ウォン — [GuruFocus](https://www.gurufocus.com/news/9230136/sk-hynix-stocks-soar-1144-as-buyback-doubles-and-seoul-rallies)【検】、[CEO Economy](https://ceoeconomy.com/article/sk-hynix-11-percent-rebound-msci-buyback-far-below-june-peak)【検】
- 12/1: Nvidia ニュースルームに「Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference」(2026-12-01 付) — [NVIDIA Newsroom 一覧](https://nvidianews.nvidia.com/news/latest)【開】
- 12/4 の CBRS: 終値 $105.36(−17.71%)。大口顧客 OpenAI の収益未達報道、空売り投資家 Culper Research の指摘を引用した法律事務所の調査告知(12/3)、12/1 の役員 3 件の売却(計約 $22.2M)が重なった。Nvidia との協業に金額の記載はなく、12/1 の上昇分の約 3 分の 2 を失った — [24/7 Wall St. 2026-12-05](https://247wallst.com/investing/2026/12/05/the-nvidia-bump-is-mostly-gone-for-cerebras-stock/)【検】、[Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/63886655/cerebras-stock-tanks-as-openai-misses-q4-revenue-targets)【検】
- 【一次】Nvidia の NT 10-Q(Form 12b-25、提出 2026-12-04): 2026-10-25 終了四半期の 10-Q を期限内に提出できない。取締役会は 2026-11-08 に Huang 氏の独立調査を開始。対象は Huang 氏の社内規程違反の疑い、Ajay K. Puri 氏と Super Micro Computer の営業幹部との関係、輸出管理違反の可能性。内部統制に重要な欠陥(「did not design and maintain an effective control environment」)。2026-12-03 に、2026-01-25 時点の内部統制の有効性に関する経営者の結論、PwC の内部統制監査報告、FY2027 Q1・Q2 の開示統制の結論に依拠すべきでないと決定。ただし欠陥は「did not result in a misstatement of NVIDIA's previously issued historical consolidated financial statements」。延長期間内に提出する意向 — [SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)【開】
- 12/4 の市況: S&P500 −1.47% の 7,297.07、Nasdaq総合 −2.37% の 24,186.78、Dow −396.08 ドル(−0.77%)の 50,760.79。WSJ が「OpenAI が Q4 の社内収益目標の達成に苦戦」と報道、Semafor が Nvidia の 10-Q 遅延見込みを報道、Huang 氏の議会証言も重荷。Broadcom・AMD 約 −8%、Micron −4%、SOXX −6%、CoreWeave −12%。11 月の非農業部門雇用者数は −6 千人(予想 +8.6 万人)、失業率 4.0%。Bitcoin は 2 年ぶりに $50,000 割れ。週間では主要指数ほぼ横ばい — [CNBC 2026-12-04](https://cnbc.com/2026/12/03/stock-market-today-live-updates.html)【開】
- 12/4: NVDA 終値 $138.81(−7.81%)、出来高 3.289 億株(3 か月平均 1.943 億株)。米国債利回りが 5% 近辺 — [Motley Fool 2026-12-04](https://www.fool.com/coverage/stock-market-today/2026/12/04/stock-market-today-dec-4-nvidia-stock-sinks-8-as-sec-filing-fears-spark-a-semiconductor-sell-off/)【開】
- 12/4 の韓国: KOSPI −5.01% の 5,241.55、Samsung −6.07%、SK hynix −6.28%。「OpenAI は 11 月の収益が目標を約 20% 下回った」との報道が 7 連騰を止めた — [Korea Times 2026-12-04](https://www.koreatimes.co.kr/economy/20261204/kospis-seven-day-rally-derailed-by-openai-revenue-concerns)【検】
- 12/4 のメモリ: Kioxia の米国上場計画、SK hynix 子会社 Solidigm による $45B のニューヨーク工場計画の撤回が報じられた — [TipRanks](https://www.tipranks.com/news/memory-stocks-micron-sandisk-and-sk-hynix-are-falling-in-pre-market-as-kioxia-eyes-u-s-listing-december-4)【検】、[BigGo Finance](https://finance.biggo.com/news/3a05fb3e-c071-44ec-9386-d9a20dd3b001)【検】

### Inferences
- SK hynix の 11/25 −11.1%(KOSPI −6.16%)は、前日の米国市場での Micron −11.0% と BNP の供給過剰見通しを時差で反映したものと考えられる(11/25 の韓国市場を直接説明する記事は見つからず)。なお KOSPI は 11/24 に +6.32% しており、これは 11/23 の米国急騰の時差反映。
- ANT の 11/30 +15.9% と AEHR の 12/1 +16.5% は原因を特定できていない。
- 12/4 の下げは「Nvidia の開示・統治」と「AI の最終需要(OpenAI の収益)」という 2 つの異なる不安が同日に出た点が重要。後者は Cerebras、CoreWeave、Microsoft(−3.7%)など OpenAI 依存度の高い銘柄で下げが大きい。

### Gaps
- WSJ(OpenAI)と Semafor(10-Q 遅延)の原文は未確認。OpenAI の「目標比 約 20% 未達」は韓国紙経由の検索要約。
- 11/25 に提案された新関税の内容(対象国、半導体が含まれるか)は未確認。
- Nvidia–Cerebras 協業のプレスリリース本文は開いていない(見出しと日付のみ)。
- 12/2 の「DRAM 価格カルテル集団訴訟の審理継続で SK hynix −7%」という報道([FinScans](https://finscans.com/news/2026/12/02/sk-hynix-stock-slips-over-7-as-dram-price-fixing-class)【検】)は、KRX 終値(12/2 は +2.5%)と合わない。対象市場・時点が違う可能性があり、採用していない。

## M5: セクター・マクロ環境(2026-12-06 時点)

### Takeaway
AI インフラ需要の実績値はまだ強い(Nvidia 売上 +103%、Broadcom・Micron の見通しも高水準)が、①政治(DC 規制)、②Nvidia の統治・輸出規制・内部統制、③金利上昇と AI 関連債のスプレッド拡大、④メモリ価格の上昇鈍化と NAND の下落、⑤OpenAI の収益未達という 5 つの逆風が 11 月以降に同時に表面化した。大手クラウドによる設備投資の「削減」表明は確認できていない。

### Cited Findings
**指数水準**(Yahoo Finance chart API、2026-12-06 取得。2025 年末終値比を年初来とした)
- S&P500: 2025年末 6,845.50 → 11/13 7,561.67(年初来 +10.5%)→ 12/4 7,297.07(+6.6%)。11/13→12/4 は −3.5%。年内終値高値 7,818.93(10/6)、安値圏 6,910.39(11/20)。
- Nasdaq-100: 2025年末 25,249.85 → 11/13 27,943.74(+10.7%)→ 12/4 26,895.39(+6.5%)。11/13→12/4 は −3.8%。高値 31,224.47(10/6)から 12/4 は −13.9%、11/20(25,028.98)は −19.8%。
- PHLX 半導体(SOX): 2025年末 7,083.13 → 11/13 10,146.32(+43.2%)→ 12/4 9,362.48(+32.2%)。11/13→12/4 は −7.7%。高値 14,634.72(6/22)から 12/4 は −36.0%。
- Nasdaq総合: 11/13 25,136.27(+8.2%)→ 12/4 24,186.78(+4.1%)。CNBC 記載の 12/4 終値 24,186.78、11/20 終値 22,617.73 と一致 — [CNBC 2026-12-04](https://cnbc.com/2026/12/03/stock-market-today-live-updates.html)【開】
- 11 月の月間騰落: S&P500 −3.1%(3 か月連続安)、Nasdaq総合 −3.8%、Dow −1.8%。S&P500 と Nasdaq は 2008 年以来最悪の 11 月。S&P500 は 11/12〜11/20 に 7 日続落(2020年2月以来)。Nvidia は S&P500 の約 6% — [Chase 11月総括](https://www.chase.com/personal/investments/learning-and-insights/article/november-2026-stock-market-recap)【開】

**金利・金融政策**
- FF 金利誘導目標は 3.75〜4.00%。CME FedWatch で 12/9 の 0.25% 利上げ確率は 94% 超。BofA は 10 年債利回りが 4.8% 近辺で二番底、5.17% を上抜ければ 2027 年初の上昇を見込む — [CNBC 2026-12-04](https://cnbc.com/2026/12/03/stock-market-today-live-updates.html)【開】
- 10/27〜28 の FOMC は据え置き。12/8〜9 で 4.00〜4.25% への利上げ見込み。Waller 理事は 0.5% 利上げの検討を主張、Williams NY 連銀総裁は緩やかなペースを支持。クリーブランド連銀の 11 月 CPI ナウキャストは前年比 3.86% — [Chase(FOMC プレビュー)](https://www.chase.com/personal/investments/learning-and-insights/article/will-the-federal-reserve-hike-rates-at-december-2026-fomc-meeting)【検】、[ABC News(FOMC 議事要旨)](https://abcnews.com/US/wireStory/fed-minutes-higher-interest-rates-needed-december-inflation-138258781)【検】
- 米 10 年債利回り(^TNX): 2025年末 4.16% → 10/5 5.31%(年内高値)→ 11/13 5.15% → 11/20 4.91% → 12/4 5.02% — Yahoo API
- Fed の Cook 理事(11/20): 「If we fall behind, additional and larger rate increases may be required later to catch up.」 — [CNBC 2026-11-20](https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html)【開】

**AI データセンター向け信用環境**(Reuters、2026-12-02 配信)
- 過去 3 か月のスプレッド拡大幅(中央値): DC 関連債 +118bp、大手クラウド +18bp、半導体 +30bp。Oracle +178bp(Alphabet・Amazon・Meta・Microsoft は +15bp)。CoreWeave の無担保債 4 本は +557bp で利回り約 17.5%。Galaxy(CoreWeave に貸す Helios 拠点)+290bp。主要半導体 5 社で Broadcom のスプレッドが最大(123bp) — [Reuters via AOL 2026-12-02](https://www.aol.com/articles/analysis-ai-debt-selloff-exposes-050257000.html)【開】
- 年初来の AI 関連債務発行は $500B 超。大手クラウドだけで $279B(2025 年通年の 2.5 倍超)。CoreWeave は 11 月、2027 年まで無担保での追加借入を避ける方針を表明(Nvidia チップ担保の融資は利回り 7〜7.5% 見込み)。S&P は 11 月最終週に Edged Compute の担保付債を BB+→BB に格下げ(送電遅延でシカゴ施設の開業が 2028 年に)。起債の中止・失敗の報告はなし — 同上【開】

**大手クラウドの設備投資**(いずれも二次情報。各社決算資料は未確認)
- Meta: 10/21 の Q3 決算で FCF がマイナスに。2026 年の設備投資レンジ下限を引き上げ $135〜145B に — [TIKR](https://www.tikr.com/blog/eaton-lost-23-in-a-month-rbc-sees-58-upside-from-here)【開】
- Microsoft: 10/28 に暦年 2026 の設備投資見通しを約 $175B→約 $170B に引き下げ。理由は外部事業者の GPU 容量の納入が 12 月期から 2027年1〜6月にずれたこと。FY27 Q1 の設備投資は $45.2B(予想 $50.67B)、12 月期は $50B 超を見込む。FY2027 通期は前年比増の見通し — [supercomputing.news](https://www.supercomputing.news/ai/microsoft-capex-third-party-gpu-delivery-risk)【検】、[briefs.co](https://www.briefs.co/news/microsoft-trims-ai-capex-outlook-alphabet-holds-steady-neocl/)【検】
- Alphabet: 2026 年レンジを $180〜190B→$195〜205B に引き上げ、2027 年は「大幅に増加」。Amazon: 2026 年 約 $220B、2027 年は「意味のある増加」。Meta: 2027 年は予算策定中で「積極投資を継続」。4 社とも 2027 年の金額は未提示、2027 年の削減報道は見当たらない。市場予想は 4 社合計で 2027 年 約 $934.5B、JPMorgan は上位 5 社で 2027 年 +44%、2028 年 +10% — [yieldtheory](https://www.yieldtheory.app/research/hyperscaler-capex-2027-forecast)【検】、[Motley Fool 2026-12-02](https://www.fool.com/investing/2026/12/02/this-chart-highlights-the-biggest-debate-about-hyperscalers-right-now/)【検】
- 2026 年の大手の設備投資は合計 $828B の見込み(見出し) — [Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html)【検】
- CNBC は 11/20 の下落要因の一つに「設備投資の急増に鈍化の兆し」を挙げた — [CNBC 2026-11-20](https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html)【開】

**AI 需要の指標**
- Nvidia Q3 FY2027(11/17 発表): 売上 $115.8B(+103%)、Q4 見通し $130.0B ±3% — [Admiral Markets](https://admiralmarkets.com/analytics/traders-blog/why-is-nvidia-stock-down-november-2026)【開】
- CoreWeave 受注残 $132.5B(11/11 頃) — [TIKR](https://www.tikr.com/blog/micron-jumps-12-as-coreweaves-breakout-quarter-revives-the-memory-trade)【検】
- Vertiv Q3 売上 +61% の $4.31B、GE Vernova の受注 +96% の $29B・受注残 $197B(10/28) — [TIKR](https://www.tikr.com/blog/eaton-lost-23-in-a-month-rbc-sees-58-upside-from-here)【開】
- Broadcom の 8〜10 月期売上見通し 約 $34.8B(前年比 +93%)、うち AI 半導体 $21.7B。Micron の 9〜11 月期売上見通し $61.5B ± $1.5B — [StockTitan 決算カレンダー](https://www.stocktitan.net/articles/earnings-calendar-week-of-december-7-2026)【検】
- 逆方向: WSJ「OpenAI が Q4 の社内収益目標に未達」(12/4) — [CNBC 2026-12-04](https://cnbc.com/2026/12/03/stock-market-today-live-updates.html)【開】

**メモリ価格**
- TrendForce(11/27 更新): 汎用 DRAM 契約価格は 4Q26 に +10〜15%、1Q27 は +3〜8% に鈍化。基本シナリオは 2H27 に横ばい、1Q28 から全品目で下落。弱気シナリオは 4Q27 から下落 — [VoltGrid News](https://voltgridnews.com/story/trendforce-dram-contract-price-forecast-fall-from-1q28-4q27-in-bear)【検】、[moomoo](https://www.moomoo.com/community/feed/dram-contract-prices-have-sharply-slowed-with-the-rate-of-117689347473414)【検】
- NAND: 128Gb MLC の 11 月契約価格は −8.0% の $28.20 で 23 か月ぶりの下落(11/30、DRAMeXchange)。512Gb ウェハーのスポットは 10 月半ばから約 −20%。TrendForce は 11/19 に 4Q26 の NAND 契約価格見通しを +15〜20%→+8〜13% に引き下げ、1Q27 は 0〜−5%、2Q27 から全品目下落。PC 向け DDR4 8Gb の 11 月契約価格は +1.8% の $28(8 か月連続上昇) — [24/7 Wall St. 2026-12-03](https://247wallst.com/investing/2026/12/03/is-the-memory-chip-boom-over-nand-prices-just-cracked/)【開】
- HBM: TrendForce の予測で HBM4 は 2027 年に $3.00〜5.50/Gb(2026 年は $2.05 以上)。契約価格そのものは公表されておらず予測値 — [Tech Times 2026-11-18](https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm)【検】。Samsung と SK hynix の 2027 年 HBM 供給は完売と報道 — [24/7 Wall St. 2026-12-03](https://247wallst.com/investing/2026/12/03/is-the-memory-chip-boom-over-nand-prices-just-cracked/)【開】
- SanDisk CEO(12/2): 米大手クラウド 3 社との長期契約が FY2027 生産の約 50%、FY2028 の約 3 分の 2 をカバー — 同上【開】

**輸出規制・関税・規制当局**
- 11/16: 先端 AI チップのインドネシア・マレーシア・シンガポール・タイ・ブラジル向け出荷に許可を義務づける規則 — [technology.org 2026-11-25](https://www.technology.org/2026/11/25/megaspeed-entity-list-alibaba-apex-nvidia-chip-diversion/)【検】
- 11/23: Megaspeed など 7 社をエンティティリストに追加(上記 M4)。
- Nvidia への調査: 取締役会の独立調査(11/8〜、継続中)、カリフォルニア州司法長官の召喚状(11/19)、SEC の会計問題調査(Reuters 報道、11/20)、下院外交委など 3 委員会の聴取(12/1 Huang 氏、12/2 法務責任者 Teter 氏)、上院銀行委公聴会(12/3) — [CNBC 2026-11-23](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html)【開】、[CNBC 2026-11-20](https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html)【開】
- 司法省が Nvidia に召喚状を出したとの報道、議会はチップ輸出の調査拡大を準備(見出し) — [Yahoo Finance](https://finance.yahoo.com/technology/articles/nvidia-shares-fall-report-doj-111557195.html)【検】
- 関税: 2026-01-14 の大統領布告で一部の先端演算チップに 25% の通商拡大法 232 条関税(1/15 発効)。11/11 時点で改定なし。商務省は製造装置などに広げる第 2 段階を勧告済み — [EY](https://globaltaxnews.ey.com/news/2026-0209-us-section-232-proclamation-imposes-25-percent-tariff-on-certain-semiconductors)【検】、[White & Case](https://www.whitecase.com/insight-alert/president-trump-orders-narrowly-targeted-25-section-232-tariff-certain-advanced)【検】
- 11/25: 米国が 14 の国・地域への新関税を提案 — [StockTitan 2026-11-24](https://www.stocktitan.net/articles/stock-market-today-live-november-24-2026)【開】(予告文のみ)
- DC 規制: 民主党の議会制覇、Sanders 議員のモラトリアム要求、テキサス州知事当選者の認可停止公約(上記 M1)。

**主なアナリストの判断変更**
- NVDA: Bernstein 11/11 引け後に Market Perform へ格下げ(目標 $400→$200)、11/23 に Outperform へ再格上げ。Jefferies・Wells Fargo 11/18 目標 $300→$250。Summit Insights 11/18 Buy→Hold — [Admiral Markets](https://admiralmarkets.com/analytics/traders-blog/why-is-nvidia-stock-down-november-2026)【開】。Baird も 11/11 頃に格下げ(見出し) — [24/7 Wall St. 2026-11-11](https://247wallst.com/investing/2026/11/11/nvidia-rises-4-despite-baird-downgrade-and-huang-uncertainty-amd-climbs-5-broadcom-gains-4/)【検】
- AMD: Oppenheimer 11/9 Outperform へ格上げ、目標 $600 — Fool【検】
- MU: BNP Paribas 11/24 目標 $1,700→$775 — Admiral Markets【検】。Goldman Sachs が Buy に格上げ、目標 $1,100(12/5 付の見出し) — [24/7 Wall St. 2026-12-03 の関連見出し](https://247wallst.com/investing/2026/12/03/is-the-memory-chip-boom-over-nand-prices-just-cracked/)【開】
- ETN: RBC 11/4 目標 $526→$539、Outperform 維持 — TIKR【開】

### Inferences
- 12/6 時点の投資サイクルは「実績は強いが、先行きの確度に対する割引率が急上昇した」局面。売上・受注の実績(Nvidia、CoreWeave、Vertiv、Broadcom 見通し)に減速は出ていない一方、資金調達コスト(10 年債 5% 前後、利上げ局面、DC 債スプレッド拡大)と政治・規制が同時に悪化した。
- 設備投資の「削減」は確認できないが、Microsoft の $5B 下方修正が「需要減ではなく供給遅延」と説明されている点、Meta の FCF がマイナスに転じた点、CoreWeave が無担保調達を止めた点は、資金制約がサイクルの律速になり始めた兆候と読める。
- メモリは DRAM と HBM がまだ上昇、NAND が先に下落に転じた。11/13 時点の対話が「メモリ価格の上昇継続」を前提にしていた場合、その後 3 週間で NAND 契約価格の下落(11/30)と BNP の供給過剰見通し(11/24)という反証材料が出ている。
- SOX は年初来 +32% と依然プラスだが 6/22 の高値から −36% で、半導体の高値は 11 月の出来事より 5 か月前。11 月の下落は下降トレンドの中の追加の下げ。

### Gaps
- 大手クラウド 4 社の設備投資ガイダンスは各社の決算資料・説明会記録で未確認(検索要約と二次記事のみ)。Amazon の「約 $220B」は出所が弱い。
- TrendForce の発表原文(11/19、11/27)は未確認。HBM の契約価格は公表値がない。
- 今回の利上げ局面がいつ始まったか(12/9 が初回かどうか)は確認できていない。Fed の公式声明は未確認。
- 司法省の召喚状は見出しのみで日付・内容未確認。
- 指数は Yahoo の二次データで、S&P Dow Jones Indices・Nasdaq の公式値とは未照合(S&P500 と Nasdaq総合は CNBC 記載値と一致)。

## M6: 2026-12-06 から 8 週間(〜2027-01-31)の予定

### Takeaway
最初の 2 週間に材料が集中する。12/9 は FOMC の結果、Broadcom 決算、Nvidia の 10-Q 延長期限(推定)が重なり、12/15 以降は Anthropic の段階的ロックアップ解除が需給面の重荷になりうる。

### Cited Findings
- 12/8〜9: FOMC。12/9 14:00(米東部)に結果と経済見通し、Warsh 議長会見。0.25% 利上げで 4.00〜4.25% の見込み — [Schaeffer's 2026-12-03](https://www.schaeffersresearch.com/content/news/2026/12/03/the-week-ahead-fed-meeting-broadcom-earnings)【検】、[Chase](https://www.chase.com/personal/investments/learning-and-insights/article/november-2026-stock-market-recap)【開】
- 12/9(水)引け後: Broadcom Q4 FY2026 決算(同社が 11/9 に日程確定)。会社見通しは売上 約 $34.8B、AI 半導体 $21.7B — [StockTitan 決算カレンダー](https://www.stocktitan.net/articles/earnings-calendar-week-of-december-7-2026)【検】
- 12/10(木): TSMC の 11 月月次売上。米 11 月 CPI(8:30 米東部、予想は前年比 3.7〜3.8%) — [CMC Markets](https://www.cmcmarkets.com/en-gb/news-and-analysis/the-week-ahead-fed-meeting-us-cpi-broadcom-earnings)【検】
- 12/15、2027-01-05(最大 3.03 億株)、01-19(最大 3.53 億株)、02-02: Anthropic(ANT)の段階的ロックアップ解除。180 日の最終期限は 2027-05-17。SpaceX(SPCX)も 01-05 と 01-19 に解除 — [Globe and Mail 配信記事](https://www.theglobeandmail.com/investing/markets/stocks/NVDA-Q/pressreleases/9030140/anthropics-lock-up-expirations-start-dec-15-heres-what-investors-should-know-before-then/)【検】、[Admiral Markets](https://admiralmarkets.com/analytics/traders-blog/anthropic-lock-up-expiration-dates-ant-stock)【検】
- 12/17(木)引け後: Micron Q1 FY2027 決算(11/19 に日程確定、説明会は山岳部時間 14:30)。会社見通しは売上 $61.5B ± $1.5B — [24/7 Wall St. 2026-12-03](https://247wallst.com/investing/2026/12/03/is-the-memory-chip-boom-over-nand-prices-just-cracked/)【開】
- Nvidia: NT 10-Q で「延長期間内に 10-Q を提出する意向」。独立委員会の調査は継続 — [SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)【開】
- 2027 年 1 月: 新議会とテキサス州新知事が就任。Eaton の Q4 決算は 2 月 — [TIKR](https://www.tikr.com/blog/eaton-lost-23-in-a-month-rbc-sees-58-upside-from-here)【開】
- 12 月は複数のハイテク企業が決算を発表し、IPO による新株供給とロックアップ解除が需給要因になる — [Chase](https://www.chase.com/personal/investments/learning-and-insights/article/november-2026-stock-market-recap)【開】

### Inferences
- Nvidia の 10-Q の延長期限は、Rule 12b-25 の四半期報告の猶予(5 暦日)を 12/4 の期限に当てはめると 12/9 前後になる(「December 9」を掲げる解説記事の見出しとも整合)。期限内に出せなければ追加の悪材料になりうる。これは規則からの推定で、Nvidia は具体的な日付を示していない。
- Anthropic は 9.8 億株を売り出したのに対し 1/5 と 1/19 だけで最大 6.56 億株が解除される計算で、AI 関連株全体の需給に影響しうる。

### Gaps
- 2027 年 1 月の日程(TSMC Q4 決算、ASML 決算、1 月 FOMC、Microsoft・Alphabet・Amazon・Meta の決算、SK hynix・Samsung の決算)は今回確認していない。
- Cerebras(CBRS、2026-05-14 上場)のロックアップ解除日は未確認(上場から 180 日は 11/10 前後で、すでに経過している可能性)。
- OpenAI の IPO 時期は未確認(CNBC が戦略家の発言として言及したのみ)。
- Anthropic のロックアップの株数は二次情報で、最終目論見書(424B4)は未確認。
