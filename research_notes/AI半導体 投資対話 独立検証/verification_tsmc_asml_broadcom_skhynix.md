# 独立再検証: TSMC・ASML・Broadcom・SK hynix

- 検証日: 2026-12-06(日)。対象メモ: `tsmc_asml_broadcom_skhynix.md`(メモ本体は編集していない)。
- 方針: メモの記載を反証する目的で、引用元(開けない場合は同等の一次資料)をこのセッションで開き直し、数字・日付・名称を照合した。「確認」は本セッションで出典本文を読めたものだけに付けた。
- 株価終値は `price_data.md` を所与とした。2330.TW、為替、ASML.AS、SKHY は Yahoo Finance chart API から 2026-12-06 に取得し直した(二次データ)。
- 読み方の制約: TSMC の PDF 2 本は保存された PDF を `pdftotext` で全文テキスト化して読んだ。SEC の HTML は WebFetch(小型モデル経由)で読み、重要な数値は質問を絞って 2 回読んだ。Broadcom の 10-Q 本文は WebFetch が約 62,851 文字(Note 7 まで)で打ち切られ、MD&A は読めなかった。
- 結論: メモの数値に「反証」に当たる誤りは見つからなかった。派生数値は 1 か所(S1 の Takeaway の合計)を除き 1% 以内で再現できた。修正・補足が必要な点は 7 件(下記 2 節)。
- **追補(2026-12-06、中断後の完了作業)**: 検証表は判定表の全 12 ID(T1〜T3、A1・A2、B1・B2、S1・S2、X1〜X3)を網羅しており、未完の行は無かった。主要な訂正の再確認と未解決事項の追加調査の結果を 6 節に追記した。訂正 5・6 は 6 節の結果で一部見直している(各項の【追補】を参照)。

## 1. 検証表

| ID | メモの記載 | 出典で確認した内容(短い引用つき) | 判定 | 出典URLと日付 |
|---|---|---|---|---|
| T1 | 3Q26 売上 NT$1,494.24bn / US$46.72bn、YoY +50.9%(NT$)/+41.2%(US$)、粗利率 66.4%、営業利益率 58.7%、純利益率 51.1%、EPS NT$29.43(ADR US$4.60)、4Q ガイダンス US$52.3–54.3bn・65–67%・56.5–58.5%・為替 31.8、通期約 +44%、10月売上 NT$586.89bn | 6-K「consolidated revenue of NT$1,494.24 billion」「Gross margin for the quarter was 66.4%, operating margin was 58.7%, and net profit margin was 51.1%」「NT$29.43 (US$4.60 per ADR unit)」「between US$52.3 billion and US$54.3 billion」。Management Report の表で 3Q25 売上 989.92、US$33.10bn、HPC 68%、北米 79%、中国 5%、2nm 8% を確認。Transcript「full year 2026 revenue growth to be around 44% year-over-year in US dollar terms」。10月売上 6-K「approximately NT$586.89 billion」「14.7 percent」「59.7 percent」「NT$4,485.62 billion」「43.3 percent」 | 確認 | https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm (2026-10-15); https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000796/tsm-revenue20261110.htm (2026-11-10) |
| T2 | capex US$60–64bn を再確認、1月時点 US$52–56bn。希薄化は 2026年「2%に近い」、「今後数年で 3–4%」「5年間の後半に 3–4pt」。「2027年から」は UBS アナリストの表現。直近4四半期 FCF NT$1,480.73bn、41.2倍(台湾株)/46.0倍(ADR) | Transcript(CFO Wendell Huang)「we reiterate our full year 2026 capital budget to be between USD60 billion and USD64 billion」「closer to 2% for the full year 2026」「widen to 3% to 4% in the next few years」「the latter part of the five-year period … 3 to 4 percentage points, and that still remains the case」「It's a bit too early to share the CapEx number beyond this year」。Sunny Lin(UBS)「3% to 4% starting from 2027」。Management Report: FCF 476.56 / 287.36 / 348.21 / 368.60、capex US$13.84bn、YTD 40.64、希薄化後株式数 25,932mn。4Q25 リリース「2026 capital budget to be between US$52 billion and US$56 billion」(メモでは【検】だった点を一次で確認)。取締役会 6-K「approximately US$40,926.70 million」 | 確認 | https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf (2026-10-15); https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf (2026-10-15); https://pr.tsmc.com/english/news/3281 (2026-01-15) |
| T3 | TSM 11/13 $398.73。実績 26.7倍(EPS NT$98.26)、FY2026E 23.7倍(NT$110.63)、FY2027E 17.5倍(NT$149.95)、表示 forward 19.04【旧】/ 12/6 取得 24.31・17.26 | 四半期 EPS: 4Q25「NT$19.50 (US$3.14 per ADR unit)」、1Q26「NT$22.08 (US$3.49 per ADR unit)」、2Q26 27.25、3Q26 29.43(いずれも一次)。stockanalysis を再取得: EPS This Year 110.63、Next Year 149.95、アナリスト 40、PE 24.31、Forward PE 17.26、発行済 25.93B。第2データ源(Nasdaq.com のアナリスト予想 API)は ADR あたり FY2026 $17.36、FY2027 $22.90 で、メモの値(換算 $16.79、$22.76)と +3.4% / +0.6% の差。11/14 取得の【旧】値(26.91 / 19.04)は再現できない | 確認(二次のみ) | https://stockanalysis.com/stocks/tsm/forecast/ (2026-12-06 取得); https://api.nasdaq.com/api/analyst/TSM/earnings-forecast (2026-12-06 取得); https://pr.tsmc.com/english/news/3297 (2026-04-16) |
| A1 | 3Q26 売上 €11,662.0m、粗利率 57.5%、純利益 €4,960.4m、EPS €12.95、IBM €3,288.8m(28.2%)。受注は四半期非開示。中国 23%【二次】。4Q ガイダンス €14.2–15.2bn。純利益の上振れ 約 €0.7bn は「説明がない」 | 財務諸表: Net system sales 8,373.2、Net service and field option sales 3,288.8、Total net sales 11,662.0、Gross profit 6,699.8、Net income 4,960.4、EPS 12.95(希薄化後 12.93)、121 台、営業 CF 11,797.6、自社株買い (4,071.0)。プレスリリースに受注額の記載なし(「order book momentum … continues to increase」のみ)。プレゼン資料「of which Installed Base Management sales around €3.7 billion」「Capital Markets Day (June 10, 2027)」。**同じ財務諸表に「Gain (loss) on equity investments 509.7」(前年同期は —)の行があり、上振れの大半を説明できる**。中国 23% は ASML 資料の本文では読めず、複数の二次記事のみ | 修正が必要 | https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/financial_statementsxusx.htm (2026-10-14); https://www.sec.gov/Archives/edgar/data/0000937966/000162828026065813/pressreleasefinancialresul.htm (2026-10-14); https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/a2026_10x14xpresentation.htm (2026-10-14) |
| A2 | ASML 11/13 $1,495.16(€1,353.09)。実績 38.6倍、FY2026E 32.7倍(€41.37)、FY2027E 23.7倍(€56.98)。12/6 取得 34.95 / 21.62、$511.88bn、383.10百万株 | stockanalysis を再取得: EPS This Year 41.37、Next Year 56.98、アナリスト 36、PE 34.95、Forward PE 21.62、383.10M 株。EUR/USD 11/13 1.1050、12/4 1.0813 を再取得して一致。€1,353.09 はドル建て終値の換算値で、Euronext Amsterdam の 11/13 終値は €1,338.80(−1.06%)。第2データ源(Nasdaq.com)は FY2026 $46.34、FY2027 $62.23 で、メモの値のドル換算($45.71、$62.96)と +1.4% / −1.2% の差。4Q25 の EPS(逆算 €7.33)は一次未確認のまま | 確認(二次のみ) | https://stockanalysis.com/stocks/asml/forecast/ (2026-12-06 取得); https://api.nasdaq.com/api/analyst/ASML/earnings-forecast (2026-12-06 取得) |
| B1 | FY26 3Q(8/2 締め)売上 $29,591m(+86%)、AI 半導体 $16.7bn(+221%)、FCF $13,665m(46%)、GAAP EPS $2.68、non-GAAP $3.32、4Q ガイダンス $34.8bn・AI $21.7bn、RPO $179.2bn、XPU 顧客 6 社、顧客集中 50% / 約 55%【二次】 | 8-K: 「ended August 2, 2026」、売上 $29,591 million(+86%)、「Q3 AI semiconductor revenue of $16.7 billion grew 221% year-over-year, and 54% quarter-over-quarter」、FCF $13,665 million(46%)、GAAP EPS $2.68、non-GAAP $3.32、「approximately $34.8 billion」「$21.7 billion, up 236%」。10-Q: 「approximately $179.2 billion」「approximately 25% of this amount … over the next 12 months」「4,773,629,865 shares」。説明会書き起こし(Webull、自動書き起こし): 「Our six XPU customers」「Anthropic is on track to become our largest XPU customer in 2027」。受注残の金額は書き起こしに無し。顧客集中 50% / 約 55% は 10-Q の MD&A を読めず二次(autobound.ai)のみ | 確認 | https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000076/avgo-08022026x8kxex99.htm (2026-09-02); https://www.sec.gov/Archives/edgar/data/1730168/000173016826000080/avgo-20260802.htm (10-Q); https://www.webull.com/news/15511095937917952 (2026-09-02) |
| B2 | AVGO 11/13 $347.01、時価総額 $1.66兆、GAAP 実績 44.3倍、non-GAAP 実績 35.6倍、FY2026E 29.8倍($11.65)、FY2027E 18.0倍($19.27)、P/FCF 42.0倍 | 四半期 EPS と FCF を 8-K 4 本で確認: FY25 4Q $1.74 / $1.95 / $7,466m、FY26 1Q $1.50 / $2.05 / $8,010m、2Q $1.91 / $2.44 / $10,262m、3Q $2.68 / $3.32 / $13,665m。stockanalysis 再取得: EPS This Year 11.65、Next Year 19.27、アナリスト 44、PE 40.49、Forward PE 18.29、FCF 39.40B。**第2データ源(Nasdaq.com)は FY2026 $10.20、FY2027 $17.28 で、メモの値より 14% / 12% 低い**(この値なら 11/13 の FY2027 予想 PER は 20.1倍) | 確認(二次のみ) | https://stockanalysis.com/stocks/avgo/forecast/ (2026-12-06 取得); https://api.nasdaq.com/api/analyst/AVGO/earnings-forecast (2026-12-06 取得); https://www.sec.gov/Archives/edgar/data/1730168/000173016825000116/avgo-11022025x8kxex99.htm (FY25 4Q) |
| S1 | 3Q26 売上 ₩104.6155兆、営業利益 ₩83.3338兆、純利益 ₩39.7756兆。営業外純損失 ₩32.63兆(為替 ₩11.63兆、投資資産 ₩22.92兆)【二次】。14 社と長期契約、HBM シェア 2Q26 50%、株主還元 約 ₩100兆 | 会社リリース: 売上 104,615.5 billion won、営業利益 83,333.8、純利益 39,775.6、純利益率「38%」、LTA 14 社、「more than 50% of total production capacity for 2027 and 2028」、「approximately 100 trillion won」。**リリースに営業外損益の内訳は無い**。Investing.com(スライド要約)「net non-operating loss of KRW 32.63 trillion」「KRW 11.63 trillion foreign exchange-related loss」「KRW 22.92 trillion investment asset-related loss」「tax expenses of KRW 10.93 trillion」。Counterpoint: 2Q26 SK hynix 50% / Samsung 33% / Micron 18%、2Q25 64% / 15% / 21% | 修正が必要 | https://news.skhynix.com/en/q3-2026-business-results/ (2026-10-28); https://www.investing.com/news/company-news/sk-hynix-q3-2026-slides-revenue-tops-100t-80-margin-on-ai-boom-93CH-4977357 (2026-10-27 付); https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share (2026-09-02) |
| S2 | SK hynix 11/13 ₩1,216,000、FY2026E 3.39倍(₩358,807)、FY2027E 2.26倍(₩537,800)、時価総額 ₩864.7〜886.3兆、12/6 取得 4.73 / 2.51、711.12百万株 | stockanalysis 再取得: EPS This Year 358.81K(358,806.99)、Next Year 537.80K、アナリスト 40、PE 4.73、Forward PE 2.51、711.12M 株。USD/KRW 11/13 1,333.78 を再取得して一致。第2データ源(Nasdaq.com、SKHY の ADS あたり)は FY2026 $24.97、FY2027 $39.15 で、普通株換算 ₩333,045 / ₩522,175、メモの値より 7.2% / 2.9% 低い。株数は一次資料で 10/28 時点の発行済 730,492,300 株(「1% … 7,304,923 shares」)、自己株式 25,319,041 株 | 確認(二次のみ) | https://stockanalysis.com/quote/krx/000660/forecast/ (2026-12-06 取得); https://api.nasdaq.com/api/analyst/SKHY/earnings-forecast (2026-12-06 取得); https://www.sec.gov/Archives/edgar/data/2120882/000119312526435019/d165312d6k.htm (2026-10-28) |
| X1 | trailing ÷ forward: AVGO +122%、ASML +65%、TSM +41%。基準を揃えると AVGO +78%。ASML は「3Q の純利益に説明のない上振れ 約 €0.7bn」 | 割り算は再計算で一致(122.1%、65.5%、41.3%)。12/6 取得値も一致(121.4%、61.7%、40.8%、SK hynix 88.4%)。AVGO の GAAP 実績 $7.83・non-GAAP 実績 $9.76 は 8-K 4 本の合計で確認。TSMC の 2Q26 その他損益 67.43(VIS 株)は Management Report「disposal and mark-to-market gains on Vanguard International Semiconductor Corp. (VIS) shares recorded in 2Q26」で確認。ASML の上振れは「Gain (loss) on equity investments 509.7」で説明がつく。11/14 取得の【旧】表示値は再現不能 | 修正が必要 | https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/financial_statementsxusx.htm (2026-10-14); https://stockanalysis.com/stocks/avgo/statistics/ (2026-12-06 取得) |
| X2 | 4 銘柄とも 2026年の分割なし。SK hynix は 2026-07-10 に Nasdaq へ ADR 上場(SKHY、10 ADR=1 株、$149、177.9百万 ADR、約 $26.5bn)【検】。「KRX の株価は ADR 上場の影響を受けておらず」 | 424B4(一次): 「We are offering 177,900,000 ADSs」「Each ADS represents one-tenth of a share of our common stock」、公募価格 US$149.00、総額 US$26,507,100,000、ティッカー SKHY、目論見書の日付 2026-07-09、受渡 2026-07-14、**新株 17,790,000 株の発行**、発行後 728,865,500 株(発行前 711,075,500 株)。最終分割日は stockanalysis 再取得で一致(TSM 2009-07-15、ASML 2012-11-29、AVGO 2024-07-15 10:1、SK hynix 2003-03-31)。**SKHY はソウル株に対し大幅なプレミアムで取引されている**(11/13 約 45%、12/4 約 39%。メモに記載なし) | 修正が必要 | https://www.sec.gov/Archives/edgar/data/2120882/000119312526299963/d32785d424b4.htm (2026-07-10 提出); https://asiatimes.com/2026/10/why-americans-pay-41-more-for-sk-hynix-shares-than-koreans/ (2026-10、検索結果のみ) |
| X3 | TSMC 10月売上・11/10 取締役会・アリゾナ第5工場、Broadcom 12/9 決算と 12/4 の −7.8%(WSJ の OpenAI 報道)、ASML の MATCH Act(12 月中旬採決、JPMorgan 試算)、SK hynix の 11/25 急落・自社株買い倍増 | 取締役会 6-K「NT$9.0 per share cash dividend for the third quarter of 2026」「Anthropic, PBC … at its per share initial public offering price」「OpenAI Group PBC … preferred stock」各 US$500 million 以内(Anthropic は普通株)。Taipei Times(2026-12-06): Wei「another [US$] 100 billion」、Trump は US$365 billion、TSMC は「remained at US$265 billion」。Korea Herald(2026-11-27)「doubled the daily volume of its share buyback orders to around 700,000 shares from 350,000」。SK hynix 6-K(10/28): 14,920,000 株・約 ₩20.0077兆、2026-10-29〜2027-01-28。TradingKey(2026-11-25)「moved down by 7.01%」、MATCH Act の記述あり。**Broadcom 12/4 下落の原因(WSJ 報道)、MATCH Act の採決時期、JPMorgan の試算は開けた出典で確認できず**。SK hynix の 11/27・12/1 の 6-K(米国工場報道の否定・保留)がメモに無い | 修正が必要 | https://www.sec.gov/Archives/edgar/data/1046179/000104617926000797/tsm-boardx202611xx.htm (2026-11-10); https://www.taipeitimes.com/News/front/archives/2026/12/06/2003868958 (2026-12-06); https://www.koreaherald.com/article/10952285 (2026-11-27); https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001730168&type=8-K&dateb=&owner=include&count=10 (2026-12-06 閲覧) |

## 2. 必要な訂正(根拠つき)

1. **A1・X1: ASML 3Q26 純利益の上振れは「説明がない」のではなく、株式投資の評価益 €509.7m が主因。**
   - メモ: 「報告値 €4.96bn との差 約 €0.7bn はプレスリリースに説明がない(営業外の利益の可能性。未確認)」「3Q の純利益に説明のない上振れ 約 €0.7bn」。
   - 出典: Form 6-K の損益計算書に Income from operations 5,172.8 → Gain (loss) on equity investments 509.7(3Q25 は —)→ Interest and other, net 68.2 → Income before income taxes 5,750.7 → Income tax expense (925.0) → Profit related to equity method investments 134.7 → Net income 4,960.4。キャッシュフロー計算書にも非資金調整「Equity investments (508.8)」がある。対象資産の説明は資料に無い。
   - 訂正文案: 「3Q26 の純利益には株式投資の評価益 €509.7m(非資金、前年同期は計上なし)が含まれる。持分法利益 €134.7m、利息等 €68.2m と合わせた営業外の利益は €712.6m」。この評価益は税引後で 1 株あたり約 €1.1 に相当し、実績 EPS(約 €35.0)を押し上げて実績 PER を低く見せている。
   - 確度: 高(同じ表を質問を変えて 2 回読み、合計が純利益に一致)。

2. **S1: Takeaway の「為替と投資資産の評価損 計 ₩32.6兆」は合計が合わない。**
   - 為替関連 ₩11.63兆 + 投資資産関連 ₩22.92兆 = ₩34.55兆。₩32.63兆は営業外の「純」損失(他の営業外収益 約 ₩1.92兆を差し引いた後)である。営業利益 83.33 − 32.63 − 法人税 10.93 = 39.77 で純利益 ₩39.7756兆と整合する。
   - 訂正文案: 「営業外で純額 ₩32.63兆の損失(為替関連 ₩11.63兆、投資資産関連 ₩22.92兆の損失を含む)」。
   - なお内訳は会社リリースに無く、決算スライドを要約した二次記事 1 本に依拠している。検索結果には為替損を ₩12.1兆とする別の記事もあった(本文未確認)。確度: 中。

3. **X2・S2: SK hynix の ADR(SKHY)はソウル株に対して約 40〜45% 高く取引されており、ADR で買う投資家の倍率はメモの値より高い。**
   - 根拠: 1 ADS = 普通株 1/10(424B4)。SKHY 終値は 11/13 $131.79、12/4 $132.32(Yahoo Finance chart API、2026-12-06 取得、二次)。普通株換算で ₩1,757,789 と ₩1,741,847、ソウル終値 ₩1,216,000 と ₩1,253,000 に対し +44.6% と +39.0%。検索結果でも Asia Times(2026-10)が 9/30 時点で約 41% のプレミアム(SKHY $184.15、ソウル ₩1,776,000)と報じ、通常の裁定(普通株を ADR に転換)が制限されていると説明している(本文は未読)。
   - 影響: ソウル株ベースの FY2026E 3.39倍 / FY2027E 2.26倍 / 表示 forward 2.44 は、SKHY で買う場合 4.90倍 / 3.27倍 / 約 3.5倍になる。メモの「KRX の株価はこの ADR 上場の影響を受けておらず、分割調整は不要」は正しいが、TSM について書いた ADR プレミアムを SK hynix については書いていない。確度: 中(価格は二次データ 1 系統、プレミアムの存在は複数の報道見出しで裏づけ)。

4. **X2: ADR 上場の事実は一次資料で確認でき、裏付け株式は新株である(メモの Gap を解消)。**
   - 424B4: 177,900,000 ADS、US$149.00、総額 US$26,507,100,000、会社の手取り(費用控除前)US$26,249,554,170、新株は最大 17,790,000 株、発行後 728,865,500 株。目論見書は 2026-07-09 付、受渡は 2026-07-14。
   - 「2026-07-10 に上場」は条件付取引(SKHYV)の開始日で、SKHY としての通常取引は 7/13(こちらは報道のみ)。新株は発行後株式数の 2.44%(メモの「約 2.5%」は発行前株式数に対する比率)。確度: 高。

5. **X3・B1: Broadcom の 12/4 下落(−7.82%)の原因を「WSJ の OpenAI 収益未達報道」と書くには根拠が足りない。**
   - 株価の動き自体は price_data.md で確認(344.08 → 317.18)。メモの出典 JournalArta は HTTP 403 で開けなかった。開けたページでは、関連見出しとして GuruFocus「Broadcom Stocks Drop 6.31% Five Days Before Earnings as OpenAI Doubts Spread」、Motley Fool「Is Broadcom Stock a Buy After OpenAI Reportedly Fell Short of Its Sales Target?」が見えただけで、WSJ の名前と「年率約 $50bn・目標を約 20% 下回る」は確認できなかった。
   - 注意: 検索結果では「OpenAI の年率売上が約 $50bn(それまで報じられていた $68bn を下回る)」は 2026-10-08 の Broadcom 下落(終値 −4.4%)の材料として報じられており、WSJ の OpenAI 目標未達報道は 2026-04-28 の記事でも出てくる。12/4 の記述に別の日の材料が混ざっていないか、最終レポートでは「OpenAI の売上への懸念が広がったと報じられた」程度にとどめるのが安全。確度: 中。
   - 【追補 2026-12-06】**この訂正は取り下げる(メモの記述が正しかった)。** Unusual Whales(2026-12-04 10:44 ET 付)の本文を開いて確認: 「The slide followed a Wall Street Journal report late Thursday that OpenAI … ended November」「about $50 billion in annualized revenue」「roughly flat from two months earlier and nearly 20% below its internal goal for the quarter」「Broadcom shares fell as much as $312.81 in morning trading and were down $29.01 at $315.07 as of 10:43 a.m. ET」「Broadcom reports fiscal fourth-quarter results on Dec 9」。前日終値 $344.08 は price_data.md と一致。10/8 の下落(同じ $50bn の数字)とは別の、12/3 夜の WSJ 報道である。ただし WSJ の記事そのものは開いておらず二次情報 1 本(検索結果では TIKR も同内容)。確度: 中。 https://unusualwhales.com/news/broadcom-stock-falls-openai-revenue-report-2026-12-04

6. **X3・A1: MATCH Act の「12 月中旬に採決見込み」「JPMorgan は 2028年売上が約 10% 下振れと試算」「オランダ外相の発言」は確認できなかった。**
   - 開けた TradingKey(2026-11-25)には ASML が「moved down by 7.01%」、MATCH Act が液浸 DUV の対中規制を求め「approximately 20% of ASML's forward revenue base」を脅かす、オランダ議員が緊急討議、とあるだけで、採決時期・JPMorgan・外相発言は無い。検索でも JPMorgan の試算は見つからなかった(検索結果には「NDAA の協議は 2026年12月」「S. 4784 は 7/14 にクローチャー否決」との記述があるが本文未確認)。メモも【検】としているが、最終レポートで引用するなら「未確認の報道」と明記するか外すべき。確度: 中。
   - 【追補 2026-12-06】**一部見直し。** NL Times(2026-11-30)の本文で JPMorgan の試算を確認: 「American bank JPMorgan」「The revenue at Veldhoven-based ASML could fall by roughly 10 percent lower than projected in 2028 if the United States implements the Match Act」「ASML currently depends on China for roughly 20 percent of its revenue」。したがって JPMorgan 試算(2028年売上が予想比 約 10% 減)は二次情報で確認済み(確度 中)。一方、**採決時期は「The Match Act will be discussed in Washington in the coming weeks」とあるだけで「12 月中旬に採決」は確認できない**。オランダ側の発言は「外相が『輸出管理は自国で決める』」ではなく、対外貿易担当相 Sjoerd Sjoerdsma が現行案を「unacceptable in its current form」「this is a joint issue for the EU」と述べた、というのが開けた記事の内容。検索結果(本文未読)では「法案は 4 月提出、上下院の本会議採決はまだ無く、成立には大型法案への組み込みが必要」(Bloomberg を引く記事)。 https://nltimes.nl/2026/11/30/analysts-asml-revenue-fall-10-percent-due-us-match-act

7. **X3: SK hynix の 11/14 以降の適時開示がメモに入っていない。**
   - 6-K(2026-11-27): Solidigm が米国に約 ₩60兆の NAND 新工場を検討との報道(Maeil Business Newspaper、10/29)に対し「no matters have been determined as of the date hereof」。
   - 6-K(2026-12-01): オハイオ州で DRAM 工場を年内着工との報道に対し「neither pursued nor made any decision to commence construction of a DRAM fabrication facility in Ohio」と否定。
   - 6-K(2026-11-20): BCPE Pangea Cayman2(Kioxia の持分保有会社)の普通株取得(転換社債の転換 129,000 株と 1,001 株の購入、取得価額 ₩1,278,893,100,000、予定日 2026-12-04)。この文書は 2017〜2018年の当初開示を参照しており、内容の位置づけは未確認。
   - メモの「新しい決算・ガイダンスなし」は変わらないが、米国工場をめぐる報道と会社の否定は「その後の変化」に加えるべき。確度: 高(11/27・12/1 の 2 件)。

### 軽微な補足(判定は変えない)

- A2: 「€1,353.09」は Nasdaq 終値を EUR/USD 1.1050 で割った換算値。Euronext Amsterdam の 11/13 終値は €1,338.80、12/4 は €1,235.00(Yahoo、二次)。これで計算すると 11/13 は実績 38.3倍 / FY2026E 32.4倍 / FY2027E 23.5倍、12/4 は 35.3倍 / 29.9倍 / 21.7倍(メモとの差は約 1%)。
- A1: 通期の中国比率「総売上の約 20%」は、二次記事の間で「total net sales の約 20%」と「systems revenue の約 20%」に分かれる。ASML の SEC 提出資料の本文では数値を読めなかった。
- B1: 10-Q の提出日はメモが 2026-09-10、autobound.ai は「Sep 9, 2026」。一次では未確認。
- B1: 「Anthropic は 2027年から約 3.5GW」(2026-04-06 付 8-K)は開いていない。説明会書き起こしには「we expect Anthropic to deploy another 5 gigawatts of TPU version 8i in 2027」とあり、数字が異なる(矛盾かどうかは不明)。
- S1: 「Counterpoint は 2027年に Samsung が HBM 首位と予想」は Counterpoint のページ(2026-09-02)に無い。同ページは Samsung のシェアが HBM4 の出荷増で徐々に上がるとするだけ。
- S1・X3: MSCI 新興国指数の比率(4.49% → 4.61%)は Korea Herald の記事に無く、未確認。
- T1: 通期見通しの「前回は 40% 超」は今回開いた資料では確認していない。

## 3. 派生数値の再計算

Python で再計算した(1% 超の差は太字)。

| 項目 | メモ | 再計算 | 差 |
|---|---:|---:|---:|
| T1 YoY(NT$)1,494.24 ÷ 989.92 | +50.9% | +50.95% | 一致 |
| T1 YoY(US$)46.72 ÷ 33.10 | +41.2% | +41.15% | 一致 |
| T1 4Q ガイダンスの NT$換算(×31.8) | 1,663–1,727 | 1,663.1–1,726.7 | 一致 |
| T1 10月売上 ÷ 4Q ガイダンス | 34–35% | 34.0–35.3% | 一致 |
| T2 直近4四半期 FCF | 1,480.73 | 1,480.73 | 一致 |
| T2 11/13 台湾株ベース時価総額・倍率 | NT$60.94兆・41.2倍 | 60.94・41.16 | 一致 |
| T2 11/13 ADR ベース時価総額・倍率・プレミアム | US$2.07兆・46.0倍・11.8% | 2.068・46.00・11.78% | 一致 |
| T2 12/4 台湾株 / ADR | 39.6倍 / 41.3倍・4.4% | 39.58 / 41.32・4.41% | 一致 |
| T3 実績 EPS 合計 | NT$98.26 | 98.26 | 一致 |
| T3 11/13 ADR: 実績 / FY26E / FY27E | 26.7 / 23.7 / 17.5 | 26.73 / 23.74 / 17.52 | 一致 |
| T3 12/4 ADR: 同 | 24.0 / 21.3 / 15.7 | 24.01 / 21.33 / 15.74 | 一致 |
| T3 forward 19.04 の逆算 EPS | $20.94(NT$138) | $20.94(NT$137.96) | 一致 |
| A1 IBM 比率 3,288.8 ÷ 11,662.0 | 28.2% | 28.20% | 一致 |
| A1 営業外の上振れ | 約 €0.7bn | €712.6m(509.7+68.2+134.7) | 一致(内訳は訂正 1) |
| A2 11/13: 実績 / FY26E / FY27E(換算 €1,353.09) | 38.6 / 32.7 / 23.7 | 38.66 / 32.71 / 23.75 | 一致 |
| A2 12/4: 同(換算 €1,223.85) | 34.9 / 29.6 / 21.5 | 34.97 / 29.58 / 21.48 | 一致 |
| A2 Amsterdam 終値(€1,338.80)で計算した場合 | — | 38.25 / 32.36 / 23.50 | **メモ比 −0.9〜−1.0%** |
| B1 FCF ÷ 売上 | 46% | 46.2% | 一致 |
| B2 時価総額 347.01 × 4,773.63百万株 | $1,656.5bn | $1,656.5bn | 一致 |
| B2 GAAP / non-GAAP 実績 EPS、FCF 合計 | $7.83 / $9.76 / $39,403m | 7.83 / 9.76 / 39,403 | 一致 |
| B2 11/13: GAAP / non-GAAP / FY26E / FY27E / P/FCF | 44.3 / 35.6 / 29.8 / 18.0 / 42.0 | 44.32 / 35.55 / 29.79 / 18.01 / 42.04 | 一致 |
| B2 12/4: 同 | 40.5 / 32.5 / 27.2 / 16.5 / 38.4 | 40.51 / 32.50 / 27.23 / 16.46 / 38.43 | 一致 |
| S1 営業利益率・純利益率 | 79.7%・38% | 79.66%・38.02% | 一致 |
| S1 為替損 + 投資資産損 | 「計 ₩32.6兆」 | ₩34.55兆 | **+5.9%(訂正 2)** |
| S2 11/13: FY26E / FY27E | 3.39 / 2.26 | 3.389 / 2.261 | 一致 |
| S2 12/4: 同 | 3.49 / 2.33 | 3.492 / 2.330 | 一致 |
| S2 時価総額(711.12百万株) | ₩864.7兆 | ₩864.72兆 | 一致 |
| S2 ₩886.30兆の逆算株数 | 約 729百万株 | 728.87百万株 | 一致(424B4 の発行後株数 728,865,500 と同じ) |
| S2 年率利益からの試算 | 約 ₩365,000・3.3倍・+36% | ₩365,622・3.33倍・+36.2% | 一致 |
| S2 高値からの下落率 | 約 58% | −58.3% | 一致 |
| X1 表示値の比率(11/14 取得) | +122% / +65% / +41% / +91% | 122.1 / 65.5 / 41.3 / 91.0 | 一致 |
| X1 表示値の比率(12/6 取得) | +121% / +62% / +41% / +88% | 121.4 / 61.7 / 40.8 / 88.4 | 一致 |
| X1 基準を揃えた成長率 | AVGO +78%・ASML +63%・TSM +40% | 78.3 / 62.8 / 40.4 | 一致 |
| X2 TSM ADR 比率 29.43 × 5 ÷ 31.98 | US$4.60 | 4.601 | 一致 |
| X2 ADR の新株比率 | 約 2.5% | 2.44%(発行後株数比) | **−2.4%(分母の違い、訂正 4)** |
| X3 騰落率(TSM / ASML / AVGO / SK hynix) | −10.1 / −11.5 / −8.6 / +3.0% | −10.11 / −11.49 / −8.60 / +3.04 | 一致 |
| X3 AVGO 12/4、SK hynix 11/25・11/30 の前日比 | −7.82% / −11.05% / +11.44% | −7.82 / −11.05 / +11.44 | 一致 |

第2データ源(Nasdaq.com アナリスト予想 API、2026-12-06 取得)でのクロスチェック:

| 銘柄 | メモ(stockanalysis) | Nasdaq.com | 差 | Nasdaq.com の値で計算した 11/13 の倍率 |
|---|---|---|---:|---|
| TSM(ADR あたり) | FY26E NT$110.63(=$16.79)、FY27E NT$149.95(=$22.76)※32.939 換算 | $17.36、$22.90 | +3.4%、+0.6% | 23.0倍、17.4倍 |
| ASML | FY26E €41.37(=$45.71)、FY27E €56.98(=$62.96)※1.1050 換算 | $46.34、$62.23 | +1.4%、−1.2% | 32.3倍、24.0倍 |
| AVGO | FY26E $11.65、FY27E $19.27 | $10.20、$17.28 | **−12.4%、−10.3%** | 34.0倍、20.1倍 |
| SK hynix | FY26E ₩358,807、FY27E ₩537,800 | ADS あたり $24.97、$39.15(=₩333,045、₩522,175)※1,333.78 換算 | **−7.2%、−2.9%** | ソウル株 3.65倍、2.33倍 / SKHY 5.28倍、3.37倍 |

- AVGO の Nasdaq.com の年間値 $10.20 は、同社の 1〜3Q の non-GAAP 実績 $7.81 と同 API の 4Q 予想 $3.45 の合計 $11.26 と合わない。会社ガイダンス(売上 $34.8bn、non-GAAP 営業利益率 約 66%、税率 約 16%、約 4.94bn 株)から概算した 4Q EPS は約 $3.8 で、stockanalysis の $11.65 のほうが会社の non-GAAP 定義に近い。Nasdaq.com の値は定義が異なる可能性が高く、「第2データ源は低めの値を示すが基準不明」と扱うのが妥当。
- TSM と ASML は 2 つのデータ源が 4% 以内で一致し、メモの倍率は支持される。

## 4. 解消できた未確認事項

1. **TSMC の経営陣発言(優先 2)**: 3Q26 Transcript の全文をテキスト化して確認。希薄化と capex の文言はメモの引用どおり。「starting from 2027」は Sunny Lin(UBS)の質問で、CFO は「the latter part of the five-year period」と答えている。
2. **TSMC の 1 月時点の capex 予算**: 4Q25 リリース(2026-01-15)「between US$52 billion and US$56 billion」を一次で確認。4Q25 EPS NT$19.50、1Q26 EPS NT$22.08 も一次で確認。
3. **ASML 3Q26 純利益の上振れの中身**: 「Gain (loss) on equity investments 509.7」(訂正 1)。
4. **ASML の受注開示(優先 4)**: 3Q26 のプレスリリースとプレゼン資料に net bookings の数値は無い(定性的な「order book momentum」のみ)。4Q の IBM 売上ガイダンス 約 €3.7bn と Capital Markets Day 2027-06-10 はプレゼン資料の本文で確認。受注開示を 2026年からやめるという方針表明そのもの(2025年1月)は今回開いていない。
5. **SK hynix の ADR(優先 3)**: 424B4 で全項目を確認。新株発行であること、発行前後の株数も判明(訂正 4)。
6. **SK hynix の自社株買い枠**: 6-K(2026-10-28)で 14,920,000 株・約 ₩20.0077兆、2026-10-29〜2027-01-28、1 日の発注上限 1,492,000 株、発行済の 1% = 7,304,923 株、取得前の自己株式 25,318,968 株(3.47%)を確認。
7. **Broadcom の四半期 EPS・FCF**: FY25 4Q の 8-K(メモでは【検】)を含む 4 本を一次で確認。
8. **Broadcom 10-Q の XBRL(R53・R54)から新たに読めた数値(優先 1 の代替)**: 購入コミットメント合計 $126,821m(2027年度 $52,674m、2028年度 $72,952m)。「Guarantor Obligations, Maximum Exposure, Undiscounted $29,000」(保証割合は表示 8500.00%=85% とみられる、期間 5 年)、「Uncommitted Convertible Note Facility Available to Customer 42,000」「Amount Drawn $0」。顧客向けの保証と転換社債枠の存在を示すが、相手先と条件は本文(Note)を読めず未確認。
9. **コンセンサス EPS の第2データ源(優先 5)**: 上記 3 節の表。
10. **2330.TW・為替**: 11/13 NT$2,350、12/4 NT$2,260、USD/TWD 32.939 / 32.918、EUR/USD 1.1050 / 1.0813、USD/KRW 1,333.78 を再取得して一致。
11. **TSMC アリゾナ第5工場(メモでは【検】)**: Taipei Times(2026-12-06)の本文で確認。$100bn の拡張は 7/16 発表分で、総額は $265bn のまま。

## 5. なお不明な点

1. **Broadcom の顧客集中(優先 1)**: 「販売代理店 1 社が売上の 50%、上位 5 エンド顧客が約 55%」は 10-Q の MD&A で確認できなかった。試したこと: SEC の 10-Q 本文(WebFetch が Note 7 で打ち切り、offset 55,000 と 100,000 でも続きが出ない)、XBRL の R53・R54、investors.broadcom.com の 10-Q ページ(HTTP 403)、検索 2 回。根拠は autobound.ai の要約だけ。
2. **Broadcom の AI 受注残の金額**: 3Q の説明会書き起こしに数値なし(RPO $179.2bn と購入コミットメント $126.8bn は確認)。XPU 顧客 6 社のうち名前が出たのは Google、Anthropic、OpenAI、Meta の 4 社で、残り 2 社は一次資料で確認できない。書き起こし自体が自動書き起こしで、CFO 名の表記に揺れがある。
3. **SK hynix の営業外損失の内訳(優先 3)**: 会社リリースには無い。決算スライドや SEC 提出の四半期報告(2026-11-16 と 11-25 の大きな 6-K)は開いていない。評価損の対象資産も不明。
4. **SK hynix の発行済株式数の変化**: stockanalysis は 711.12百万株だが、10/28 の 6-K から計算すると発行済 730,492,300 株、自己株式控除後 約 705.2百万株。メモの「自社株消却とみられる」は確認できず、開いた 6-K(10/28、11/20、11/27、12/1)に消却の記載は無い。11/13 の時価総額は発行済ベースで ₩888.3兆、自己株式控除後で ₩857.5兆。
5. **ASML の中国比率 23%**: ASML の資料本文では読めず、二次記事のみ(複数の記事で一致)。4Q25 の EPS も未確認。
6. **Broadcom 12/4 下落の原因、MATCH Act の採決時期と JPMorgan 試算**: 訂正 5・6 のとおり未確認。
7. **Broadcom の決算日 12/9**: stockanalysis の「Earnings Date Dec 9, 2026」だけで確認(Broadcom IR は 403)。
8. **11/14 時点の stockanalysis 表示値(【旧】)**: ページが更新済みで再現できない。PDF の主張値とは整合する(例: 347.01 ÷ 7.83 = 44.32)。
9. **SKHY の価格**: Yahoo の 1 系統のみ。取引所の公式終値とは照合していない。

(上の 3・4・6・7 は 6 節の追補で一部解消した。)

## 6. 追補(2026-12-06、中断後の完了作業)

検証表の網羅性: メモの判定表の 12 ID すべてに行があり、1〜5 節に未完の箇所は無かった。以下は主要な訂正の再確認と、未解決事項の追加調査の結果。

### 6.1 主要な訂正の再確認(出典を開き直した結果)

| 訂正 | 再確認の方法 | 結果 |
|---|---|---|
| 1(ASML の株式投資評価益 €509.7m) | Form 6-K 財務諸表を再読。Income from operations 5,172.8 / Gain (loss) on equity investments 509.7(3Q25 は —)/ Interest and other, net 68.2 / Income before income taxes 5,750.7 / Income tax expense (925.0) / Profit related to equity method investments 134.7 / Net income 4,960.4 | **訂正は正しい**(確度 高)。あわせて加重平均株式数 基本 383.1百万・希薄化後 383.5百万、現金 €8,030.9m、短期投資 €4,704.2m、長期債務 €1,963.0m、1–9月の配当支払 €2,376.8m・自己株式取得 €6,148.4m を確認。 https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/financial_statementsxusx.htm |
| 2(S1 の合計 ₩32.6兆は「純額」) | SK hynix 四半期報告書(Form 6-K、2026-11-16 提出)の連結損益計算書(3 か月、百万ウォン): Finance income (20,429,273)、Finance expenses 12,170,116、持分法損益 26,767、Other income 18,565、Other expenses 71,261、Profit before income tax 50,708,500、Income tax expense 10,932,907、Profit for the period 39,775,593 | **訂正は正しい。営業外の純損失 ₩32.63兆(=50,708,500−83,333,818=−32,625,318)と法人税 ₩10.93兆は一次資料で確認できた**(確度 高)。金融収益が四半期でマイナス ₩20.43兆になっており(1–9月累計 62,485,891)、上期に計上した評価益の戻しが主因とみられる。「為替 ₩11.63兆・投資資産 ₩22.92兆」という内訳の行は一次資料に無く、二次(Investing.com)のまま。 https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm |
| 3(SKHY のプレミアム) | Yahoo Finance chart API を再取得: SKHY 11/13 $131.79、12/4 $132.32、USD/KRW 11/13 1,333.78、12/4 1,316.39 | **訂正は正しい**(+44.6% / +39.0% を再現)。価格は二次データ 1 系統のまま(確度 中)。 |
| 4(424B4: 新株 17,790,000 株) | 424B4 を再読 | **訂正は正しい**(確度 高)。補足: 「711,075,500 common shares outstanding」は**自己株式 1,626,865 株を除いた**株数(「excludes 1,626,865 common shares held by us as treasury shares」)。発行後 728,865,500 株も自己株式控除後で、発行済総数は 730,492,365 株(四半期報告書と一致)。SK square は独禁法上 20% 以上の保有維持が必要との記載あり。 https://www.sec.gov/Archives/edgar/data/2120882/000119312526299963/d32785d424b4.htm |
| 5(Broadcom 12/4 下落の原因) | Unusual Whales(2026-12-04)の本文を開いた | **検証側の指摘を取り下げ**。メモの記述(WSJ 報道、年率約 $50bn、目標を約 20% 下回る)は二次情報で確認できた(上の訂正 5 の【追補】)。 |
| 6(MATCH Act) | NL Times(2026-11-30)の本文を開いた | **一部見直し**。JPMorgan 試算は確認、採決時期とオランダ外相発言は未確認のまま(上の訂正 6 の【追補】)。 |
| 7(SK hynix の適時開示) | 12/1 の 6-K を再読: 韓国取引所の照会(オハイオ州で 2026年末までに DRAM 工場を着工との報道)に対し「neither pursued nor made any decision to commence construction」 | **訂正は正しい**(確度 高)。11/27 の 6-K は再読していない。 https://www.sec.gov/Archives/edgar/data/2120882/000119312526482781/d150693d6k.htm |

### 6.2 新たに解消できた事項

1. **SK hynix の発行済株式数(5 節の 4 を解消)**: 四半期報告書(6-K、2026-11-16)によると、2026-09-30 の発行済総数は 730,492,365 株、自己株式 19,375,769 株。**2026-11-05 に自己株式 23,693,272 株の消却を完了し、消却後の発行済総数は 706,799,093 株**。この 23,693,272 株は 2026-08-20〜10-21 に市場で取得した分で、取得総額は ₩40,004,339,063,500(平均約 ₩1,688,426/株)。2026-02-09 にも 15,300,000 株を消却。ADR の裏付け新株 17,790,000 株は「2026-07-29 に第三者割当で発行」と記載。stockanalysis の 711.12百万株は 9/30 時点の「発行済 − 自己株式」(730,492,365 − 19,375,769 = 711,116,596)に一致し、11/5 の消却とその後の取得は未反映。メモの「自社株消却とみられる」は、消却があった点は正しいが、711.12百万株の説明としては誤り。12/4 時点の時価総額は発行済ベースで ₩1,253,000 × 706,799,093 = ₩885.6兆。新しい取得枠(14,920,000 株、10/29〜2027-01-28)の進捗は不明で、自己株式控除後の株数は確定できない。
2. **SK hynix のその他の一次情報(同報告書)**: 最大株主 SK square 146,100,000 株(20.00%、9/30)。3Q 配当 ₩20,000/株(10/28 取締役会決議)。投資計画の開示: 龍仁クラスター第1〜6期 ₩35.2246兆(2026-08-07)、清州 M17 ₩19.1兆(2026-08-07)、P&T7 ₩7.0931兆(2026-07-22)。ADR 調達資金のうち設備資金予定 ₩39.89兆、使用済み ₩6.18兆。1–9月の税引前利益 ₩225.03兆、法人税 ₩50.99兆、純利益 ₩174.04兆。主要顧客別の売上比率はこの範囲では読めなかった。
3. **コンセンサス EPS の第2データ源**: Nasdaq.com の API を再取得し、3 節の表の値(TSM $17.36/$22.90、ASML $46.34/$62.23、AVGO $10.20/$17.28、SKHY $24.97/$39.15)を再現。アナリスト数は 9 / 7 / 14〜15 / 7 人で、stockanalysis(36〜44 人)より母数が少ない。
4. **コンセンサス売上(stockanalysis、2026-12-06 取得)**: TSM FY2026E NT$5.59兆 / FY2027E NT$7.71兆、ASML €44.45bn / €57.65bn、AVGO $105.96bn / $174.35bn、SK hynix ₩364.57兆 / ₩584.03兆。
5. **Broadcom の決算日**: 12/9 は Unusual Whales の記事でも確認(二次 2 本目)。
6. **Broadcom の自社株買い**: 10-Q の注記に「we repurchased and retired 25 million and 16 million shares for $8,450 million and $2,450 million, respectively」(対象期間は読めた範囲では特定できず)。

### 6.3 なお未解決

1. **Broadcom の顧客集中(販売代理店 1 社 50%、上位 5 エンド顧客 約 55%)**: 一次資料では確認できないまま。10-Q 本文は offset 62,000 で読み直しても株式報酬の注記で終わり、MD&A に届かない。検索 2 回でも 10-Q の該当文は出なかった(検索結果には「FY2026 上期の上位 5 エンド顧客は約 45%」「FY2025 は 1 顧客 32%・上位 5 で約 40%」とする二次サイトがある)。autobound.ai の要約 1 本に依拠。
2. **Broadcom の AI 受注残**: 3Q の説明会・リリースに金額なし。使えるのは RPO $179.2bn(10-Q)と AI 売上見通し(FY2027 約 $115bn、FY2028 約 $230bn、説明会)。
3. **SK hynix の営業外損失の内訳と対象資産**: 純額は一次で確認できたが、為替・投資資産の内訳と評価損の対象資産は一次資料で未確認。
4. **MATCH Act の採決時期**、WSJ の記事そのもの、11/14 時点の stockanalysis 表示値は未確認のまま。
