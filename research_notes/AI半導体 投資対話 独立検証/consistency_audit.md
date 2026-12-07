# 整合性監査: 8 ファクトシート間の矛盾・定義差・統一値(確定版)

- 作成 2026-12-06(日)。直近の米国終値は 2026-12-04(金)。
- 対象: facts_nvidia.md、facts_anthropic_openai.md、facts_market_timeline.md、facts_tsmc_asml_broadcom_skhynix.md、facts_cerebras_aaoi_poet.md、facts_camt_acmr_aehr_soph.md、facts_vertiv_eaton_alphabet_amazon.md、facts_ai_chip_design.md と price_data.md(所与)。
- 方法: 9 ファイルを通読し、複数シートに出る事実を突き合わせた。食い違いは第1次メモと検証記録を Grep で確認し、必要な点は出典を開いた(第 5 節)。株価・騰落率・時価総額・倍率・日数計算は price_data.md から Python で再計算した。
- 結果: 矛盾・不整合 20 件。17 件を解決して該当シートを修正、1 件は一部解決、1 件は未解決として両シートに明記、1 件は注記の追加のみ。ファクトシートへの編集は 7 ファイル 40 か所(facts_camt_acmr_aehr_soph.md は編集なし)。第1次メモ、検証記録、price_data.md は編集していない。
- 株価の再計算: 8 シートに出る終値、前日比、11/13→12/04 の騰落率、時価総額(株数 × 終値)は price_data.md とすべて一致した(不一致 0 件)。
- 主張 ID: 8 シートの最終判定表の ID は 71 個で重複なし(X1〜X3 = TSMC、X4〜X6 = Vertiv、X7〜X8 = Cerebras、X9〜X11 = Camtek)。

## 1. 矛盾の一覧

| # | 論点 | 各ファイルの記載(編集前) | 正しい内容 | 根拠 URL と日付 | 解決 | 修正したファイル |
|---|---|---|---|---|---|---|
| 1 | Anthropic の Broadcom リース額 | anthropic_openai と ai_chip_design: 「$125.2B(FWP)と $161.2B(S-1/A の二次要約)のどちらが最終版か未解決」 | 版の違いではなく範囲の違い。$125.2B は Broadcom 2026 Lease Arrangement 単体、$161.2B はそれを含む Broadcom・金融事業体との 5 年マスター機器リース全体(いずれも利息除く賃料)。両方の数字が 424B4 にある | FWP(2026-11-12 提出)7.7 項 https://www.sec.gov/Archives/edgar/data/2130357/000162828026072952/anthropicpbc-fwpukmaterials.htm / EDGAR 全文検索(424B4 2026-11-19 に両方の文字列)https://efts.sec.gov/LATEST/search-index?q=%22161.2%20billion%22&ciks=0002130357 / Unite.AI 2026-11-02 https://www.unite.ai/anthropic-details-long-term-compute-commitments-in-amended-ipo-filing/ | 解決(424B4 本体の該当箇所は未読) | facts_anthropic_openai.md、facts_ai_chip_design.md |
| 2 | Amazon・Alphabet の Anthropic 持株数と比率 | anthropic_openai: Amazon 約 1.94B 株 14.6%(全転換 約 3.48B 株 23.6%)、Google 約 1.77B 株 13.4%、発行済 13,366,642,276 株。vertiv: Amazon 1,920.5M 株+残存社債 1,563.6M 株、発行済 13,350.6M 株、比率は 14.4〜14.7% / 13.3〜13.7% の幅で「未解決」、全転換 23.8% | 最終目論見書ベース(Fortune)の anthropic_openai 側が正しい。1,920.5M 株・1,563.6M 株・23.8% は $74 前提(FWP)。14.6%・13.4%・23.6% はオプション行使前 13,219,642,276 株に対する比率で、行使後 13,366,642,276 株では 約 14.5%・13.3%(当方計算) | Fortune 2026-11-19 https://finance.yahoo.com/technology/ai/articles/amazon-google-own-nearly-30-164417303.html (二次)/ 13,219,642,276 が 424B4 にあることは EDGAR 全文検索で確認(2026-12-06) | 解決(持株数は二次のまま) | facts_vertiv_eaton_alphabet_amazon.md、facts_anthropic_openai.md |
| 3 | NVIDIA 12/04 の下落と NT 10-Q の前後関係 | nvidia: 受理は 16:45:13(引け後)、終値 −7.8% は重要な欠陥の開示への反応ではない。market_timeline: M4 と 12/4 行で「NT 10-Q 提出」を当日の材料の先頭に記載 | EDGAR の受理は 2026-12-04 16:45:13 で引け後。場中の材料は Semafor(Reuters が引用)の提出遅延見込み報道、WSJ の OpenAI 報道、雇用統計。重要な欠陥の開示は終値に未反映(時刻が米東部時間であることは EDGAR の通例による) | EDGAR 提出インデックス https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/0001045810-26-000095-index.htm (2026-12-04、本監査で再確認) | 解決 | facts_market_timeline.md |
| 4 | Huang 氏の辞任・復職の日付と「全会一致」の出所 | nvidia: 8-K の報告日 11/11(提出 11/12)と 11/22(提出 11/23)、「全会一致」は Ex.99.1。market_timeline: 辞任 11/12、復帰 11/23、「全会一致」を 8-K Item 5.02 に帰属。nvidia の N3 に「11/11 は受理日」という紛らわしい表現 | 辞任: 報告日 2026-11-11、提出・公表 11-12。復職: 報告日 11-22、提出・公表 11-23。「全会一致」は Ex.99.1 の記載。EDGAR の 8-K 一覧は 11-12・11-17・11-23 の 3 本 | https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm / https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm / 8-K 一覧 https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001045810&type=8-K&dateb=&owner=include&count=10 (2026-12-06 閲覧) | 解決 | facts_market_timeline.md、facts_nvidia.md |
| 5 | Megaspeed の Entity List 追加の根拠 | nvidia: 「報道のみ」。market_timeline: 官報(一次)で確認 | 官報 91 FR 76148 で確認できる。7 社、11/23 発効、11/25 掲載 | https://www.federalregister.gov/documents/full_text/text/2026/11/25/2026-23999.txt (2026-11-25) | 解決 | facts_nvidia.md |
| 6 | 12/03 夜の WSJ「OpenAI 売上」報道の表現と媒体 | market_timeline: 「達成に苦戦、約 20% 下回る。Q4 は未了なので未達と断定しない」。anthropic_openai: 「社内 Q4 目標を 20% 近く下回る」。tsmc: 「売上未達報道」。cerebras: 「収益未達報道」「元報道の媒体は未確認」 | WSJ(12/3 夜)が「11 月末の年換算売上は約 $50B で 2 か月前とほぼ同じ、社内 Q4 目標を約 20% 下回る」と報道(CNBC 経由、WSJ 原文は未読)。「未達」とは書かない | CNBC 2026-12-04 https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html | 解決 | facts_tsmc_asml_broadcom_skhynix.md、facts_cerebras_aaoi_poet.md |
| 7 | Anthropic の公開価格 $83 の出典区分 | ai_chip_design: 「二次情報」「検索要約」。market_timeline: 〔検〕。anthropic_openai: 価格決定 FWP と 8-K(一次) | 一次で確認済み($83.00、基本 980,000,000 株、11/18 決定) | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm (2026-11-18 付) | 解決 | facts_ai_chip_design.md、facts_market_timeline.md |
| 8 | AWS re:Invent 2026 の会期 | vertiv: 11/30〜12/3。ai_chip_design: 11/30〜12/4 | 11/30〜12/4(AWS 公式「Nov. 30 – Dec. 4 in Las Vegas, NV」) | https://aws.amazon.com/events/reinvent/faqs/ (2026-12-06 閲覧) | 解決 | facts_vertiv_eaton_alphabet_amazon.md |
| 9 | Anthropic ロックアップの株数・出典日・起点 | anthropic_openai: 出典「FourWeekMBA 2026-11-24、URL なし」、累計 約 1.63B 株、「上場翌営業日から最大 10%」と「11/19 最大 315M 株」が併存。market_timeline: FourWeekMBA 2026-11-21(URL あり)、「2/2 までに最大 13.12 億株」。vertiv: 12/15 の株数は未再確認 | 記事は 2026-11-21 付。11/19(条件決定日 11/18 の翌取引日=上場日)最大 3.15 億、12/15 3.03 億、1/5 3.03 億、1/19 3.53 億、2/2 3.53 億。12/15〜2/2 の 4 回で 13.12 億株、11/19 を含む累計 16.27 億株。最終期限 2027-05-17 と 2027-11-18 | FourWeekMBA 2026-11-21 https://fourweekmba.com/ai-lock-up-expiry-explained-anthropics-4-dates-worth-117b/ (二次、本監査で再確認)/ FWP 2026-11-17 https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm | 解決(株数は二次) | facts_anthropic_openai.md、facts_market_timeline.md、facts_vertiv_eaton_alphabet_amazon.md |
| 10 | AEHR 12/1 +16.5% の原因 | market_timeline: 未解決。camt: OpenLight Photonics からの FOX-XP 量産セル初受注 | 12/1 発表の受注が材料(会社リリースの転載、二次) | https://www.valuethemarkets.com/news/press-releases/aehr-test-systems-receives-first-fox-xp-production-wafer-lev (2026-12-01) | 解決(二次) | facts_market_timeline.md |
| 11 | Anthropic の Broadcom 経由の計算資源 | ai_chip_design: 8-K で 2027 年から約 3.5GW(原文確認)。tsmc: 「約 3.5GW(8-K、未読)」と説明会書き起こし「2027 年に追加で 5GW」の関係は未解決 | 2 つの数字の関係は確認できない。8-K の 3.5GW は一次で確認済み。同じ説明会の「2028 年に 5GW 超」は OpenAI の Jalapeño の話で別の数字 | 8-K 2026-04-06 https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm / 書き起こし 2026-09-02 https://www.webull.com/news/15511095937917952 (二次) | 未解決(両シートに明記) | facts_tsmc_asml_broadcom_skhynix.md、facts_ai_chip_design.md |
| 12 | ASIC 比率 27.8%(2026 年)の出所 | nvidia: 「TrendForce への帰属は不明確」。ai_chip_design: TrendForce 原リリースで確認(のち約 27%) | TrendForce 2026-03-18 リリースの数字。AI サーバー出荷台数基準。+44.6%・+16.1% は Tom's Hardware のみ | https://www.trendforce.com/presscenter/news/20260318-12976.html (2026-03-18) | 解決 | facts_nvidia.md |
| 13 | NVIDIA Q4 見通し中央値の前期比 | market_timeline: +12.3%(売上 $115.8B で計算)。nvidia: 売上 $115,844M | +12.2%(130.0 ÷ 115.844 − 1 = 12.22%) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm (2026-11-17) | 解決 | facts_market_timeline.md |
| 14 | 大手クラウド 4 社の 2026 年設備投資の確度 | market_timeline: 「再確認できたのは Meta のみ。Amazon 約 $220B は出所が弱い」。vertiv: 4 社とも会社資料で確認 | 数値は一致(合計 $720〜740B)。出典は vertiv シートの会社資料を使う。定義は不統一(現金ベース、リース込みなど) | Amazon 2026-10-29 https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx / Microsoft 2026-10-28 https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1 / Meta 2026-10-21 https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx | 解決 | facts_market_timeline.md |
| 15 | SEC 調査報道の日付と媒体 | market_timeline: WSJ 11/17(存在)、Reuters 11/20(会計が焦点)。nvidia: 媒体・日付の記載なし(「報道のみ」) | WSJ 11/17 が初報、Reuters 11/20 が会計を焦点と報道。司法省の召喚状は見出しのみ確認(記事本文は未確認、媒体名は挙げない。追補を参照)。会社は機関名を挙げていない | Reuters(The Print 転載)2026-11-20 https://theprint.in/world/exclusive-nvidias-accounting-is-a-focus-of-us-sec-investigation-sources-say/3104790/ | 解決(すべて二次) | facts_nvidia.md |
| 16 | 取締役会調査の開始日と独立委員会 | nvidia: 「独立委員会の調査(11/08 開始)」。market_timeline: 11/8 取締役会が調査開始、11/10 独立委員会を設置 | NT 10-Q の記載は「2026-11-08 に取締役会が独立調査を開始」。委員会設置と Wachtell Lipton 起用が 11/10 というのは CNBC(二次) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm (2026-12-04)/ https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html | 解決 | facts_nvidia.md |
| 17 | Broadcom の転換社債枠 $42.0B の相手先 | tsmc: 10-Q の XBRL に未コミットの転換社債枠 $42,000m、「相手先は未確認」。anthropic_openai: Broadcom 向け転換社債枠 最大 $42.0B(FWP) | 金額が一致し、Anthropic 向けとみられる。Broadcom 側の書類での相手先名は未確認 | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm (2026-11-17) | 一部解決 | facts_tsmc_asml_broadcom_skhynix.md |
| 18 | Anthropic IPO の規模 | market_timeline: $81.3B($83 × 9.8 億株)。anthropic_openai: 総額 約 $119.5B | どちらも正しく、範囲が違う。基本 $81.34B、オプション全量行使後 $93.54B(11.27 億株)、同時私募 約 $26.0B 込みで 約 $119.5B | 8-K 2026-11-25 提出 https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm | 解決(定義を併記) | facts_market_timeline.md |
| 19 | NVIDIA の Anthropic 出資額の根拠 | nvidia: 個別出資額(Anthropic を含む)は二次のみ。ai_chip_design: 上場時の同時私募で NVIDIA 約 $10.0B(FWP、一次) | 上場時私募の約 $10.0B は一次で確認できる($74 前提の概算) | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm (2026-11-17) | 解決 | facts_nvidia.md |
| 20 | CAMT 11/4 −9.7% の位置づけ | market_timeline: 11/4 の DC 規制懸念の値動きと並べて記載。camt: Camtek の Q3 決算は 2026-11-04 付 6-K | 同日に決算発表があり、固有要因の可能性がある。原因の切り分けは未確認 | https://www.sec.gov/Archives/edgar/data/0001109138/000117891326005000/zk2636329.htm (2026-11-04) | 注記を追加(原因は未確認) | facts_market_timeline.md |

確認して一致していた主な共通事実(編集なし): NVIDIA の Q3 FY2027 実績と Q4 見通し、コミットメント $390B / $518B / $32B / $118.0B(nvidia のみに記載)、10-Q 延長期限 12/09、NVDA の各終値と騰落率。Anthropic の公開価格・基本株数・私募 7 社と $26.0B、ランレート、12/04 終値比率、Nasdaq 総合 −2.37% ほか 12/04 の各社騰落率。HBM シェア(tsmc と ai_chip_design)、Broadcom の Q4 見通しと AI 売上見通し、12/9 決算、SK hynix の自社株買い倍増、Vertiv・Eaton の Q3 数値、11/4・11/5・11/20・11/23 の原因と値動き。FF 金利・10 年債・CoWoS・Jalapeño・Cerebras と OpenAI の契約条件は 1 シートにしか出ず、矛盾はない。

## 2. 定義が異なり最終レポートで統一すべき点

| 論点 | シート間の違い | 推奨する統一表記 |
|---|---|---|
| 時価総額の株数 | NVDA はデータサイトの 24.15B 株(10-Q 表紙は 24.1B)、TSM は希薄化後加重平均、ASML は基本加重平均、AVGO・CBRS・CAMT・ACMR・AEHR・VRT・AMZN は表紙の発行済、SK hynix は消却後発行済(データサイトは自己株控除後 711.12M)、SOPH は自己株控除後、GOOGL は全クラス × GOOGL 株価、ANT は発行済と完全希薄化(推計)を併記 | 見出しは「発行済(basic)ベース = 12/04 終値 × 直近開示の発行済株式数(基準日を併記)」。完全希薄化は「参考(推計)」として別掲し、会社公表値でない場合はそう書く。ANT は発行済 $1,684B を主、完全希薄化 約 $2,250B を従とする |
| GAAP と non-GAAP | 実績 PER は GAAP、予想 PER とコンセンサス EPS は non-GAAP。NVIDIA の non-GAAP は Q1 FY27 から株式報酬を除外しない定義。Cerebras の見通しは Core(非 GAAP)売上。Alphabet・Amazon の GAAP EPS は投資評価益を含む | 数値ごとに「GAAP」「non-GAAP」「Core」を明記。実績と予想を割って成長率を出さない(PDF の +53%、+74%、+122% などは基準混在) |
| 予想 PER | PDF とデータサイトの「Forward PE」は今後 4 四半期・non-GAAP とみられる推定値(定義は非公開)。各シートは会計年度別の予想 PER も併記 | 「FY○○予想 PER = 12/04 終値 ÷ 当該会計年度の non-GAAP コンセンサス EPS(stockanalysis、2026-12-06 取得)」を主とする。サイト表示の Forward PE は「サイト表示値(今後 4 四半期、推定)」と注記。11/13 時点の予想 EPS は取得できていない旨を書く |
| 会計年度の呼び方 | NVIDIA は「FY27」「Q3 FY27」と「Q3 FY2027」が混在。tsmc シートは「今期・来期」と「3Q26」「3Q FY2026」。Broadcom は「FY2026 3Q」「FY2026 Q3」「Q4 FY2026」。Aehr FY2027 は 2027-06-25 終了、Marvell FY2027 Q3 は 2026 年 8〜10 月 | 「FY2027 Q3(2026-10-25 終了)」のように「FY+西暦 4 桁+Q 番号(期末日)」で統一。暦年決算の会社は「2026 年 Q3(7〜9 月)」。「今期・来期」は使わない |
| 日付の種類 | 8-K の報告日と提出日、価格決定日と上場日、報道日と値動きの日 | SEC 書類は「報告日/提出日」を併記(辞任 11/11・11/12、復職 11/22・11/23、NT 10-Q 12/04 16:45 受理)。時刻は米東部時間 |
| Anthropic の IPO 規模 | $81.3B(基本)、$93.5B(オプション後)、約 $119.5B(私募込み) | 「IPO 約 $93.5B(オプション行使後、11.27 億株)、同時私募込みで約 $119.5B」。基本のみを言う場合は「基本 9.8 億株」と書く |
| Anthropic の持株比率の分母 | 14.6%・13.4% は行使前 13.22B 株ベース、時価総額は行使後 13.37B 株 | 比率は「最終目論見書ベース(Fortune)」と明記し、行使後ベースの 14.5%・13.3% を括弧書き |
| ロックアップ株数 | 「2/2 までに 13.12 億株」(4 回)と「累計 約 1.63B 株」(11/19 を含む 5 回) | 「12/15〜2/2 の 4 回で最大 13.12 億株(11/19 の最大 3.15 億株を含めると 16.27 億株)」 |
| Anthropic の計算資源契約 | 総額 $900.9B(11/17 付 FWP)と $895.4B(11/2 の S-1/A)。Amazon は「10 年で $100B 超」(発表)と「最低 $110.0B」(目論見書、二次) | 総額は $900.9B(2026-09-30 時点、FWP)。相手先別は「目論見書ベースの二次情報」と注記。リースは項目 1 のとおり |
| OpenAI の $1.25 兆 | PDF は「EV」。実際は進行中ラウンドの評価額(pre/post は未確定) | 「資金調達ラウンドの評価額 $1.25 兆(未クローズ)」。年換算売上はクラウド提携先経由を含めない定義と報じられており(Reuters 転電 2026-10-08、本文未確認)、Anthropic のランレートと単純比較しない |
| 設備投資の合計 | 4 社 $720〜740B(現金ベース、リース込みなど定義不統一)と TrendForce の上位 9 社(2027 年 約 $1.46 兆) | 対象社数と定義を必ず書く。4 社合計と 9 社合計を並べない |
| ASIC 比率 | TrendForce は AI サーバー出荷台数に占める比率(2026 年 27.8% → 約 27%)、JPMorgan はアクセラレータ個数(約 41%、検索要約のみ)。伸び率も 2026 年(+44.6%、Tom's Hardware)と 2027 年(北米 4 大 CSP +85%、TrendForce)で年が違う | 基準(台数・個数・金額)と対象年を併記。金額基準は未確認と書く |
| 指数名 | 「Nasdaq」が総合(12/04 −2.37%)と Nasdaq-100(−2.59%)の両方を指しうる | 「Nasdaq 総合」「Nasdaq-100」と書き分ける |
| Amazon の「12%」 | vertiv は「保有上限 12%」、anthropic の検証記録は「転換上限 12%」 | 「社債転換に関する 12% の上限(Amazon の判断で放棄可、10-Q)」とし、現在の持株 14.6% と矛盾しない旨を注記 |
| 出典キーの衝突 | 主張 ID は一意だが、出典キーが他シートの主張 ID と同じ文字列(market_timeline の N1〜N6、T1・T2、A1、C1〜C6、S1・S2、E1〜E3、X1〜X26。nvidia の M1〜M5、T1〜T6、A1〜A3、G1〜G8、P1〜P6。camt の C1〜C7、A1〜A5、E1〜E7、S1〜S4) | 最終レポートでは出典をキーではなく URL で示す。キーを使う場合はシート名を前置する(例: market:N4) |

## 3. 共通の重要事実 40 項目の統一値

| # | 項目 | 統一値(定義) | 基準日 | 出典 URL |
|---|---|---|---|---|
| 1 | NVIDIA CEO 辞任 | Jen-Hsun Huang 氏が President・CEO・取締役を辞任、Colette M. Kress 氏が interim CEO。8-K Item 5.02、報告日 2026-11-11、提出・公表 11-12 | 2026-11-11 / 11-12 | https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm |
| 2 | 同 復職 | 報告日 2026-11-22、提出・公表 11-23。「全会一致」「国家安全保障上のリスクなし」は Ex.99.1 | 2026-11-22 / 11-23 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm |
| 3 | 取締役会の調査 | 2026-11-08 開始、継続中。対象は Huang 氏と Megaspeed 元幹部の関係など計 4 点。独立委員会設置 11/10 は二次 | 2026-11-08 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm |
| 4 | Form 12b-25(NT 10-Q) | 受理 2026-12-04 16:45:13(引け後)。重要な欠陥(複数、件数明記なし)、過去の ICFR 結論は依拠不可、過去の財務諸表の虚偽表示なし。延長期限は規則上 12-09 | 2026-12-04 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/0001045810-26-000095-index.htm |
| 5 | NVIDIA Q3 FY2027 実績 | 売上 $115,844M(+103% YoY、+20% QoQ)、DC $107.6B(92.9%)、粗利率 GAAP 74.8% / non-GAAP 74.9%、希薄化後 EPS $2.70 / $2.68 | 2026-10-25 終了、11-17 公表 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm |
| 6 | 同 Q4 FY2027 見通し | 売上 $130.0B ±3%($126.1〜133.9B、14 週、中央値は前期比 +12.2%)、粗利率 71.0〜72.0%、中国 DC compute ゼロ前提 | 2026-11-17 | 同上 |
| 7 | 供給コミットメント | $390B。FY27 残り 69、FY28 203、FY29 92、FY30 10、FY31 8、FY32 以降 8($B) | 2026-10-25 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm |
| 8 | 将来コミットメント合計 | $518B = 供給 390 + クラウド 28 + 未開始リース 74 + 株式投資 20 + 設備投資 6 | 2026-10-25 | 同上 |
| 9 | ネオクラウド契約と保証 | 条件付きネオクラウド契約 $32B($518B の外)。保証の最大エクスポージャー $118.0B = 105.0 + 9.5 + 3.5 | 2026-10-25 | 同上 |
| 10 | SEC 調査の報道 | WSJ 11/17(調査の存在)、Reuters 11/20(会計が焦点)。会社資料に機関名なし。すべて二次 | 2026-11-17 / 11-20 | https://theprint.in/world/exclusive-nvidias-accounting-is-a-focus-of-us-sec-investigation-sources-say/3104790/ |
| 11 | NVDA 株価・時価総額・PER | 終値 11/13 $162.85、11/20 $125.53、11/23 $165.05、12/04 $138.81(11/13 比 −14.8%)。時価総額 $3,352B(24.15B 株、発行済)。PER: GAAP 実績 14.91 倍、FY2027 予想 14.4 倍、FY2028 予想 8.4 倍(non-GAAP) | 2026-12-04 | price_data.md / https://stockanalysis.com/stocks/nvda/statistics/ |
| 12 | Anthropic の公開価格と日程 | $83.00(11/18 決定、仮条件 $70〜78 超)、11/19 Nasdaq「ANT」取引開始、11/20 決済 | 2026-11-18〜20 | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm |
| 13 | 売出・発行株数 | 基本 980,000,000 株(新株 956,351,354 + 売出 23,648,646)、オプション 147,000,000 株(全量行使)、計 1,127,000,000 株。同時私募 Class N 313,253,007 株 | 2026-11-18〜25 | https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm |
| 14 | 調達総額 | 基本 $81.34B、オプション後 $93.54B、私募 約 $26.0B を含め 約 $119.5B(手数料控除前) | 2026-11-20 | 同上 |
| 15 | 発行済株式数(全クラス) | 行使前 13,219,642,276 株、オプション行使後 13,366,642,276 株(424B4 ベース、二次。前者は 424B4 に文字列あり) | 上場時 | https://sec-api.io/insights/anthropic-ant-ipo-83-00-a-share-81-3bn-offering-and-first-trading-days-sec-filing-analysis |
| 16 | 完全希薄化株数と時価総額 | 完全希薄化 約 17.86B 株(当方推計、会社公表値なし)。12/04 終値 $126.00 で発行済 $1,684.2B、完全希薄化 約 $2,250B | 2026-12-04 | price_data.md / https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm |
| 17 | ロックアップ | 11/19 最大 3.15 億、12/15 3.03 億、2027-01-05 3.03 億、01-19 3.53 億、02-02 3.53 億株(4 回計 13.12 億、累計 16.27 億)。最終 2027-05-17(180 日)と 2027-11-18(365 日)。株数は二次 | 起点 2026-11-18 | https://fourweekmba.com/ai-lock-up-expiry-explained-anthropics-4-dates-worth-117b/ |
| 18 | 沈黙期間明け | 2026-12-14(上場日 + 25 日、TipRanks。二次) | 2026-12-14 | https://finance.yahoo.com/markets/stocks/articles/anthropic-stock-ant-back-above-211900077.html |
| 19 | Nasdaq-100 採用 | 12/03 発表、12/21 取引開始前に発効。年次入替え結果は 12/11 引け後 | 2026-12-03 | https://finance.yahoo.com/markets/stocks/articles/anthropic-pbc-join-nasdaq-100-010000958.html |
| 20 | 計算資源コミットメント | 総額 約 $900.9B(うち 約 $451.6B が 2030 年末まで、約 $70.7B が 12 か月以内)。相手先別(二次): Google 約 $121.3B、SpaceXAI 最大 $120.5B、Amazon $110.0B、Microsoft 最低 $47.2B | 2026-09-30(FWP 11-17 付) | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm |
| 21 | Broadcom リース | 2026 Lease Arrangement 約 $125.2B、これを含むマスター機器リース全体 約 $161.2B(いずれも 5 年、利息除く)。転換社債枠 最大 $42.0B | 同上 | https://www.sec.gov/Archives/edgar/data/2130357/000162828026072952/anthropicpbc-fwpukmaterials.htm |
| 22 | Amazon・Alphabet の持株 | Amazon 約 1.94B 株・14.6%(全転換時 約 3.48B 株・23.6%)、Alphabet 約 1.77B 株・13.4%。無議決権 Class N。行使後株数に対しては 約 14.5%・13.3% | 上場時 | https://finance.yahoo.com/technology/ai/articles/amazon-google-own-nearly-30-164417303.html |
| 23 | 両社の会計上の評価損益 | Amazon: 1〜9 月の評価増 $62.8B + 振替益 $4.5B、9/30 簿価 $238.7B(社債の公正価値 $146.2B + 優先株 $92.5B)。Alphabet: Q3 株式評価損 −$8,664M、1〜9 月その他損益 +$127.5B | 2026-09-30 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm / https://s206.q4cdn.com/479360582/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf |
| 24 | 計算資源の GW | Amazon: 最大 5GW、10 年で $100B 超、2026 年末までに 1GW 弱。Google/Broadcom: 2027 年から Broadcom 経由 約 3.5GW(「2027 年に追加 5GW」との関係は未解決) | 2026-04-20 / 04-06 | https://www.anthropic.com/news/anthropic-amazon-compute / https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm |
| 25 | Anthropic の売上指標 | Run-Rate Revenue 約 $81B(営業指標)。GAAP 売上 9M 2026 $33,242M、Q3 約 $17.0B、直近 12 か月 $35,282M | 2026-10-31 / 09-30 | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm |
| 26 | OpenAI 年換算売上 | 約 $50B(9 月末、11 月末とも)。報道ベース。クラウド提携先経由を含めない定義という点は Reuters 転電(2026-10-08、本文未確認)だけが根拠で、右の CNBC 記事には記載がない | 2026-09 末 / 11 末 | https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html |
| 27 | OpenAI の資金調達 | 目標を約 $20B・評価額 $1.25 兆に引下げ(10/31 報道)、11/12 に $15B 調達・未クローズ、12/01 に未クローズ・期限延長・IPO 2027 年上期と報道。$1.25 兆は EV ではない | 2026-10-31 / 12-01 | https://news.bgov.com/private-equity/openai-funding-goal-cut-by-10-billion-as-ai-stocks-dip-ft-says / https://www.coindesk.com/markets/2026/12/01/openai-struggles-to-close-usd20-billion-round-after-cutting-valuation |
| 28 | OpenAI Q3 損益 | 売上 約 $10B、営業損失 $10.9B(WSJ 11/10)。株式報酬込み 約 $13.5B(FT 12/1)。未監査 | 2026 年 7〜9 月 | https://www.thestar.com.my/tech/tech-news/2026/11/11/openai-posts-steep-losses-even-as-quarterly-revenue-rises-to-10-billion-wsj-reports |
| 29 | 12/03 WSJ 報道の表現 | 「社内 Q4 売上目標の達成に苦戦、約 20% 下回る」。Q4 は未了で「未達」と書かない。報道は 12/3 夜、値動きは 12/4 | 2026-12-03 / 04 | https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html |
| 30 | Cerebras と OpenAI | 2025 年 12 月の Master Relationship Agreement。確約 750MW + オプション 1.25GW(2030 年末まで、計 2.0GW)。運転資金ローン 約 $1.0B(年 6%、残高 $829.1M)、ワラント 33,445,026 株 | 2026-09-30 | https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm |
| 31 | Jalapeño | 発表 2026-06-24、初回結果 08-25。最初の RTL からテープアウトまで 9 か月。GB200 比 約 1.9 倍(GPT-OSS 120B、定格電力で正規化、自社計測)。2027 年 1.3GW、2028 年に後継込み 5GW 超(Broadcom 説明会、二次) | 2026-06-24 / 08-25 | https://openai.com/index/OpenAI-broadcom-jalapeno-inference-chip/ / https://openai.com/index/jalapeno-first-results/ |
| 32 | 11/04〜05 の急落 | 原因は中間選挙(民主党が上下両院)と DC 建設規制の懸念。11/05: S&P500 −4.36%、Nasdaq 総合 −5.52%、Nasdaq-100 −6.36%、SOX −12.25%、NVDA −9.3% | 2026-11-05 | https://www.cnbc.com/2026/11/04/stock-market-today-live-updates.html |
| 33 | 11/20 と 11/23 | 11/20: Reuters の SEC 会計調査報道ほか。S&P500 −3.70%、Nasdaq-100 −5.61%、SOX −10.73%、NVDA −14.0%。11/23: Huang 氏復職。S&P500 +4.73%、Nasdaq-100 +6.86%、SOX +14.03%、NVDA +31.5% | 2026-11-20 / 11-23 | https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html / price_data.md |
| 34 | 12/04 | S&P500 −1.47%、Nasdaq 総合 −2.37%、Nasdaq-100 −2.59%、SOX −6.40%。NVDA −7.81%、AVGO −7.82%、AMD −8.01%、CBRS −17.7%、ANT +4.1%。材料は 10-Q 遅延見込み報道、WSJ の OpenAI 報道、雇用統計 −6 千人 | 2026-12-04 | https://cnbc.com/2026/12/03/stock-market-today-live-updates.html / price_data.md |
| 35 | 輸出規制 | 遠隔利用の暫定最終規則 91 FR 74970 は 11/19 官報掲載・発効。Megaspeed など 7 社の Entity List 追加 91 FR 76148 は 11/23 発効、11/25 掲載 | 2026-11-19 / 11-25 | https://www.federalregister.gov/documents/full_text/text/2026/11/19/2026-23529.txt / https://www.federalregister.gov/documents/full_text/text/2026/11/25/2026-23999.txt |
| 36 | 政策金利と長期金利 | FF 誘導目標 3.75〜4.00%(2026-09-16 に今局面で初の利上げ、10/28 据え置き、次回 12/8〜9)。米 10 年債終値 11/13 5.15%、11/20 4.91%、12/04 5.02%(Yahoo、二次) | 2026-09-16 / 12-04 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm |
| 37 | HBM と CoWoS | HBM 売上シェア 2Q26: SK hynix 50%、Samsung 33%、Micron 18%(2Q25 は 64 / 15 / 21)。CoWoS: 2026 年 月 13 万枚超 → 2027 年目標 月 20 万枚(台湾紙) | 2Q26 / 2026-10-27 | https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share / https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/ |
| 38 | TrendForce の予測 | 12/04: 2027 年 AI サーバー出荷成長率 36% → 約 30%、2028 年 約 10%。2027 年の ASIC 出荷は北米 4 大 CSP +85%。ASIC 搭載機は AI サーバー出荷台数の 27.8%(2026 年、のち約 27%) | 2026-12-04 / 03-18 | https://www.trendforce.com/presscenter/news/20261204-13338.html / https://www.trendforce.com/presscenter/news/20260318-12976.html |
| 39 | 大手クラウドの 2026 年設備投資 | Amazon 約 $220B(現金ベース)、Alphabet $195〜205B、Microsoft 暦年 約 $170B、Meta $135〜145B。単純合計 $720〜740B(定義不統一)。2027 年の金額は未公表 | 2026-10 下旬 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx |
| 40 | TSMC・Broadcom・ASML・SK hynix | TSMC 3Q26 売上 NT$1,494.24bn(+50.9%)、粗利率 66.4%。Broadcom FY2026 Q3(2026-08-02 終了)売上 $29,591M、AI 半導体 $16.7B、Q4 見通し 約 $34.8B(AI $21.7B)、決算 12/9 引け後。ASML 3Q26 売上 €11,662.0m、粗利率 57.5%。SK hynix 3Q26 売上 ₩104.6155 兆、営業利益 ₩83.3338 兆、発行済 706,799,093 株 | 各社直近四半期 | https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm / https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000076/avgo-08022026x8kxex99.htm / https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/financial_statementsxusx.htm / https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm |

## 4. ファクトシートに加えた編集の記録(40 か所)

facts_anthropic_openai.md(7)
1. 第 4 節 Broadcom: 「どちらが最終版かは未解決」→ $125.2B は 2026 年契約単体、$161.2B はそれを含むマスター機器リース全体、両方 424B4 にあると明記(矛盾 1)。
2. 第 6 節 未解決: Broadcom リースの行を「解決済み」に変更(矛盾 1)。
3. 第 4 節 ロックアップ: 出典を「FourWeekMBA 2026-11-24」→「2026-11-21」+ URL、「うち 12/15〜02-02 の 4 回で 約 1.31B 株」を追記(矛盾 9)。
4. 同: 「上場翌営業日から」→「条件決定日の翌取引日(11/19=上場日)から」(矛盾 9)。
5. 第 6 節: 「FourWeekMBA(2026-11-24)は検証記録に URL がない」→ 11/21 付で URL ありと訂正(矛盾 9)。
6. 第 4 節 大株主: 比率の分母(行使前 13.22B 株)と行使後ベースの 14.5%・13.3% を追記(矛盾 2)。
7. 第 3 節 発行済株式数: 13,219,642,276 が 424B4 本文にあることを追記(矛盾 2)。

facts_vertiv_eaton_alphabet_amazon.md(4)
8. 第 2 節 派生値: Amazon 持分を「1,920.5M 株 $242.0B + 1,563.6M 株 $197.0B」→ 最終目論見書ベース「約 1.94B 株 約 $244B + 約 1.54B 株 約 $194B(計 約 $438B)」、旧値は $74 前提と注記(矛盾 2)。
9. 第 5 節 訂正 2: 「確度 中、未解決」→ 統一値(14.6% / 13.4% / 23.6%、発行済 13,219,642,276・13,366,642,276 株)を追記(矛盾 2)。
10. Z1 行: re:Invent「11/30〜12/3」→「11/30〜12/4」+ AWS 公式 URL(矛盾 8)。
11. 第 4 節 今後の日付: 12/15 の解除株数(最大 3.03 億株)と出典を追記(矛盾 9)。

facts_market_timeline.md(14)
12. M3: 「11/12 の Huang 氏辞任」→「11/12 公表(8-K 報告日 11/11、提出 11/12)」(矛盾 4)。
13. M3: 「11/23: 取締役会が全会一致で…即日復帰(8-K Item 5.02)」→ 報告日 11/22・提出 11/23、「全会一致」は Ex.99.1(矛盾 4)。
14. M3 その後: 12/4 の開示に「引け後(EDGAR 受理 16:45:13)」を追記(矛盾 3)。
15. M4: 「12/4: Nvidia が NT 10-Q 提出」→ 場中は Semafor の遅延見込み報道、NT 10-Q の受理は引け後で終値に未反映(矛盾 3)。
16. タイムライン 11/12 行: 辞任の報告日 11/11、提出・公表 11/12 を明記(矛盾 4)。
17. タイムライン 11/23 行: 復帰の報告日 11/22 を追記(矛盾 4)。
18. タイムライン 12/4 行: NT 10-Q の受理は引け後 16:45:13 と追記(矛盾 3)。
19. 第 2 節 Nvidia 決算: 中央値の前期比 +12.3% → +12.2%(矛盾 13)。
20. 第 6 節 未解決: AEHR 12/1 の原因を OpenLight 受注と記載(矛盾 10)。
21. 第 2 節 ロックアップ: 11/19 分の最大 3.15 億株と累計 16.27 億株を追記(矛盾 9)。
22. 第 3 節 12: 「2/2 までに最大 13.12 億株」→「12/15〜2/2 の 4 回で最大 13.12 億株(11/19 分は別)」(矛盾 9)。
23. 第 2 節 IPO: $83・9.8 億株の一次出典、オプション後 $93.54B、総額 約 $119.5B を追記(矛盾 7、18)。
24. 第 6 節 設備投資: 4 社の数値は vertiv シートの会社資料で確認済みと追記(矛盾 14)。
25. タイムライン 11/4 行: CAMT −9.7% に「同日に Q3 決算を発表」を注記(矛盾 20)。

facts_nvidia.md(5)
26. 第 4 節 当局: Entity List 追加は官報で確認できると訂正、SEC 報道の媒体と日付(WSJ 11/17、Reuters 11/20、NBC 12/1)を追記(NBC 12/1 は後に撤回。追補を参照)(矛盾 5、15)。
27. N3: 「11/11 は受理日、公表は 11/12」→「11/11 は取締役会が辞任を受理した日(8-K の報告日)で、公表と 8-K 提出は 11/12」(矛盾 4)。
28. 第 4 節 ASIC: 「TrendForce への帰属は不明確」→ 27.8% は TrendForce 2026-03-18 リリースで確認(矛盾 12)。
29. 第 4 節 規制: 「独立委員会の調査(11/08 開始)」→「取締役会の独立調査(11/08 開始。委員会設置は 11/10 と CNBC、二次)」(矛盾 16)。
30. 第 6 節: 個別出資額のうち Anthropic 上場時私募 約 $10.0B は一次に記載と追記(矛盾 19)。

facts_tsmc_asml_broadcom_skhynix.md(3)
31. 第 4 節 Broadcom: 「OpenAI の売上未達報道」→「売上が社内目標を下回っているとの報道(WSJ 12/3 夜。未達とは断定しない)」(矛盾 6)。
32. 第 6 節: 3.5GW の 8-K は ai_chip_design 側が原文確認済みと追記、「2028 年 5GW 超」は OpenAI の数字と注記、未解決は維持(矛盾 11)。
33. 第 4 節 Broadcom 財務: 転換社債枠 $42,000m は Anthropic の目論見書の「最大 $42.0B」と一致と追記(矛盾 17)。

facts_cerebras_aaoi_poet.md(3)
34. C3: 「OpenAI の収益未達報道」→「売上が社内目標を下回っているとの報道(WSJ 12/3 夜)」(矛盾 6)。
35. X8: 同じ表現の修正(矛盾 6)。
36. 第 6 節: 「元報道の媒体は未確認」→ WSJ 12/3 夜(CNBC 経由で他シートが確認)(矛盾 6)。

facts_ai_chip_design.md(4)
37. D5 の確度欄: 「$83 は二次で中」→ 価格決定 FWP で一次確認済み(矛盾 7)。
38. 第 2 節 Anthropic: 「公開価格 $83(二次情報)」→ 一次(矛盾 7)。
39. 第 6 節 二次情報のみ: 公開価格・上場日は anthropic シートが一次で確認済みと修正(矛盾 7)。
40. 第 6 節 未解決: Broadcom リースを「解決済み」に変更し、3.5GW と 5GW の未解決を新規追記(矛盾 1、11)。

facts_camt_acmr_aehr_soph.md: 編集なし。

## 5. 残る未解決・留意点

- 未解決(両シートに明記): Anthropic の Broadcom 経由計算資源「約 3.5GW」(8-K)と「2027 年に追加 5GW」(説明会書き起こし)の関係。
- 二次情報のまま: Amazon・Alphabet の持株数と比率(424B4 本体は容量超過で未読)、ロックアップ株数、Anthropic の完全希薄化株数(推計 17.86B 株と報道逆算 18.0〜18.1B 株)、データサイトの発行済 13.68B 株との差、OpenAI の全数値。
- 本監査で開いた出典: EDGAR の NT 10-Q 提出インデックス、NVIDIA の 8-K 一覧、FourWeekMBA(11/21)、AWS re:Invent FAQ、Anthropic の FWP(11/12 提出、英国向け資料)、Unite.AI、sec-api.io(冒頭 10 万字のみ)、EDGAR 全文検索 3 件。424B4 本体は開いていない(全文検索で文字列の存在を確認したのみ)。
- NT 10-Q の受理時刻 16:45:13 の時間帯表示は EDGAR にないため、「引け後」は EDGAR の通例(米東部時間)に基づく。
- CAMT の 11/4 −9.7%、ANT の 11/30 +15.9% の原因は未確認。
- NVDA の期末発行済株式数(24.1B と 24.15B、差 0.2%)は nvidia シート内で未解決のまま。
- git の作業ツリーには verification_tsmc_asml_broadcom_skhynix.md の変更(+37 行)が表示されるが、本監査の開始前(08:53)の更新で、本監査では編集していない。

## 追補(2026-12-06、最終査読での修正)

- 判定基準の統一: G1(Alphabet)と Z1(Amazon)の判定を「正確」から「概ね正確(定義・提供元に依存)」に改めた。終値とデータサイト表示の予想 PER という同じ種類の主張が、N5・T3・A2・B2・S2 では「概ね正確」とされていたため。集計は 正確 23 件、概ね正確 16 件、一部誤り 4 件(合計は変わらず 43 件)。
- OpenAI の年換算売上の定義: 「クラウド提携先経由の売上を含めない」という点は CNBC(2026-12-04)の記事には書かれておらず、根拠は FT の報道を伝える Reuters 転電(US News 掲載、2026-10-08)の検索結果だけである(本文は HTTP 503 で未確認)。該当箇所の出所を改めた。
- トークン単価: Fortune(2026-09-09)の記事本文を確認し、指数は 3 月のピーク $1.15 から 68 セントへ約 41% 下落、8/1 以降 OpenAI は 38% 下落して 48 セント、Anthropic は 22% 下落して 90 セント、に改めた(以前の「ピーク比 −48%」は検索要約の読み違い)。
- NVIDIA への司法省の召喚状: 確認できたのは Yahoo Finance の見出しだけ(本文未読)。NVIDIA のファクトシートの「NBC 12/1」は出所を特定できず削除した。

