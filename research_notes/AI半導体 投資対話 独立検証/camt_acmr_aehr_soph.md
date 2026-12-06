# Camtek (CAMT) / ACM Research (ACMR) / Aehr Test Systems (AEHR) / SOPHiA GENETICS (SOPH) 検証ノート(最終版)

- 作成: 2026-11-14 着手(暫定版)→ 2026-12-06 に再調査のうえ全面書き換え。主張の基準日は 2026-11-13/14、追跡期間は 2026-12-06 まで(直近の米国終値は 2026-12-04)。
- 株価はすべて「Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md」。時価総額・倍率は本ノートで「一次資料の株数 × price_data.md の終値」から再計算した値(計算値)。
- 出典の確認方法の表記: 【開】= 2026-12-06 にページを開いて本文を確認、【検】= 検索結果のスニペットのみ(本文未確認)。データサイトの倍率は 2026-12-04 終値ベースの現在値で、11/13 値は別途再計算した。
- 暫定版からの主な訂正: (1) AE1 の「会計年度末は5月末なので『2027年6月期』は誤り」という暫定判定は誤り。Aehr は会計年度末を5月末→6月末に変更済みで、主張の「2027年6月期」は正しい。(2) SO1 の出典を転載サイト(二次)から SEC Form 6-K 添付の原文(一次)に差し替えた。(3) AEHR の「TTM売上 $50.0M」はデータサイトの旧値(FY2026通期)で、実際の直近12〜13か月売上は約 $72.6M。

## 判定サマリー表

| ID | PDFの主張 | 判定(11/13時点) | 確認できた事実 | その後の変化(〜12/6) | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|---|
| CA1 | Camtek 2026年7–9月期: 売上$161M、GAAP営業利益率24.7%、2027年売上見通し$800M超、時価総額約$4.6B(2027年予想売上の約5.8倍) | 概ね正確 | Q3 2026売上 $161.3M(前年比+28%、前期比+21%)、GAAP営業利益 $39.8M=24.7%(non-GAAP $47.5M=29.5%)。「2027年 over/exceed $800 million」は**会社自身の初期見通し**(2026-10-14 の事前開示と SEMICON West 投資家説明会で提示、11-04 決算で再確認)。アナリスト平均も $807.4M。Q4 2026 ガイダンス 約$180M(+40% YoY)、通期2026 約$595M。時価総額(計算値)は 46,725,239株 × $101.73 = **$4.75B**(主張 $4.6B より約3%大きい)、$800M 対比 **5.94倍**(主張 5.8倍)。希薄化後(51.5M株)では $5.24B | 新しい決算・ガイダンス変更なし。12-04 終値 $99.21 → 時価総額 **$4.64B**、$800M 対比 5.79倍(偶然、主張の数字とほぼ一致)。11/18 Northland が Outperform へ格上げ(目標$130)、11/18–24 に筆頭株主 Priortech が 165,467株を市場買付(20.94%へ)、12/3 Goldman Sachs が Sell へ格下げ(目標 $125→$105)。株価は 11/20 に $89.20(期間安値)まで下落後に反発 | https://www.sec.gov/Archives/edgar/data/0001109138/000117891326005000/zk2636329.htm ; https://www.sec.gov/Archives/edgar/data/1109138/000117891326004767/zk2636225.htm ; https://www.sec.gov/Archives/edgar/data/1109138/000117891326005355/xslSCHEDULE_13D_X02/primary_doc.xml | 2026-11-04 ; 2026-10-14 ; 2026-11-25 | 一次(Form 6-K、Schedule 13D/A)【開】 |
| CA2 | (分析材料)先端パッケージ検査・計測での地位、競合、顧客・地域集中、転換社債、株数推移 | 分析材料 | 2025年売上 $496.1M のうち中国 $243.9M(49%)、アジア太平洋(その他)$169.0M、韓国 $36.9M(2024年 $117.1M から急減)、米国 $28.8M、欧州 $17.4M。10%超顧客は2025年1社(11%)、2024年3社(15%/10%/10%)。「売上の約50%がAI向け製品」。2030年満期 0% 転換社債 $500M(転換価格 約$109.34、潜在 約4.57M株=発行済の約9.8%)。株数 45,828,133(2025-12-31)→ 46,725,239(2026-09-30)で9か月 +2.0%。Priortech 20.66%、Chroma 16.79%(2026-03-05) | Priortech 持分 20.94% へ上昇(11/24 時点)。Goldman の格下げ理由は「Onto 対比の割高感」と「中国への大きなエクスポージャー」と報道【検】 | https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm ; https://www.sec.gov/Archives/edgar/data/1109138/000117891326004769/zk2636226.htm | 2026-03-19 ; 2026-10-14 | 一次(Form 20-F、Form 6-K 投資家資料)【開】 |
| AC1 | ACM Research 2026年7–9月期: 売上+36.6% YoY、粗利率41.5%、時価総額はTTM売上の約2.9倍(約$3.3B) | 正確 | Q3 2026売上 $367.7M(+36.6%)、GAAP粗利率 41.5%(non-GAAP 41.6%、前年 42.0%)。時価総額(計算値)70,011,158株 × $47.95 = **$3.36B**、TTM売上 約$1.14B → **2.95倍**。補足: GAAP純利益(ACM帰属)は $1.5M・EPS $0.02 にとどまる(短期投資の未実現損失 $39.1M が主因。non-GAAP は $40.5M・$0.55)。通期2026ガイダンスは $1.24–1.28B へ上方修正 | 12-04 終値 $41.62 → 時価総額 **$2.91B**、TTM売上の 2.56倍(−13.2%)。11-24 の 8-K で子会社 ACM上海の Q3 説明会記録を開示(受注残 RMB 17.073B、+88.2%;2027年売上見通しは 2027年1月に開示予定)。12/4 の −9.4% は半導体装置株全体の下落と同時【検】。新ガイダンスなし | https://www.sec.gov/Archives/edgar/data/0001680062/000162828026070600/acmr-q32026xearningsreleas.htm ; https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm ; https://www.sec.gov/Archives/edgar/data/1680062/000162828026075712/recordsofinvestorrelatio.htm | 2026-11-05 ; 2026-11-06 ; 2026-11-24 | 一次(Form 8-K、Form 10-Q)【開】 |
| AE1 | Aehr 2026年9月期四半期: 売上$33M(+200% YoY)、2027年6月期の売上見通し$150M、時価総額約$1.9B(予想売上の約12.5倍) | 正確 | FY2027 Q1(2026-09-25 終了)売上 $33.0M、前年 $11.0M 比 +200%(比較対象は 2025-08-29 終了四半期)。FY2027 ガイダンスは $150M(従来 $130–150M)、non-GAAP純利益は売上の20%以上。**会計年度は 2026年から6月末(6/30に最も近い金曜)へ変更**され、FY2027 は 2026-06-27〜2027-06-25。主張の「2027年6月期」は正しい。受注 $46.7M、受注残 $100.9M(実効 $109.3M、11/1時点)。時価総額(計算値)32,794,791株 × $56.98 = **$1.87B**、$150M 対比 **12.46倍** | 12-04 終値 $51.43 → **$1.69B**、$150M 対比 11.2倍(−9.7%)。12/1 に OpenLight Photonics から FOX-XP 量産セルの初受注を発表(株価 +16.5%)。それ以外の ±10% 超の変動(11/16、11/20、11/23、11/24、12/4)は NVDA・MU 等と同方向で、個別材料は確認できず。次回決算は 2027-01-07 予定(データサイト推定) | https://www.sec.gov/Archives/edgar/data/0001040470/000165495426009385/aehr_ex991.htm ; https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm ; https://www.valuethemarkets.com/news/press-releases/aehr-test-systems-receives-first-fox-xp-production-wafer-lev | 2026-11-02 ; 2026-11-06 ; 2026-12-01 | 一次(Form 8-K Ex.99.1、Form 10-Q)【開】;二次(プレスリリース転載)【開】 |
| SO1 | SOPHiA GENETICS 2026年7–9月期: 売上+25% YoY、NDR 118%、純損失$20.3M、時価総額約$700M | 正確 | Q3 2026売上 $24.3M(+25%、恒常為替 +26%)、Net Dollar Retention 118%(前年 108%)、純損失 $20.3M(+1%)、調整後EBITDA損失 $6.1M(31%改善)。時価総額(計算値)85,658,321株 × $8.21 = **$703M**。通期売上ガイダンスは $94–96M の上限、調整後EBITDA損失 $29–32M、2027年下期に調整後EBITDA黒字化目標 | 12-04 終値 $6.45 → **$553M**(−21.4%)。11/16(−9.4%)と 11/19(−10.6%)の下落について会社発表・SEC提出書類は確認できず(11/12 以降の新規 6-K なし)。11/30 に MGI Tech との協業リリースのみ【検】。ガイダンス変更なし | https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex993q32026.htm ; https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex992q32026.htm | 2026-11-03 | 一次(Form 6-K Ex.99.3 プレスリリース、Ex.99.2 MD&A)【開】 |
| X1 | 4銘柄の株数(基本・希薄化後)、EV/売上(実績・予想)、PER | 分析材料 | 下記 X1 節の表を参照。基本株数: CAMT 46.73M(2026-09-30)、ACMR 70.01M(2026-11-02)、AEHR 32.79M(2026-11-02)、SOPH 85.66M(2026-09-30)。希薄化後加重平均: CAMT 51.50M、ACMR 73.63M、AEHR 33.52M、SOPH は赤字のため希薄化後=基本 | 11/13→12/04 で株数の新規開示なし。倍率は株価下落分だけ低下(CAMT −2.5%、ACMR −13.2%、AEHR −9.7%、SOPH −21.4%) | 各社の提出書類(上記)+ https://stockanalysis.com/stocks/camt/statistics/ ほか各銘柄 | 2026-11-02〜11-25 ; データサイトは 2026-12-05 更新 | 一次(株数)【開】;二次(コンセンサス・TTM)【開】 |
| X2 | (分析材料)各社の強気・弱気の論拠 | 分析材料 | 下記 X2 節参照。最大の論点: CAMT=中国49%・競合大手、ACMR=中国ほぼ100%・Entity List・上場子会社 72.8% 保有、AEHR=上位2社で売上の72.6%・高倍率、SOPH=赤字継続と大幅な株数増加 | — | 各社 20-F / 10-K / 10-Q(上記) | 2026-03〜2026-11 | 一次【開】 |
| X3 | 2026-11-14〜12-06 の出来事と大きな株価変動の理由 | 分析材料 | 下記 X3 節参照。4社とも期間中に新しい決算・ガイダンス変更はなし。個別材料として確認できたのは CAMT(格上げ・格下げ・大株主買付)、ACMR(ACM上海の説明会記録)、AEHR(OpenLight 受注)。SOPH の 11/16・11/19 の急落は個別材料を確認できず | — | 下記参照 | 2026-11-18〜12-03 | 一次・二次混在 |

## CA1: Camtek の 2026年7–9月期の数字、2027年見通しの出所、時価総額

### Takeaway
売上・営業利益率・2027年見通しは一次資料と一致し、2027年「$800M超」はアナリスト予想ではなく会社自身の初期見通し。時価総額だけが主張($4.6B)より約3%大きく、11/13 終値では $4.75B(5.9倍)だった。

### Cited Findings
- Q3 2026: 売上 "Record revenues of $161.3 million"(+28% YoY、Q3 2025 は $126.0M)、GAAP営業利益 $39.8M=24.7%、non-GAAP営業利益 $47.5M=29.5%、GAAP純利益 $42.8M($0.84/希薄化後株)、non-GAAP純利益 $50.3M($0.99)、Q4 ガイダンス "approximately $180 million"、通期2026 "approximately $595 million"、2027年 "initial outlook for 2027 revenue to exceed $800 million"。現金・預金・有価証券 $877.1M、転換社債 $489.2M(2026-09-30)、GAAP希薄化後加重平均株数 51,498千株 — [Form 6-K 2026-11-04](https://www.sec.gov/Archives/edgar/data/0001109138/000117891326005000/zk2636329.htm)【開・一次】
- 2027年見通しの初出は 2026-10-14 の事前開示: Q3 売上 "$160-161 million"、Q4 "approximately $180 million, up 40% year-over-year"、2027年は "over $800 million"(2026年比 35%超の成長)、"Since the beginning of the year, the Company has received orders of over $800 million"。CEO Rafi Amit のコメント付き、CFO Moshe Eisenberg 署名 — [Form 6-K 2026-10-14](https://www.sec.gov/Archives/edgar/data/1109138/000117891326004767/zk2636225.htm)【開・一次】
- 同日の投資家説明会資料: 新しい長期モデルは「約3年で年商 約$1.2B」、non-GAAP粗利率 51–52%、営業利益率は資料内で 27–28% と 34–36% の2種類の記述があり要約モデルの読み取りでは確定できず(資料は "should not be viewed as a guarantee of future performance or as guidance" と注記) — [Form 6-K 投資家資料 2026-10-14](https://www.sec.gov/Archives/edgar/data/1109138/000117891326004769/zk2636226.htm)【開・一次】
- 発行済株式数 46,725,239株(2026-09-30 時点、11-04 の 6-K 記載として 13D/A が引用) — [Schedule 13D/A 2026-11-25](https://www.sec.gov/Archives/edgar/data/1109138/000117891326005355/xslSCHEDULE_13D_X02/primary_doc.xml)【開・一次】
- 終値 $101.73(2026-11-13)、$99.21(2026-12-04) — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md【二次】
- アナリスト平均: 2026年売上 $596.48M、2027年 $807.44M、non-GAAP EPS 2026年 $3.61・2027年 $5.13(S&P Global 集計、2026-12-05 更新) — [stockanalysis.com forecast](https://stockanalysis.com/stocks/camt/forecast/)【開・二次】
- 計算値: 時価総額 11/13 = 46,725,239 × $101.73 = $4,753M、12/04 = $4,636M。$800M 対比 5.94倍 / 5.79倍。希薄化後(51.498M株)では $5,239M / $5,109M。

### Inferences
- 主張の「$4.6B・5.8倍」は 11/13 時点では約3%過小(株価が $98〜99 の日の値に相当)。丸め誤差の範囲を少し超えるが結論を変える差ではないため「概ね正確」。
- 2027年見通しは会社発表だが「initial outlook」であり、説明会資料は長期モデルを「ガイダンスではない」と明記している。受注 $800M 超(2026年初来)という裏付けはあるが、受注残の金額は非開示【検: 決算説明会の要約】。

### Gaps
- Q3 決算説明会の逐語録は未確認(要約サイトのスニペットのみ)。HBM・ハイブリッドボンディングについての発言(「ハイブリッドボンディングは2027年には大きく寄与せず 2028年以降」)は二次要約 [TradingKey](https://www.tradingkey.com/news/transcripts/262276600-) / [MarketBeat](https://www.marketbeat.com/instant-alerts/transcript-camtek-q3-earnings-call-highlights-2026-11-04/)【検】に基づく。

## CA2: Camtek の競争上の地位・集中・転換社債・株数(分析材料)

### Takeaway
先端パッケージ向け検査・計測で OSAT を中心に強い地位を主張しているが、売上の49%が中国、韓国向けは2025年に約3分の1へ急減しており、地域の振れが大きい。希薄化は年2〜4%と緩やかで、転換社債の潜在株は約10%。

### Cited Findings
- 地域別売上(千ドル): 2025年 中国 243,935 / アジア太平洋 168,965 / 韓国 36,888 / 米国 28,836 / 欧州 17,448 / 合計 496,072。2024年 中国 132,556 / アジア太平洋 133,772 / 韓国 117,135 / 米国 29,282 / 欧州 16,489 / 合計 429,234。アジア太平洋が約91%、中国が49% — [Form 20-F FY2025(2026-03-19 提出)](https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm)【開・一次】
- 顧客集中: "In 2025, one customer accounted for 11% of total revenues."、2024年は3社(15%、10%、10%)、2023年は1社(15%)。顧客名は非開示 — 同 20-F【開・一次】
- "Approximately 50% of our revenues are generated from products supporting the production of artificial intelligence" 用途 — 同 20-F【開・一次】
- 製品: Hawk(2025年2月発売、Chiplets・HBM・Hybrid Bonding 向け、150nm 欠陥検出、12ミクロン未満ピッチのマイクロバンプ5億個の計測)、Eagle G5(2024年9月発売)、MicroProf AP(FRT 計測) — 同 20-F【開・一次】
- 転換社債: 2030年満期 0.00% 転換社債 $500M(2025-09-11 クローズ、$75M の追加オプション行使込み)。2026年満期債は 2025年9月に約 $167.1M を買い戻し。20-F は 2026-03-04 時点の残高を「$63,000」と記載(要約モデルの読み取り。単位の読み違いの可能性あり、未確認) — 同 20-F【開・一次】
- 2030年債の当初転換レートは $1,000 あたり 9.1455株(転換価格 約$109.34、2025-09-11 終値に約30%のプレミアム) — [Form 6-K(2025年9月)](https://www.sec.gov/Archives/edgar/data/1109138/000117891325003304/exhibit_99-1.htm)【検・一次資料のスニペット】。計算値: $500M × 9.1455/1000 = 約4.57M株(発行済の約9.8%)。12/04 終値 $99.21 は転換価格を下回る。
- 株数: 45,828,133株(2025-12-31、20-F 表紙)→ 46,725,239株(2026-09-30)。9か月で +2.0%(計算値)。データサイトでは前年比 +3.93% — [stockanalysis.com statistics](https://stockanalysis.com/stocks/camt/statistics/)【開・二次】
- 大株主: Priortech 20.66%(9,617,787株)、Chroma 16.79%(2026-03-05 時点)。合計 38.04% — 同 20-F【開・一次】
- 会社の自己評価(投資家資料): 2D検査と3Dバンプ計測で "leading capabilities"、OSAT で "Dominant position"、高機能先端パッケージが事業の60–70%、顧客の50%超が OSAT、設置台数 約4,000台、HBM4/HBM4e のバンプ高さ計測の基準機と主張。2026年4月に AI ソフト企業 Visual Layer を買収 — [Form 6-K 投資家資料 2026-10-14](https://www.sec.gov/Archives/edgar/data/1109138/000117891326004769/zk2636226.htm)【開・一次(会社の主張)】
- 競合: 20-F の読み取れた範囲(0〜200,000字)では競合の社名は確認できず。二次情報では KLA、Onto Innovation、Applied Materials 等が挙げられている — [finimize](https://finimize.com/content/camt-asset-snapshot)【検・二次】。Goldman は 12/3 の格下げで Onto Innovation(Buy)対比の割高感と中国への "outsized exposure" を挙げたと報道 — [TipRanks/The Fly](https://www.tipranks.com/news/the-fly/camtek-downgraded-to-sell-from-neutral-at-goldman-sachs-thefly-news)【検・二次】

### Inferences
- 韓国向けが 2024年 $117.1M → 2025年 $36.9M と急減し、中国向けが $132.6M → $243.9M と急増した。HBM メーカー向け需要の波と中国 OSAT 需要への依存が同時に読み取れる(一次資料の数字からの推論)。
- 「市場支配的」という表現は会社資料の自己評価で、第三者のシェアデータは本調査では確認できていない。

### Gaps
- 先端パッケージ検査・計測の第三者シェア(Camtek / KLA / Onto)は信頼できる出典を確認できず(検索1回、低品質サイトのみ)。
- CoWoS に関する会社の具体的な数値開示は確認できず。
- 従業員総数は 20-F の読み取り範囲では未確認(データサイトでは 709人)。

## AC1: ACM Research の 2026年7–9月期、時価総額、中国依存、Entity List、上海子会社

### Takeaway
主張の3点(+36.6%、41.5%、約2.9倍・約$3.3B)はすべて一次資料と一致。ただし利益の中身(GAAP純利益は $1.5M)、売上のほぼ全量が中国本土、主要事業会社が Entity List 掲載、事業の実体が 72.8% 保有の上海上場子会社にあるという構造は主張に含まれていない重要な前提。

### Cited Findings
- Q3 2026: 売上 $367.7M(+36.6%)、出荷額 $343.5M(+30.6%)、GAAP粗利率 41.5%(前年 42.0%)、non-GAAP 41.6%、GAAP営業利益 $55.5M、non-GAAP $66.2M、ACM帰属純利益 GAAP $1.5M(前年 $35.9M)・non-GAAP $40.5M、希薄化後EPS GAAP $0.02・non-GAAP $0.55、希薄化後加重平均株数 73,629,630株。通期2026 売上ガイダンスを $1.125–1.175B → **$1.24–1.28B**(+38〜42%)へ上方修正。2027年見通しは未提示 — [Form 8-K Ex.99.1 2026-11-05](https://www.sec.gov/Archives/edgar/data/0001680062/000162828026070600/acmr-q32026xearningsreleas.htm)【開・一次】
- 株数: Class A 65,019,350株 + Class B 4,991,808株 = 70,011,158株(2026-11-02)。ACM上海の持分は 73.2%(2026-06-30)→ **72.8%**(2026-09-30)。2026-02-06 に ACM上海株 約480万株を1株 RMB160.00 で売却。非支配持分 $572.3M(2025年末 $466.1M)。Q3 の純利益 $6.3M のうち非支配持分帰属 $4.8M、ACM帰属 $1.5M。短期投資の未実現損失 $(39.1)M、持分法損失 $(7.1)M。"substantially all revenue was derived from customers in mainland China"。Q3 の上位顧客は「2社で売上の 37.3%(前年同期 38.9%)」と読める記載(要約モデルの読み取り。2社合計か個別かは原文再確認が必要) — [Form 10-Q 2026-11-06](https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm)【開・一次】
- Entity List: 2024-12-02 発効の米商務省 BIS 規則で、追加された140社に ACM Shanghai と ACM Korea(ACM上海の子会社)が含まれる。米国の輸出管理対象の品目を許可なく両社へ供給することが禁止。2025年末の持分は 74.6%。"We generate substantially all of our revenue through ACM Shanghai"。中国法上、ACM上海の配当は利益剰余金からのみ可能で税引後利益の10%を準備金に積む必要があり、純資産の一部を親会社へ移す能力は "significantly restricted" となり得る。顧客集中は2025年「4社で売上の 52.2%」、2024年「4社で 52.2%」、2023年「3社で 45.5%」(顧客名は読み取り範囲で未確認) — [Form 10-K FY2025(2026-03-02 提出)](https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm)【開・一次】
- ACM上海(688082)の Q3 説明会記録(2026-11-16 開催): 2026年1–9月の新規受注 +147% YoY、受注残 RMB 17.073B(2026-09-29、+88.20%)、2027年売上見通しは 2027年1月に任意開示予定、長期粗利率目標 42–48%、納期 約7〜8か月、臨港第2棟が Q4 2026 に生産開始(2棟合計で年産 約RMB 20B)、中国洗浄装置市場でシェア60%が長期目標 — [Form 8-K Ex.99.1 2026-11-24](https://www.sec.gov/Archives/edgar/data/1680062/000162828026075712/recordsofinvestorrelatio.htm)【開・一次】
- ACM上海の時価総額 CNY 126.79B、発行済 484.82M株、TTM売上 CNY 7.38B、純利益 CNY 1.20B(2026-12-04 終値ベース) — [stockanalysis.com SHA:688082](https://stockanalysis.com/quote/sha/688082/statistics/)【開・二次】
- ACM上海は 2026年4月に香港 H株上場計画を公表(発行済の最大7%+オーバーアロット)。11月以降の進展は確認できず — [Form 8-K 2026-04-17](https://www.sec.gov/Archives/edgar/data/1680062/000162828026025599/acmr-20260417.htm)【検・一次資料のスニペット】
- 計算値: 時価総額 11/13 = 70,011,158 × $47.95 = $3,357M(TTM売上 約$1.14B の 2.95倍)、12/04 = $2,914M(2.56倍)。

### Inferences
- ACMR 株主が持つのは「ACM上海の 72.8%」への間接持分。12/04 時点で ACM上海の時価総額 CNY 126.79B × 72.8% = CNY 92.3B。10-Q の配当換算(RMB 276.7M ≒ $40.9M【検】→ 約6.77元/ドル)を当てはめると約 $13.6B で、ACMR の時価総額 $2.91B はその約21%(為替レートは概算、為替の一次確認はしていない)。この差は資金移動の制約・中国A株の高い評価・Entity List などの構造要因による持株会社ディスカウントで、裁定で解消される性質のものではないとの分析がある【検・二次: [Substack](https://nazymaltbridge.substack.com/p/the-64-discount-hiding-inside-acm)】。
- ACMR の連結現金 約$1.3B の大半は ACM上海にあり、親会社株主が自由に使える現金ではない(10-K の資金移動制約の記載からの推論)。純現金を全額差し引く EV/売上(1.7〜2.1倍)は割安に見えすぎる可能性がある。

### Gaps
- 中国本土売上の正確な比率(%)と上位顧客の社名・個別比率は、10-K/10-Q の読み取り範囲では確認できず(「substantially all」「4社で52.2%」まで)。
- 顧客自身が Entity List に載っているかの記載は確認できず。Class B の議決権倍率も本調査では原文未確認。
- 12/4 の −9.4% の理由は「OpenAI の売上未達報道を受けた AI 関連・装置株の下落」とする記事のスニペットのみ【検: [Kalkine](https://kalkine.com/news/technology/acm-research-nasdaqacmr-stock-falls-53-pre-market-today-as-chip-equipment-shares-slide-on-ai-spending-worries)】。日付の一致は未確認。

## AE1: Aehr Test Systems の会計年度、直近四半期、受注、顧客集中、ATM、時価総額

### Takeaway
主張はすべて一次資料と一致し、暫定版が疑った「6月期」も正しい(2026年に会計年度末を5月末から6月末へ変更)。一方で売上の 72.6% が上位2社、時価総額は予想売上の 12.5倍(11/13)という集中と高倍率が同居している。

### Cited Findings
- FY2027 Q1("first quarter of fiscal 2027 ended September 25, 2026"): 売上 $33.0M("up 200% from $11.0 million")、受注 $46.7M(BB比 約1.4)、受注残 $100.9M、実効受注残 $109.3M(2026-11-01)、GAAP純利益 $7.2M($0.21)、non-GAAP純利益 $9.4M($0.28)、FY2027 売上ガイダンス "$150 million, compared with its previous guidance range of $130 million to $150 million"、non-GAAP純利益 "at least 20% of revenue"、"For fiscal 2027 ending June 25, 2027"、現金等 $105.1M — [Form 8-K Ex.99.1 2026-11-02](https://www.sec.gov/Archives/edgar/data/0001040470/000165495426009385/aehr_ex991.htm)【開・一次】
- 会計年度変更: 従来は「5月31日に最も近い金曜」終了、FY2027 から「6月30日に最も近い金曜」終了。FY2027 は 2026-06-27 開始・2027-06-25 終了。移行期間は 2026-05-30〜06-26 の1か月(売上 $638千、純損失 $(2,743)千)。前年比較は 2025-08-29 終了四半期を使用。発行済 32,794,791株(2026-11-02)。加重平均株数 基本 32,619千・希薄化後 33,520千。顧客集中(Q1): **Customer A 47.5%、Customer B 25.1%**(売掛金は A 44.3%、B 22.7%)。製品別: システム $17.3M / コンタクタ $13.5M / サービス $2.2M。地域別: アジア $22.2M / 米国 $8.8M / 欧州・中東 $2.0M。在庫 $53.1M。株式報酬 $1.88M — [Form 10-Q 2026-11-06](https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm)【開・一次】
- FY2026(2026-05-29 終了): 売上 $50.0M(FY2025 $59.0M、−15%)、純損失 $(7.1)M、受注残 $80.6M(前年 $15.2M)。10%超顧客は3社(26.3%、14.2%、10.9%)、上位5社で約70%。FY2025 は2社(38.6%、15.1%)、上位5社で約77%。ATM による普通株発行の純収入 $97.4M(1,942千株、平均 約$50/株は計算値)。期末株数 29,877千(2025-05-30)→ 32,480千(2026-05-29)= +8.7%。取締役会は 2026-04-02 に会計年度変更を承認 — [Form 10-K FY2026(2026-07-27 提出)](https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm)【開・一次】
- ATM: 2026-04-08 付の目論見書補足で最大 $60,000,000 の at-the-market 募集(代理人 William Blair、Craig-Hallum)。2026-02-27 時点の株数は 30,953,752株 — [424B5 2026-04-08](https://www.sec.gov/Archives/edgar/data/1040470/000165495426003353/aehr_424b5.htm)【開・一次】。2026-07-27 に自動発効の一括登録(S-3ASR)を提出 — [EDGAR 提出一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001040470&type=&dateb=&owner=exclude&count=40)【開・一次】
- AI プロセッサ向け顧客(決算説明会): (a) 主力ハイパースケーラー向けにパッケージレベル Sonoma を月12台超出荷、2品種目も認定通過、(b) 主力 AI アクセラレータ顧客からウェーハレベル FOX で8月に $22M の追加受注、(c) AI アクセラレータ/CPU/ネットワークプロセッサの大手が台湾 OSAT 向けに FOX-XP セル一式を購入、設置は2027年初、量産判断はその数か月後。ウェーハレベルバーンインは "we are really the only ones doing it right now"。Q2 の粗利率は Q1(non-GAAP 48.5%)より低下見込み。顧客名は非開示 — [Motley Fool 逐語録 2026-11-03](https://www.fool.com/earnings/call-transcripts/2026/11/03/aehr-test-systems-aehr-q1-2027-earnings-call-transcript/)【開・二次(自動書き起こしで誤記あり)】
- アナリスト平均: FY2027 売上 $150.45M・non-GAAP EPS $1.00、FY2028 売上 $202.5M・EPS $1.68(2026-12-05 更新) — [stockanalysis.com forecast](https://stockanalysis.com/stocks/aehr/forecast/)【開・二次】
- 計算値: 時価総額 11/13 = 32,794,791 × $56.98 = $1,869M($150M の 12.46倍)、12/04 = $1,687M(11.24倍)。

### Inferences
- 10-Q で発行済株数は 32,491千(06-26)→ 32,663千(09-25)→ 32,795千(11-02)と微増のみで、Q1 に ATM の利用は読み取れない(「Item 2: None」、キャッシュフローは発行費用の支払いのみ)。ただし S-3ASR が有効で、株価が高い局面で再び ATM を使う余地はある。
- 過去1年の株数増加率は FY2026 中 +8.7%、2025-05-30 → 2026-11-02 で +9.8%(計算値)。データサイトの「前年比 +3.68%」は加重平均ベースで実態より小さく見える。
- 売上 +200% の比較は 2026年6〜9月と 2025年6〜8月という異なる3か月同士で、会計年度変更の影響を含む。

### Gaps
- 2026-04 の $60M ATM 枠の消化額・残枠は確認できず(10-K/10-Q の読み取り範囲に記載なし)。
- Customer A・B の社名、AI プロセッサ向け売上の比率は非開示。
- 説明会の逐語録は自動書き起こしで、発言の細部は会社公式の録音での確認が望ましい。

## SO1: SOPHiA GENETICS の 2026年7–9月期、時価総額、資金繰り、黒字化の道筋

### Takeaway
主張の4点はすべて一次資料と一致。会社は 2027年下期の調整後EBITDA黒字化を掲げるが、IFRS純損失は四半期 $20M 規模のままで、2026年は公募と ATM で 1,520万株超を新規発行している。

### Cited Findings
- Q3 2026: "Revenue was $24.3 million, up 25% year-over-year on a reported basis"、"Net Dollar Retention increased to 118% in Q3 2026, up from 108% in Q3 2025"、"Net loss was $20.3 million, up 1% year-over-year"、調整後EBITDA損失 $6.1M(31%改善)、Q3 に新規コアゲノミクス顧客30件、累計551顧客、通期売上は $94–96M の上限、"crossing over to positive adjusted EBITDA in the second half of 2027"。1株損失 Q3 $(0.24)(前年 $(0.30))、9か月 $(0.81)。借入金 $48.1M、リース負債 $12.9M、累積損失 $(581.2)M、資本合計 $68.4M(2026-09-30) — [Form 6-K Ex.99.3 2026-11-03](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex993q32026.htm)【開・一次】
- 粗利率 65.7%(調整後 72.8%)、調整後EBITDA損失ガイダンス $29–32M(2025年は $41.5M)、北米売上 +45% — [PR Newswire 転載 2026-11-03](https://www.webull.com/news/15859670157925376)【開・二次】および上記 Ex.99.3
- 資金調達と負債: 2026年6月に公募 12,104,900株 × $4.75(純収入 $53.1M)。ATM で9か月間に 3,098,200株(純収入 $15.7M)。Perceptive のタームローンは残高 $50.0M(2024-05-02 に $15.0M、2025-06-25 に $35.0M)、2026-01-23 の改定で枠を $75.0M に拡大(未使用 $25M)、金利は Term SOFR(下限4%)+6.25%、満期は2029年5月、最低現金 $3.0M と売上高コベナンツあり、ワラントは 400,000株($4.9992)+75,000株($5.1829)ほか。現金及び現金同等物 $93.7M(2025年末 $70.3M)。9か月の営業CF −$32.3M、9か月の純損失 $61.95M。Guardant との特許訴訟は 2026-10-01 に一部取り下げ — [Form 6-K Ex.99.2(MD&A)2026-11-03](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex992q32026.htm)【開・一次】
- 発行済 85,658,321株(自己株式を除く、2026-09-30)。aMoon 系が 2026-11-10 に 192,541株を1株 $7.70 でブロック売却、aMoon Growth 系の保有は 5,318,023株(6.2%) — [Schedule 13D/A 2026-11-12](https://www.sec.gov/Archives/edgar/data/1823758/000117891326005168/xslSCHEDULE_13D_X02/primary_doc.xml)【開・一次】
- アナリスト平均: 2026年売上 $95.57M、2027年 $118.78M(+24%)、EPS 2026年 −$0.88、2027年 −$0.55(2026-12-05 更新)。TTM売上 $90.97M、TTM営業CF −$40.4M、FCF −$41.5M — [stockanalysis.com forecast](https://stockanalysis.com/stocks/soph/forecast/) / [statistics](https://stockanalysis.com/stocks/soph/statistics/)【開・二次】
- 計算値: 時価総額 11/13 = 85,658,321 × $8.21 = $703M、12/04 = $553M。

### Inferences
- 加重平均株数は Q3 2025 約67M株 → Q3 2026 約85M株(純損失÷1株損失からの逆算)で、前年比 約+26%の希薄化。
- 現金 $93.7M に対し営業CF は年 −$40M 規模、借入 $50M(変動金利 10%超)を抱える。未使用枠 $25M を含めれば 2027年下期の黒字化目標までの資金はあるが、目標は「調整後EBITDA」であり、IFRS純損失・フリーキャッシュフローの黒字化時期は示されていない。
- 決算当日(11/3)は EPS が市場予想未達として株価が下落したとの報道【検: [MarketBeat](https://www.marketbeat.com/instant-alerts/price-sophia-genetics-nasdaq-soph-shares-gap-down-on-disappointing-earnings-2026-11-03/)】があり、11/13 の $8.21 はその後の反発局面の値。

### Gaps
- 2025年末の正確な発行済株数、10%超顧客の有無、地域別売上の金額は未確認(20-F は未読)。
- 11/16・11/19 の急落理由は確認できず(X3 参照)。

## X1: 株数・EV/売上・PER(11/13 と 12/04 の再計算)

### Takeaway
4社とも倍率の低下は株価下落によるもので、コンセンサスEPSは 11/13 と 12/04 でほぼ不変。PER が意味を持つのは CAMT と ACMR、AEHR は来期予想ベースのみ、SOPH は赤字で算出不能。

### Cited Findings
| 項目 | CAMT | ACMR | AEHR | SOPH |
|---|---|---|---|---|
| 基本株数(出典・基準日) | 46,725,239(6-K/13D/A、2026-09-30) | 70,011,158(10-Q、2026-11-02;Class A 65,019,350+B 4,991,808) | 32,794,791(10-Q、2026-11-02) | 85,658,321(6-K/13D/A、2026-09-30) |
| 希薄化後加重平均(Q) | 51,498千(6-K 11-04、転換社債込み) | 73,629,630(8-K 11-05) | 33,520千(10-Q 11-06) | 赤字のため基本と同じ(潜在株は逆希薄化) |
| 終値 11/13 → 12/04 | $101.73 → $99.21 | $47.95 → $41.62 | $56.98 → $51.43 | $8.21 → $6.45 |
| 時価総額(基本)11/13 → 12/04 | $4,753M → $4,636M | $3,357M → $2,914M | $1,869M → $1,687M | $703M → $553M |
| 時価総額(希薄化後)11/13 → 12/04 | $5,239M → $5,109M | $3,531M → $3,065M | $1,910M → $1,724M | 同上 |
| 現金等 / 有利子負債 | $877.1M / $489.2M(09-30) | 純現金 $971M(09-30、データサイト)※非支配持分 $572M | $105.1M / 借入なし(リース約$9.9M)(09-25) | $93.7M / 借入$48.1M+リース$12.9M(09-30) |
| EV 11/13 → 12/04 | $4,365M → $4,248M | $2,386M → $1,942M(非支配持分を加えると $2,958M → $2,515M) | $1,764M → $1,582M | $671M → $520M |
| TTM売上 | $544.3M | 約$1,138M | 約$72.6M(下記注) | $91.0M |
| EV/売上(TTM)11/13 → 12/04 | 8.0倍 → 7.8倍 | 2.1倍 → 1.7倍(非支配持分込み 2.6倍 → 2.2倍) | 24.3倍 → 21.8倍 | 7.4倍 → 5.7倍 |
| 予想売上(出所) | 2026年 $595M・2027年 $800M超(会社) | 2026年 $1.24–1.28B(会社)、2027年 $1.59B(アナリスト平均) | FY2027 $150M(会社)、FY2028 $202.5M(アナリスト平均) | 2026年 約$96M(会社、$94–96M 上限)、2027年 $118.8M(アナリスト平均) |
| EV/予想売上 11/13 → 12/04 | 2027年: 5.5倍 → 5.3倍 | 2026年中央値: 1.9倍 → 1.5倍;2027年: 1.5倍 → 1.2倍 | FY2027: 11.8倍 → 10.5倍;FY2028: 8.7倍 → 7.8倍 | 2026年: 7.0倍 → 5.4倍;2027年: 5.7倍 → 4.4倍 |
| PER(GAAP、TTM EPS)11/13 → 12/04 | $2.65 → 38.4倍 → 37.4倍 | $1.62 → 29.6倍 → 25.7倍 | TTM 赤字(FY2026 EPS −$0.23)で算出不能 | 赤字(−$1.09)で算出不能 |
| PER(non-GAAP 予想)11/13 → 12/04 | 2026年 $3.61: 28.2倍 → 27.5倍;2027年 $5.13: 19.8倍 → 19.3倍 | 2026年 $2.17: 22.1倍 → 19.2倍;2027年 $2.94: 16.3倍 → 14.2倍 | FY2027 $1.00: 57.0倍 → 51.4倍;FY2028 $1.68: 33.9倍 → 30.6倍 | 予想も赤字(2026年 −$0.88、2027年 −$0.55) |

- 株数の出典は各節の一次資料【開】。TTM売上・純現金・コンセンサスEPSは stockanalysis.com(S&P Global 集計、2026-12-05 更新、2026-12-06 取得)【開・二次】: [CAMT](https://stockanalysis.com/stocks/camt/statistics/) / [ACMR](https://stockanalysis.com/stocks/acmr/statistics/) / [AEHR](https://stockanalysis.com/stocks/aehr/statistics/) / [SOPH](https://stockanalysis.com/stocks/soph/statistics/) と各 forecast ページ。
- 11/13 の予想PERに使った EPS は 2026-12-05 更新のコンセンサス。暫定版(2026-11-14 取得)の予想PER(CAMT 20.54倍、ACMR 18.45倍、AEHR 54.87倍)から逆算した12か月先EPS(CAMT 約$4.95、ACMR 約$2.60、AEHR 約$1.04)は、12/04 の同サイト値(20.03倍、16.02倍、49.25倍)からの逆算値と一致しており、この間にコンセンサスはほぼ動いていない(計算値)。
- 注(AEHR の TTM): データサイトの TTM売上 $50.00M・PS 33.7倍は FY2026 通期のみで Q1 FY2027 を反映していない。FY2026 $50.0M − 前年Q1 $11.0M + 移行月 $0.6M + Q1 FY2027 $33.0M = 約$72.6M(2025-08-30〜2026-09-25 の約13か月、10-K・10-Q の数字からの計算値)。

### Inferences
- CAMT の希薄化後株数(51.5M)は転換社債の全額転換を仮定した会計上の数字で、基本株数より約10%多い。主張の時価総額は基本株数ベース。
- ACMR の低い倍率は、連結の現金・利益の約27%が非支配株主に帰属することと、GAAP EPS が投資評価損益で大きく振れることを踏まえて読む必要がある。

### Gaps
- 2026-11-13 時点のコンセンサスEPSそのもの(当日スナップショット)は取得できず、12/05 更新値と暫定版の逆算値で代用した。
- ACMR の TTM売上はデータサイトの丸め値($1.14B)と PS からの逆算(約$1,138M)。四半期別の積み上げでは未検証。

## X2: 強気・弱気の論拠(分析材料)

### Takeaway
4社に共通する強みは「特定工程での技術的な先行」だが、弱みはそれぞれ異なり、CAMT は中国依存と大手競合、ACMR は地政学と持株構造、AEHR は顧客集中と高倍率、SOPH は赤字と希薄化が中心。

### Cited Findings
- **CAMT 強気**: 2026年初来の受注 $800M超、2027年 35%超の成長見通し、長期モデル 約$1.2B、設置 約4,000台、サービス・ソフト売上を約12%へ拡大する計画 — [6-K 投資家資料 2026-10-14](https://www.sec.gov/Archives/edgar/data/1109138/000117891326004769/zk2636226.htm)【開】。純現金 約$388M、TTM フリーキャッシュフロー $127.5M — [stockanalysis.com](https://stockanalysis.com/stocks/camt/statistics/)【開・二次】。大株主 Priortech が 11月に約16.5万株を $91.73〜$99.92 で買い増し — [13D/A](https://www.sec.gov/Archives/edgar/data/1109138/000117891326005355/xslSCHEDULE_13D_X02/primary_doc.xml)【開】
- **CAMT 弱気**: 中国 49%・アジア太平洋 91%、韓国売上の急減、10%超顧客の入れ替わり — [20-F](https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm)【開】。粗利率は Q3 51.1%(前年 51.5%)で部材コスト増が圧迫【検: 決算説明会要約】。空売り残高は発行済の 11.4%、アナリスト11人中 Sell 相当が2人(Goldman、Morgan Stanley) — [stockanalysis.com forecast](https://stockanalysis.com/stocks/camt/forecast/)【開・二次】
- **ACMR 強気**: 売上 +36.6%、通期ガイダンス上方修正、ACM上海の受注残 RMB 17.073B(+88%)、新規受注 +147%、SPM 洗浄など新製品、臨港第2棟の稼働 — [8-K 11-05](https://www.sec.gov/Archives/edgar/data/0001680062/000162828026070600/acmr-q32026xearningsreleas.htm) / [8-K 11-24](https://www.sec.gov/Archives/edgar/data/1680062/000162828026075712/recordsofinvestorrelatio.htm)【開】。予想PER 14〜19倍(X1)。
- **ACMR 弱気**: 売上のほぼ全量が中国本土、4社で売上の52.2%、ACM上海と ACM Korea が Entity List、配当・資金移動の制約、持分 74.6% → 72.8% へ低下、H株上場計画によるさらなる持分希薄化の可能性 — [10-K](https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm) / [10-Q](https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm)【開】。TTM 営業CF −$72.4M、FCF −$198.7M、粗利率は 2024年 50.1% → Q3 2026 41.5% へ低下 — [stockanalysis.com](https://stockanalysis.com/stocks/acmr/statistics/)【開・二次】。ACMR 自身の株数も 2026-02-25 の 65.73M → 11-02 の 70.01M へ +6.5%(10-K・10-Q 表紙からの計算値)。
- **AEHR 強気**: 受注残 $100.9M(FY2026末 $80.6M、前年 $15.2M)、ウェーハレベルバーンインで事実上の唯一の供給者という経営陣の主張、消耗品(コンタクタ)が Q1 売上の41%、無借金・現金 $105.1M、用途が SiC から AI プロセッサ・シリコンフォトニクス・GaN へ拡大 — [8-K](https://www.sec.gov/Archives/edgar/data/0001040470/000165495426009385/aehr_ex991.htm) / [逐語録](https://www.fool.com/earnings/call-transcripts/2026/11/03/aehr-test-systems-aehr-q1-2027-earnings-call-transcript/)【開】
- **AEHR 弱気**: 上位2社で Q1 売上の 72.6%、FY2026 は減収・赤字(売上 $50.0M、純損失 $7.1M)、ATM で FY2026 に $97.4M を調達(株数 +8.7%)、予想売上の 11〜12倍・来期PER 51〜57倍、空売り残高 15.2%、5年ベータ 3.36 — [10-Q](https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm) / [10-K](https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm)【開】 / [stockanalysis.com](https://stockanalysis.com/stocks/aehr/statistics/)【開・二次】。経営陣自身が、パッケージレベルでは Cohu・Chroma・AEM・Teradyne の SLT 機や顧客の内製が代替になり得ると述べている — 逐語録【開・二次】
- **SOPH 強気**: 売上 +25%、NDR 108% → 118%、調整後粗利率 72.8%、551顧客、北米 +45%、調整後EBITDA損失が年 $41.5M → $29–32M へ縮小 — [6-K Ex.99.3](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex993q32026.htm)【開】
- **SOPH 弱気**: 累積損失 $581M、9か月の純損失 $62.0M、営業CF −$32.3M、変動金利の借入 $50M と売上コベナンツ、2026年に 1,520万株超を発行(うち公募は $4.75)、株式報酬が9か月で $12.4M、Guardant との特許訴訟が継続 — [6-K Ex.99.2](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex992q32026.htm) / Ex.99.3【開】

### Inferences
- 希薄化への耐性は CAMT(年2〜4%、純現金、FCF黒字)が最も高く、次いで AEHR(無借金だが好況時に ATM を使う実績)、ACMR(親会社株数 +6.5%に加え子会社持分の低下)、SOPH(年 +20%超)の順。
- 価格決定力を直接示す開示はどの社にもない。粗利率の推移(CAMT 約51%で横ばい、ACMR 低下、AEHR 回復、SOPH 調整後72.8%)が間接的な手がかり。

### Gaps
- 第三者による市場シェア・顧客の切り替えコストの定量データは確認できず。会社資料の自己評価に依存している。

## X3: 2026-11-14〜12-06 の出来事と大きな株価変動

### Takeaway
期間中に4社とも決算・ガイダンスの更新はなく、大半の急騰急落は NVDA(11/20 −14.0%、11/23 +31.5%)など AI 半導体全体の動きと同じ日に起きている。個別材料が確認できたのは CAMT の格付け変更と大株主買付、AEHR の 12/1 受注、ACMR の子会社説明会記録だけ。

### Cited Findings
- **CAMT**: 11/16 −8.3%、11/20 −8.8%($89.20、期間安値)、11/23 +12.2%、12/4 −5.2% — price_data.md。11/18 Northland Securities が Buy 相当へ格上げ(目標 $130)、12/3 Goldman Sachs(James Schneider)が Sell へ格下げ — [stockanalysis.com forecast](https://stockanalysis.com/stocks/camt/forecast/)【開・二次】。Goldman の目標株価は $125 → $105 — [GuruFocus](https://www.gurufocus.com/news/9237671/camt-downgraded-by-goldman-sachs-to-sell-price-target-lowered-to-105)【検・二次】。Priortech が 11/18〜11/24 に 165,467株を買付(保有 9,617,787 → 9,783,254株、20.94%) — [13D/A 2026-11-25](https://www.sec.gov/Archives/edgar/data/1109138/000117891326005355/xslSCHEDULE_13D_X02/primary_doc.xml)【開・一次】。11/04 以降の新規 6-K はなし — [EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001109138&type=&dateb=&owner=include&count=40)【開・一次】
- **ACMR**: 11/16 −8.2%、11/20 −12.5%、11/23 +13.5%、11/24 −10.7%、12/4 −9.4% — price_data.md。11/24 提出の 8-K(ACM上海の 11/16 説明会記録)以外に新規の 8-K はなし — [EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001680062&type=&dateb=&owner=exclude&count=40)【開・一次】。12月初旬の下落は AI 投資懸念による装置株全体の下落と報道 — [Kalkine](https://kalkine.com/news/technology/acm-research-nasdaqacmr-stock-falls-53-pre-market-today-as-chip-equipment-shares-slide-on-ai-spending-worries)【検・二次】
- **AEHR**: 11/16 −10.5%、11/20 −16.9%、11/23 +21.8%、11/24 −13.6%、12/1 +16.5%、12/4 −10.1% — price_data.md。12/1 に OpenLight Photonics から FOX-XP ウェーハレベル試験・バーンインセル(最大9枚同時)の初の量産受注、設置は 2027年Q2、金額非開示 — [プレスリリース転載 2026-12-01](https://www.valuethemarkets.com/news/press-releases/aehr-test-systems-receives-first-fox-xp-production-wafer-lev)【開・二次(会社発表の転載)】。11/10 以降の SEC 提出は 13G のみで 8-K なし — [EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001040470&type=&dateb=&owner=exclude&count=40)【開・一次】
- **SOPH**: 11/16 −9.4%($8.21 → $7.44)、11/19 −10.6%($7.47 → $6.68)、12/4 −7.2% — price_data.md / [stockanalysis.com](https://stockanalysis.com/stocks/soph/statistics/)【開】。11/12 の 13D/A(aMoon の 11/10 ブロック売却、$7.70)以降、SEC への新規提出は確認できず — [EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001840706&type=&dateb=&owner=exclude&count=40)【開・一次】。11/30 に MGI Tech・Haemalab との協業を発表 — [Stockhouse](https://stockhouse.com/news/press-releases/2026/11/30/sophia-genetics-and-mgi-tech-bring-a-streamlined-sequencing-workflow-to-haemalab)【検・二次】。法務責任者が 10b5-1 計画で 11/16 に 1,224株、11/30 に 1,621株を売却(少額) — [Kalkine](https://kalkine.com/news/announcements/sophia-genetics-clo-van-well-sells-1621-shares-nov-30)【検・二次】

### Inferences
- 11/16、11/20、11/23、11/24、12/4 は CAMT・ACMR・AEHR・NVDA・MU・AMD が同方向に大きく動いており(price_data.md 第4節)、個別要因よりセクター全体の変動とみるのが妥当。
- SOPH の 11/16・11/19 は半導体株と無関係の銘柄で、会社発表も見当たらない。11/13 までの急反発(11/5 $6.62 → 11/13 $8.21、+24%)の反動、aMoon ファンドの売却開示(11/12)、小型株の薄商い(20日平均出来高 約63万株)が背景として考えられるが、原因を特定する資料はない。

### Gaps
- SOPH の 11/16・11/19 の下落理由: 確認不能。試したこと = 検索3回(日付指定、"why down"、プレスリリース一覧)、EDGAR 提出一覧、会社ニュースルーム(10月分までしか表示されず)。
- CAMT・ACMR・AEHR のセクター連動日の原因記事(11/20 の急落、11/23 の急騰)は本ノートの範囲外で、NVDA 担当ノート・market_timeline.md を参照。
- Aehr の 12/1 リリースは会社 IR サイトの原文ではなく転載を確認(Stockhouse は HTTP 403 のため迂回せず別の転載元を使用)。
