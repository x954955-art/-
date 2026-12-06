# 独立再検証: Cerebras (CBRS) / Applied Optoelectronics (AAOI) / POET Technologies (POET)

作成: 2026-12-06(日)。直近の米国市場終値は 2026-12-04(金)。対象メモ: `cerebras_aaoi_poet.md`(第1次メモ)。
本ファイルは第二検証者による反証チェックの完成版(前任者の暫定スタブ C1・C2 は自分で読み直したうえで全面的に置き換えた)。

方法と制約
- 「確認」は、このセッションで自分が出典ページを開いて該当の数字・日付・名称を読んだものに限る。株価は `price_data.md`(Yahoo Finance chart API、二次データ)を所与とした。
- SEC の本文 HTML は取得ツールが途中で切る(Cerebras 10-Q は約 8.2 万字、424B4 は約 12.9 万字、AAOI 10-Q は Note 11 の途中まで)。切れた先は EDGAR の XBRL 個別ページ(`R##.htm`)で読んだ。424B4 の後半(Shares Eligible for Future Sale = ロックアップ条項の原文)は読めていない。
- 取得ツールは小型モデル経由で回答するため、重要な数字は別ページ(本文と R ページ、リリースと財務諸表)で二重に読んだ。訂正として記録した点は、質問を絞って 2 回目の読み直しをした。
- 開けなかったもの: Cerebras IR の Investor FAQs(HTTP 403。回避はしていない)、stockanalysis.com の POET 予想ページ(HTTP 404)。

## (1) 判定表

| ID | メモの記載 | 出典で確認した内容(短い引用つき) | 判定 | 出典URLと日付 |
|---|---|---|---|---|
| C1 | 2026-05-13 値決め $185.00、5/14 Nasdaq「CBRS」で取引開始、5/15 クローズ。Class A 34,500,000 株、純手取金 約 $6.2B。A(1票)/B(20票)/N(無議決権) | 424B4: "Prospectus dated May 13, 2026"、30,000,000 株+オプション 4,500,000 株、$185.00、引受手数料 $4.3475/株・計 $130,425,000、費用控除前手取り $5,419,575,000、上場は Nasdaq Global Select Market「CBRS」。上場後 A 30,000,000(全量行使で 34,500,000)/ B 185,110,345 / N なし。10-Q: "On May 15, 2026, the Company completed its initial public offering"、"issued and sold 34,500,000 shares of its Class A common stock at $185.00 per share"、"net proceeds of approximately $6.2 billion"、優先株は "124,652,775 shares of Class B common stock on a one-for-one basis" に転換。10-Q 表紙: 2026-11-05 時点 A 160,084,168 / B 69,203,688 / N 13,715,508 | 確認 | https://www.sec.gov/Archives/edgar/data/2021728/000162828026035214/cerebras-424b4.htm (2026-05-13) ; https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm (2026-11-12) |
| C1-a | ロックアップは 2026-11-09 に全面解除済み | 原文(424B4 後半)は取得範囲外、会社 FAQ は 403。検索結果の二次記事は「Q3 決算発表後 2 取引日目の午前 6 時(ET)と 11/9 の早い方」「約 171M 株」と要約。ただし「11/10」とする記事も 1 本ある。5/13 の 180 日後は 2026-11-09(当方計算) | 確認(二次のみ) | https://financebuzz.com/news/cerebras-ipo-lockup-expiration-investors ; https://www.techi.com/cerebras-lockup-expiration-cbrs-share-supply/ (いずれも検索結果の要約、2026-09〜10 頃) |
| C1-b | 仮条件 $150–160、場中高値 $386.34 | 仮条件は今回も未確認(メモも「前回ノートのみ」)。場中高値 $386.34 と 5/14 終値 $311.07 は 24/7 Wall St. 記事で確認 | 仮条件=検証不能 / 高値=確認(二次のみ) | https://finance.yahoo.com/markets/stocks/articles/nvidia-bump-mostly-gone-cerebras-133705357.html (2026-12-05) |
| C2 | 11/12 発表。GAAP 売上 $210.8M(+55%)、Core 売上 $230.9M(+70%)、GAAP 粗利率 20.0%/Core 41.0%、GAAP 営業損失 $224.1M(−106.3%)、純損失 $161.2M、RPO $26.1B、現金等 $7.8B。見通しは Core のみ: Q4 $310–330M、通期 $940–960M | 8-K EX-99.1(見出し "Cerebras Systems Delivers Record Revenue in Third Quarter 2026, Raises Full-Year Outlook"、November 12, 2026): "GAAP total revenue: Record $210.8 million, up 55% year-over-year"、"Core total revenue: $230.9 million, up 70%"、"GAAP gross margin: 20%"、"Core gross margin: 41%"、Loss from operations $(224,149) 千、"GAAP operating margin: (106%)"、Net loss $(161,218) 千、1 株 $(0.67)、Core operating loss $(33,108) 千、Core Adjusted EBITDA $(3,314) 千、"$26.1 billion in remaining performance obligations"、現金 3,074,752+制限付 444,042+投資 4,286,026(千ドル)。見通し: "Core revenue of approximately $310 to $330 million" / "Core revenue of $940 to $960 million"、Core 粗利率 47–49% / 42–44%、Core 営業利益率 (1%)〜1% / (10%)〜(8%)。GAAP 見通しは無く、"the GAAP measures are not accessible on a forward-looking basis" | 確認 | https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073366/cbrsannouncesfinancialresu.htm (2026-11-12) |
| C2-a | Core 売上の定義(パススルー売上を除き、顧客ワラント償却を足し戻す) | 調整表(千ドル、Q3 2026): GAAP 210,809 − pass-through revenue 16,360 + amortization of customer warrant assets 36,424 = Core 230,873。1〜9 月: 584,324 − 34,974 + 82,739 = 632,089。Q3 2025 は調整なし(135,714)。Q3 2025 の粗利率は GAAP 40.6%/Core 40.7% | 確認 | 同上 |
| C2-b | 売上内訳 ハード $68.9M/$96.8M、クラウド $141.9M/$38.9M、1〜9 月 $584.3M/$338.5M、設備投資 1〜9 月 $1,046.1M | 10-Q: Hardware 68,881 / 96,794、Cloud and other services 141,928 / 38,920、Total 210,809 / 135,714、9M 584,324 / 338,548。"Purchases of property and equipment" $(1,046,059) 千 | 確認 | 10-Q(同上) |
| C2-c | 株式報酬 $155.1M、営業 CF −$388.9M、RPO 2025年末 $24.6B(sec-api.io) | 今回は開いていない | 検証不能(未再確認、二次) | — |
| C3 | 2025年12月の MRA。確約 750MW、オプション 1.25GW(2030年末、計 2.0GW)、期間 3〜4 年(最長 5 年)。運転資金ローン 約 $1.0B・6%・満期 2032-12-31、残高 $829.1M、相殺 $175.5M。ワラント 33,445,026 株($0.00001) | 10-Q Note 3: "750MW of AI inference compute capacity that OpenAI is contractually committed to purchase"、"option to purchase an additional 1.25GW"、"in tranches by the end of 2030 for up to a total of 2.0GW"、"three or four years that is extendable by OpenAI to a maximum of five years in total"。Note 10(R17): 2026年1月に $1,004,571 千を受領、年 6%、満期は遅くとも 2032-12-31、"$175.5 million of non-cash billings were credited as an offset"、残高 829,082(流動 706,518+非流動 122,564)、現金返済なし。Note 12(R19/R59): OpenAI Warrant は Class N 33,445,026 株・$0.00001・付与日公正価値 $82.02。**うち 4,459,337 株(2026年1月)と 5,574,171 株(2026年6月)が確定し、"As of September 30, 2026, 10,033,508 shares of the vested portion of the OpenAI Warrant had been exercised"**。追加容量分のトランシェは確定見込みに含めていない。満期は 2035-12-24 ほか | 修正が必要(ワラントの確定・行使済み分の記載漏れ。数値自体は一致) | 10-Q(同上)、https://www.sec.gov/Archives/edgar/data/2021728/000162828026073494/R17.htm 、/R19.htm 、/R59.htm (2026-11-12) |
| C3-a | 契約額「$20 billion 超」(創業者書簡) | 424B4: "a multi-year deal with OpenAI valued at more than $20 billion dollars"。10-Q に金額の記載なし | 確認 | 424B4(同上) |
| C3-b | 顧客集中 A 38/70/45/56%、B 34/<10/25/<10%、C <10/14/<10/30%。売掛金 B 64%・C 16%。A と C は関連当事者。A=MBZUAI、B=OpenAI、C=G42(社名は二次) | 10-Q Note 3: 表のとおり一致(売掛金は A が 2025年末 78%)。"Customer A and Customer C are considered related parties with respect to each other"。MRA 売上 $72.4M / $146.8M(ワラント償却 $3.2M / $6.5M 控除後)→ 総売上比 34.3% / 25.1%(当方計算)で B=OpenAI と整合。10-Q 本文に MBZUAI・G42 の社名は無いが、同 10-Q の Exhibit 10.1 が「AMENDMENT NO. 1 TO PURCHASE ORDER DATED DECEMBER 30, 2025」(Cerebras と MBZUAI、署名 2026-09-18、金額は黒塗り)。24/7 Wall St. は MBZUAI 38%・OpenAI 34% と記載(G42 の比率は同記事に無い) | 確認(比率は一次。A=MBZUAI は二次+状況証拠。「G42 7%」は sec-api.io のみで未再確認) | 10-Q(同上)、https://www.sec.gov/Archives/edgar/data/2021728/000162828026073494/exhibit101-cerebrasmbzuaip.htm 、Yahoo/24/7 Wall St.(2026-12-05) |
| C3-c | 通期の集中: G42 24.0%(2025)/85.0%(2024)、MBZUAI 62.0%(2025)、売掛金 MBZUAI 77.9%・G42 91.0%。AWS ワラント 2,696,678 株・$100.00 | 424B4(10 万字以降): "accounted for 24.0% and 85.0% of our total revenue"(G42)、MBZUAI "62.0%"、"one customer (MBZUAI) accounted for 77.9% of our accounts receivable"、"(G42) accounted for 91.0%"。AWS: "warrant to purchase up to 2,696,678 shares of our Class N common stock to AWS, at an exercise price of $100.00"。10-Q R19: AWS ワラントは 2026年6月発行、269,668 株が発行時確定、残り 2,427,010 株は支払額の閾値で確定、満期 2033-06-19 | 確認 | 424B4、R19(同上) |
| C3-d | 説明会: 初期トランシェの遅れ、原因は土地・電力・建屋、2027年下期に計画復帰、取り消しうるのは 5% 未満、ハード購入への転換権 | Motley Fool 書き起こし(説明会 2026-11-12): Feldman(CEO)"we find ourselves running behind schedule on initial tranches"、"Our delays right now are exclusively land, power, shell."。**Komin(CFO)** "we now project we will be back on schedule by the second half of 2027"、"If a delay in delivering capacity continues for 90 days or more" なら双方がその部分だけ取り消せる、"The amount we estimate could be subject to cancellation this year would be less than 5% of the total committed megawatts."、クレジットは "estimated to be relatively small"。取り消し実績なし(Feldman "That is correct.")。ハード購入への転換権: Feldman "it is in the contract. They have that right."、"their data centers are also behind schedule." | 確認(二次のみ。書き起こしは機械補助) | https://www.fool.com/earnings/call-transcripts/2026/11/13/cerebras-cbrs-q3-2026-earnings-call-transcript/ (2026-11-13) |
| C3-e | 12/4 に「OpenAI の収益が社内目標に未達」との報道で −17.7% | 24/7 Wall St.: OpenAI は "ended November with annualized revenue of about $50 billion, almost 20% below its internal target"(元報道の媒体名は記事に無い)。CBRS −17.71%($105.36)、出来高 約 14.8M 株、時間外 $101.85、Nvidia −7.81%、SOX −6.40%、6/24 の −19.60% に次ぐ下落 | 確認(二次のみ。元報道は未確認) | Yahoo/24/7 Wall St.(2026-12-05) |
| C4 | 発行済 243,003,364 株 × $108.72 = $26.42B、Core 売上見通し中央値 $950M の 27.8 倍。完全希薄化 +72.3M 株で $34.3B・36.1 倍。12/4 は $25.60B・27.0 倍 | 株数は 10-Q 表紙で確認。潜在株(千株、10-Q Note 5): 条件付発行ワラント 26,108 / オプション 19,503 / 未確定 RSU 17,139 / 条件付 PRSU 9,000 / 早期行使 481 / ESPP 95 = 72,326。stockanalysis(S&P、12/6 更新表示): Market Cap 25.60B、EV 19.69B、Shares 243.00M、Float 152.60M、Forward PE 99.43、PS 33.88、Forward PS 12.00、空売り 24.58M(10.12%)、TTM 売上 755.77M、FCF −1.39B。コンセンサス(12/2 更新): FY2026 売上 952.53M(高 960.5M / 低 947.6M、9 名)、FY2027 売上 3.00B、EPS 0.29 / 1.86(非GAAP)、目標株価 平均 $210.18(低 $155 / 高 $280、11 名)。再計算はすべて 1% 以内で一致 | 確認(株数は一次、株価・予想は二次) | 10-Q(同上)、https://stockanalysis.com/stocks/cbrs/statistics/ 、/forecast/ (2026-12-06 取得) |
| AA1 | 発行済 90,770,732 株(11/2)× $49.89 = $4.53B。Q3 売上 $269.9M(+128%)、GAAP 粗利率 28.2%、Q4 見通し $385–420M、上位 3 顧客 92%・上位 10 社 99%、1〜9 月の公募 13.08M 株・純額 $1,590.6M。11/17 に 4 本目の ATM $550M。11/6 ヒューストン 3 棟 $102.25M | 10-Q 表紙: "As of November 2, 2026, there were 90,770,732 shares"。8-K EX-99.1(2026-11-05): 売上 $269.9M(前年 $118.6M、前期 $191.9M)、GAAP 粗利率 28.2%、非GAAP 28.7%、GAAP 純利益 $6.3M($0.07)、非GAAP $14.8M($0.17)、Q4 見通し $385–420M・非GAAP 粗利率 29.5–31%・EPS $0.48–0.63("approximately 96 million shares")。10-Q Note 10: "our top three customers represented 41%, 28% and 23% of our revenue"、"top ten customers represented 99% and 97%"、9M は 42%/26%/17%、売掛金のうち "$234.5 million was due from Digicomm International Inc."。CF: "Proceeds from common stock offering, net" 1,590,647、株主資本等変動計算書: 9M 13,084 千株、Q3 5,309 千株・562,440。8-K(11/17): "aggregate offering price of up to $550 million"、Raymond James・Needham、手数料 2%。424B5(11/17): 90,771,506 株(11/16)、想定 $45.16・12,178,920 株、9/30 後の ATM 売却 718,324 株・約 $75.9M。8-K(11/6 事象): Hightower Business Park の建物 1〜3、約 736,216 平方フィート、$102,250,000 | 確認 | https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm (2026-11-05) ; https://www.sec.gov/Archives/edgar/data/1158114/000168316826008351/aaoi_ex9901.htm (2026-11-05) ; https://www.sec.gov/Archives/edgar/data/1158114/000110465926129055/tm2629531d2_8k.htm ; https://www.sec.gov/Archives/edgar/data/1158114/000110465926129051/tm2629531-1_424b5.htm (2026-11-17) ; https://www.sec.gov/Archives/edgar/data/1158114/000168316826008616/aaoi_8k.htm (2026-11-12 提出) |
| AA1-a | ATM 4 本(#1 $250M→$500M、#2 $600M、#3 $600M、#4 $550M) | #1: 原契約は "as of February 26, 2026"、3/12 の Amendment No. 1 で "from $250,000,000 to $500,000,000"、3/12 までに "2,476,307 shares … approximately $249,999,983"。#2: 5/14 契約、"up to $600 million"。#3: 8/21 契約。10-Q の後発事象は「2026-10-01 に 3 本目の ATM を完了、約 5.7M 株、加重平均 $105.36、費用・手数料控除後 約 $588M」。#4: 11/17、販売実績の開示なし。#1 の $500M 完了時期と #2 単独の実績は一次資料で未確認 | 確認(#1 完了・#2 実績は未確認) | https://www.sec.gov/Archives/edgar/data/1158114/000110465926027101/tm268500d1_8k.htm (2026-03-12) ; https://www.sec.gov/Archives/edgar/data/1158114/000110465926061168/tm2614157d2_8k.htm (2026-05-14) ; https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/R26.htm (2026-11-05) |
| AA1-b | 株数の推移(年末 27.32 / 28.62 / 38.15 / 49.39 / 75.00、9/30 89.89 百万株) | 10-Q 株主資本等変動計算書(千株): 2024-12-31 49,393、2025-06-30 61,890、2025-09-30 68,065、2025-12-31 74,998、2026-06-30 84,386、2026-09-30 89,885。2025年1〜9 月の公募は 17,052 千株・$342,562 千。2021〜2023年末は stockanalysis(二次)で 27.32 / 28.62 / 38.15 を確認 | 確認(2024年以降は一次、2021〜2023 は二次) | https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/R6.htm ; https://stockanalysis.com/stocks/aaoi/financials/balance-sheet/ (2026-12-06 取得) |
| AA1-c | 転換社債 帳簿 $128.8M、逆希薄化 2,884 千株。Amazon ワラント 最大 7,945,399 株・$23.6956・10 年、発行時 1,324,233 株行使可、残り 6,621,166 株は累計 $4B の購入で確定、1〜9 月に約 $4.1M を控除 | 貸借対照表: Convertible senior notes 128,836。R52(千株): Convertible Debt 2,884、Amazon Warrant 6,621(Q3)/ 7,945(9M)、RSU 0(Q3)/ 2,045(9M)。R42: 7,945,399 株、$23.6956、10 年、発行時 1,324,233、未確定 6,621,166、ベンチマーク $4,000.0M、9/30 時点 $161.7M、$4.1M。2030年債の発行条件(元本 $125.0M、転換率 23.0884)は今回未確認 | 確認(発行条件は未再確認) | https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/R52.htm 、/R42.htm (2026-11-05) |
| AA1-d | 新クレジット契約(10/30、East West Bank、リボルバー $30M+ターム $170M、+$50M、満期 2030-10-30) | 10-Q 後発事象(R26): $200M のクレジット契約、$30M revolving+$170M initial term loan、満期 2030-10-30、増額 $50M まで、BOKF 枠は解約。金利条件は今回未確認。9/30 の借入(Note 11): 長期借入 計 $96,576 千(流動 59,990+非流動 36,586、中国・台湾の銀行枠)、銀行引受手形 $51,509 千、未使用枠 $63.4M。**$1.2B の枠は 10-Q に無い** | 確認(金利は未再確認) | https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/R26.htm 、/R18.htm (2026-11-05) |
| AA1-e | 説明会(GuruFocus): 800G $47.5M、400G $93.4M、1.6T 受注 約 $415M・Q4 出荷 $50–70M、LTA $1B–$1.5B(2026年6月〜2029年5月、需要の 10% 以上)、2 件目は約 5 倍、能力 月 33 万個→年末 50 万個超→2027年末 100 万個超、Q3 設備投資 $501M | GuruFocus(2026-11-07): "$47.5 million, nearly quadrupled sequentially"、"$93.4 million"、"about $415 million in orders but can only deliver $50–$70 million in Q4 due to DSP supply bottlenecks"、"$1 billion–$1.5 billion in revenue"、"a minimum of 10% of the customer's 1.6T requirements over three years"、"in final stages, potentially five times larger than the first"、"approaching 330,000 units per month"、"$501 million in Q3, including $142.8 million in equipment prepayments"、"one CATV at 41%, two data center at 28% and 23%"、"a $1.2 billion debt facility signed the prior week"、"leaning more on debt than equity" | 確認(二次のみ)。$1.2B は一次資料と不整合のまま | https://www.gurufocus.com/news/9183963/applied-optoelectronics-inc-aaoi-q3-2026-earnings-call-highlights-record-revenue-return-to-gaap-profitability-and-a-15-billion-hyperscale-lta (2026-11-07) |
| AA1-f | 10-K(2025年度)の通期集中(Digicomm 53.1% 等)、2025年の ATM 4 本、競合の列挙、stockanalysis 統計 | 10-K は今回開いていない。stockanalysis 統計は確認: Market Cap 3.56B、EV 3.31B、Forward PE 14.01、PS 4.77、Forward PS 1.74、空売り 19.30M(21.26%)、TTM 売上 747.22M、Capex −1.19B、FCF −1.30B。予想(11/6 更新): FY2026 売上 1.01B・EPS 0.70、FY2027 売上 2.38B・EPS 3.36、目標 平均 $109(低 $45 / 高 $165、6 名) | 10-K 分=検証不能(未再確認)/ stockanalysis 分=確認 | https://stockanalysis.com/stocks/aaoi/statistics/ 、/forecast/ (2026-12-06 取得) |
| P1 | TTM 売上 $1,712,950、174,215,937 株 × $5.13 = $893.7M、6/30 の現金+短期投資 $796.3 million、Q3 決算 11/16。Q3 売上 $1,026,087(+244%)、純損失 $7.56M、現金+短期投資 $774.3M、営業 CF −$12.7M、次回 2027-03-01、CFO 交代 11/2 | リリース("TORONTO, Nov. 16, 2026"、見出し "POET Technologies Reports Record Q3 2026 Revenue of $1.03M, Up 244%"): 四半期売上 298,434 / 341,202 / 503,389 / 569,925 / 1,026,087、"Cash and short-term investments were $774.3 million at September 30, 2026, compared with $796.3 million at June 30, 2026."、純損失 (7,560,556)・1 株 (0.04)、"Cash used in operations was $12.7 million, compared with $12.2 million"、"will report its fourth-quarter and full-year 2026 results on March 1, 2027"、"Appointed Giovanni Pacelli as Chief Financial Officer, effective November 2, 2026, succeeding Thomas Mika"。中間財務諸表: 現金同等物 $276,018,170、短期投資 $498,354,602(計 $774,372,772)、総資産 $875,836,593、負債 $27,560,551、株主資本 $848,276,042、デリバティブ・ワラント負債 $15,605,786、9M 売上 $2,099,401、9M 純損失 $(31,242,702)、9M 営業 CF $(33,669,803)、発行済 174,215,937 株。MD&A(11/16 付): 174,215,937 株(9/30 と 11/16) | 確認 | https://www.sec.gov/Archives/edgar/data/1437424/000117184326007469/exh_991.htm ; https://www.sec.gov/Archives/edgar/data/1437424/000149315226051994/ex99-1.htm ; /ex99-2.htm (2026-11-16) |
| P1-a | 30,000 個の出荷が 2027年Q2 までに後ずれ | リリース: "including the 30,000 engines originally targeted for 2026, by the second quarter of 2027"、CEO "We expect to ship our current backlog of optical engines, including the 30,000 engines we had targeted for 2026"、"Fourth-quarter shipments are expected to exceed the Company's total shipments for the first three quarters of 2026"。単位は "engines" | 確認 | リリース(同上) |
| P1-b | 2026年の増資(1/23 20,689,656 株 × $7.25、5/18 19,047,620 ユニット × $21.00、ワラント $26.25・満期 2029-05-18)、潜在株(ワラント 78,729,968、オプション 5,216,495、RSU 5,785,031)、顧客ワラント 22,921,408($8.25、確定 2,292,140)、$30M 貸付(6%) | 中間財務諸表で数値はすべて一致。ただし 5 月ユニットのワラント期間は、Note 11 本文が "for a period of five (5) years from the date of closing at a price of $26.25"、Note 12 の表が満期 "May 18, 2029"、Note 21 の評価前提が "estimated life of 3 years" と読め、**文書内で食い違う**(取得ツールの読みによる。原本での再確認が必要)。2025年10月のワラント 13,636,364 個は 2026-03-06 に USD 建てへ改定され行使価格 $7.12(満期 2030-10-07)。貸付は 3 回計 $30,000,000(1/7、1/21、4/23)、6.0%、相手先非開示 | 確認(ワラント満期は未解決) | 中間財務諸表(同上) |
| P1-c | 調達額の推移(2024年 $80M 超、2025年 $55M、2025Q4 $225M、2026Q1 $150M、2026Q2 $400M、累計 $840M 超)、Lumilens($50M、5 年で $500M 超)、LITEON・Lessengers・Globetronics・NationGate、Sanan 合弁解消 | MD&A で各記述を確認("could scale to $500+ million in cumulative purchases from POET over five years"、Globetronics "capacity to produce 1 million optical engines annually")。ただし内訳の単純合計は 80+55+225+150+400=$910M で、"exceeded $840 million" と一致しない(MD&A 内の記述の区切り方による可能性。未解決)。Sanan IC に対する転換債務 $5.8M の記載あり。Marvell/Celestial AI の取り消しは MD&A の読めた範囲(10 万字まで)に無く、未確認 | 確認(合計の不一致と Marvell は未解決) | MD&A(同上) |
| X1 | Cerebras: 1〜9 月設備投資 $1,046M=GAAP 売上の 1.8 倍、未開始リース $8.5B(二次)、分離型推論、TSMC。AAOI: 競合、DSP 不足。POET: 30,000 個の後ずれ。12/1 Nvidia 協業、11/17 AMD | 設備投資・売上は一次で確認(1.79 倍)。**$8.5B は 10-Q Note 15(R22)に明記**: "Aggregate undiscounted future minimum lease payments under these agreements total approximately $8.5 billion"、開始は 2026〜2027年。後発事象(R24)で Q4 に追加 "approximately $217.8 million"。オペレーティング・リース負債 $621,139 千。仕入先集中 "Two suppliers accounted for 12% and 11% of total purchases"。リボルバー $850M(Morgan Stanley Senior Funding、2031-04-14 満期、未使用、最低流動性 $150M)。説明会: "Today, our cloud serves customers using AMD GPUs for prefill and Cerebras CS-3 systems for decode."、"we have sufficient wafer commitments from TSMC"、"The WSE-5 taped out on June 15th."、"The CS-5 will more than double the speed of CS-4."、"2,000 tokens per second"、"In 2027, more than 75% of our data center capacity comes online outside of the U.S."。訴訟: 2025年10月提訴の著作権侵害の集団訴訟(N.D. Cal.)。AMD の 11/17 発表、CPO・シェア推計、AAOI 10-K の競合列挙、Marvell/Lumentum は今回開いていない | 確認(Cerebras 分は一次+書き起こし。CPO・シェア・AMD 11/17 は未再確認の二次) | https://www.sec.gov/Archives/edgar/data/2021728/000162828026073494/R22.htm 、/R24.htm 、/R23.htm 、/R17.htm (2026-11-12) ; Motley Fool 書き起こし(2026-11-13) |
| X1-a | Nvidia 協業(12/1): GB300 NVL72 が prefill、CS-3 が decode、Dynamo が調整。2026年中に Cerebras Cloud、顧客 DC 導入は開始済み、2027年に Vera Rubin NVL72 と CS-4/CS-5。金額・出資・購入確約・顧客名なし | NVIDIA Newsroom(December 1, 2026、"GTC Washington, D.C."、見出し "Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference"): "a multiyear strategic collaboration"、"NVIDIA GB300 NVL72 systems for prompt processing with Cerebras CS-3 systems for token generation"、"The initial solution is expected to be available through Cerebras Cloud this year."、"Deployments in customers' data centers have also begun."。金額・出資・購入確約・期間の具体年数・顧客名は記載なし | 確認 | https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference (2026-12-01) |
| X2 | CBRS 12/1 +17.3%(Nvidia 協業)、12/4 −17.7%(OpenAI 報道+SOX −6.40%)。AAOI 11/18 −9.8%($550M ATM)。11/12 以降 Cerebras の 8-K なし、AAOI は 11/17 が最後、POET は 11/16 より後の 6-K なし | 騰落率は price_data.md から再計算して一致(+17.29% / −17.71% / −9.80%)。EDGAR 一覧: Cerebras は 11/12 の 8-K・10-Q の後は SCHEDULE 13G/A(11/16、4 件)のみ。AAOI は 11/17 の 8-K・424B5 の後に SCHEDULE 13G(11/19)のみ。POET は 11/16 の 6-K 2 本と 13G/A が最後。12/4 の理由は C3-e のとおり二次 1 本。AAOI の ATM 届出が「引け後」かどうか、11/18 の下落理由の報道(Investing.com、Benzinga)は今回開いていない。メモの「同じ金額の調達に必要な株数は高値時の約 5 倍」は $223.10 ÷ $39.25 = 5.68 倍で、「約 5.7 倍」が正確 | 修正が必要(軽微: 5 倍→約 5.7 倍。他は確認) | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0002021728&type=&dateb=&owner=exclude&count=40 ; 同 CIK=0001158114 ; 同 CIK=0001437424 (2026-12-06 取得) |

## (2) 必要な訂正(根拠つき)

1. **C3: OpenAI ワラントは「全量が未行使の潜在株」ではない(確度: 高)**
   - メモ: 「OpenAI へのワラント 33,445,026 株」「権利確定条件と確定済み株数は読めた範囲に記載なし」「ワラント保有者(33.4M 株、11/5 の発行済の約 14% 相当)」。
   - 出典(10-Q Note 12、R19 と R59 の 2 ページで読み直し): 33,445,026 株のうち 4,459,337 株(2026年1月)+5,574,171 株(2026年6月)=10,033,508 株が確定し、2026-09-30 までに行使済み。つまりこの分はすでに発行済株式(Class N 13,715,508 株の大半)に入っている。未確定の残りは 23,411,518 株(発行済の 9.6%)。
   - 検算: 残り 23,411,518+AWS ワラント 2,696,678=26,108,196 で、1 株損失の注記の「条件付発行ワラント 26,108 千株」と一致する。したがってメモの完全希薄化株数(243.00M+72.33M=315.33M)は二重計上になっておらず、そのまま使える。直すのは説明文だけ。
   - 訂正文: 「OpenAI ワラントは Class N 33,445,026 株(行使価格 $0.00001)。うち 10,033,508 株は確定・行使済みで発行済株式に含まれる。未確定の残り 23,411,518 株は容量の引き渡し・時価総額・支払いなどの節目で確定し、追加容量(1.25GW)に連動する分は会社自身が確定見込みに入れていない。」
2. **C3/X1: 未開始のデータセンター賃借 $8.5B は一次資料にある(確度: 高)**
   - メモは sec-api.io(二次)を出典にしていた。10-Q Note 15(R22・R68)に「割引前 約 $8.5 billion、開始は 2026〜2027年」と明記。加えて後発事象として Q4 に約 $217.8M の追加賃借(R24)。メモの分類を「一次」に上げ、$217.8M を追記する。
3. **C3: 発言者の帰属(確度: 中、書き起こしは二次)**
   - 判定表の書き方だと「2027年下期に計画へ復帰」も CEO の発言に読めるが、書き起こしでは CFO の Komin 氏。「5% 未満」も Komin 氏で、「遅延が 90 日以上続いた場合に、その部分だけを双方が取り消せる」という条件つき、かつ「今年(this year)」の見積り。CEO の発言は「遅れている」「原因は土地・電力・建屋だけ」。
4. **AA1: ATM の日付の精緻化(確度: 高)**
   - #1 の原契約日は 2026-02-26(メモは「2026年2〜3月」)。#3 は 10-Q の後発事象で「2026-10-01 に完了、約 5.7M 株、加重平均 $105.36、純額 約 $588M」(メモは「10/5 に完了発表」。発表日と完了日の違いで矛盾ではない)。
5. **AA1: 10-Q の後発事象にある原材料の供給契約がメモに無い(確度: 高、1 回読み)**
   - 2026-11-02、主要原材料の 5 年間の供給枠組み契約と年間購入契約(年間 最大 約 $194.4M、前払い 最大 $40.0M、うち $20.0M は 2026年中)。供給側の輸出・引き渡しは "obtaining and maintaining required regulatory approvals in China" が条件。分析材料(供給リスク)として追記すべき。原材料名は R26 の要約に無い。
6. **X2: 「約 5 倍」→「約 5.7 倍」(確度: 高)**
   - $223.10(2026-05-13 終値)÷ $39.25(12/4 終値)= 5.68。
7. **P1: 出典内の不整合 2 点をメモは拾っていない(確度: 低〜中。取得ツール越しの読みなので原本確認が必要)**
   - 5 月発行ワラントの期間: 本文「5 年」に対し表は「2029-05-18」(3 年)。メモは 2029-05-18 を採用。
   - 調達額の内訳合計 $910M と「累計 $840M 超」の不一致。
8. **軽微(訂正不要だが表記に注意)**
   - 現金+短期投資は財務諸表の合計が $774,372,772(= $774.4M)、リリースの表記は "$774.3 million"。メモは両方を混用。引用はリリースの $774.3M、計算は $774,372,772 を使う。
   - stockanalysis 統計ページの更新表示は取得時点で「Dec 6, 2026」(メモは 12/5)。数値は同じ。
   - 書き起こしはモデル名を "Kimi 3.1" と "Kimi K3.1" の両方で表記している。

反証を試みて崩れなかった点: C1・C2・C4・AA1・P1 の判定表の数値は、一次資料と 1 桁も違わなかった。訂正リリース、修正届出(10-Q/A、8-K/A)、否定報道は、EDGAR 一覧と検索の範囲で見つからなかった。

## (3) 派生数値の再計算(Python、差 1% 超のみ指摘)

| 項目 | 式 | 再計算 | メモ | 差 |
|---|---|---:|---:|---|
| CBRS 時価総額 11/13 | 243,003,364 × $108.72 | $26.419B | $26.42B | 一致 |
| CBRS 時価総額 12/4 | 243,003,364 × $105.36 | $25.603B | $25.60B | 一致 |
| 同 ÷ Core 売上見通し中央値 $950M | | 27.81 倍 / 26.95 倍 | 27.8 / 27.0 | 一致 |
| 同 ÷ コンセンサス $952.53M | | 27.74 倍 / 26.88 倍 | 27.7 / 26.9 | 一致 |
| 同 ÷ FY2027 コンセンサス $3.00B | | 8.81 倍 / 8.53 倍 | 8.8 / 8.5 | 一致 |
| 完全希薄化(単純合算) | (243,003,364+72,326,000) × 株価 | $34.283B / $33.223B、36.09 倍 / 34.97 倍 | $34.28B / $33.22B、36.1 / 35.0 | 一致 |
| 予想 PER(非GAAP) | 株価 ÷ 0.29、÷ 1.86 | 374.9 / 363.3、58.5 / 56.6 | 375 / 363、58.5 / 56.6 | 一致 |
| IPO 総額・手数料控除後 | 34.5M × $185 / × $180.6525 | $6,382.5M / $6,232.5M | 同 | 一致 |
| Q3 売上成長率 | 210,809 ÷ 135,714 − 1 | +55.3% | +55% | 一致 |
| Core 売上 | 210,809 − 16,360 + 36,424 | 230,873 | $230.9M | 一致 |
| 通期 Core 見通しの整合 | 9M Core 632,089 + Q4 310〜330 | $942〜962M | $940–960M | 整合 |
| 営業利益率 | −224,149 ÷ 210,809 | −106.3% | −106.3% | 一致 |
| 設備投資 ÷ 売上(9M) | 1,046.059 ÷ 584.324 | 1.79 倍 | 1.8 倍 | 一致 |
| OpenAI 売上比(Q3 / 9M) | 72.4 ÷ 210.8、146.8 ÷ 584.3 | 34.3% / 25.1% | 34% / 25% | 一致(丸め) |
| OpenAI ワラント ÷ 発行済 | 33,445,026 ÷ 243,003,364 | 13.8% | 約 14% | 丸め(未確定分だけなら 9.6%) |
| 12/4 対 公開価格・場中高値 | 105.36 ÷ 185、÷ 386.34 | −43.0% / −72.7% | −43% / −73% | 一致 |
| 12/1 の上昇分のうち 12/4 に消えた割合 | (128.03−105.36) ÷ (128.03−99.56) | 79.6% | 約 8 割 | 一致 |
| EV ÷ 売上 | 19.69B ÷ 952.53M | 20.67 倍 | 20.7 倍 | 一致 |
| 5/13 の 180 日後 | | 2026-11-09 | 11/9 | 一致 |
| AAOI 時価総額 | 90,770,732 × $49.89 / 90,771,506 × $39.25 | $4.529B / $3.563B | $4.53B / $3.56B | 一致 |
| AAOI 売上成長率 | 269,875 ÷ 118,630 − 1 | +127.5% | +128% | 一致 |
| AAOI 倍率(FY2026 売上 $1.01B、EPS 0.70 / 3.36) | | P/S 4.48 / 3.53、PER 71.3 / 56.1、14.8 / 11.7 | 4.5 / 3.5、71 / 56、14.8 / 11.7 | 一致 |
| AAOI 株数増 | 90.77 ÷ 38.15、÷ 74.998 | 2.38 倍(+137.9%)、+21.0% | 2.38 倍、+21% | 一致 |
| ATM 上限合計・純調達 | 500+600+600+550 / 1,590.6+75.9×0.98 | $2,250M / $1,665.0M | $2.25B / 約 $1.67B | 一致 |
| #2 の純額(逆算) | 1,590.6 − 490.0 −(588.0 − 74.4) | $587.0M | 約 $0.59B | 一致 |
| 潜在株合算・ATM#4 込み | 90.77+0.92+0.59+7.95+2.88(+12.18) | 103.1M / 115.3M(+27.0%) | 103.1M / 約 115M(+27%) | 一致 |
| 転換社債元本・転換価格 | 2,884 ÷ 23.0884 / 1,000 ÷ 23.0884 | $124.9M / $43.31 | 同 | 一致 |
| Digicomm の売掛金比 | 234.5 ÷ 413.8 | 56.7% | 57% | 一致 |
| **高値時との必要株数比** | 223.10 ÷ 39.25 | **5.68 倍** | 約 5 倍 | **+13.7%(要修正)** |
| POET TTM 売上 | 4 四半期の合計 | $1,712,950 / $2,440,603 | 同 | 一致 |
| POET 時価総額 | 174,215,937 × $5.13 / × $4.30 | $893.7M / $749.1M | 同 | 一致 |
| POET 売上倍率 | | 521.7 倍 / 306.9 倍 | 522 / 307 | 一致 |
| POET 1 株あたり手元資金 | 774,372,772 ÷ 174,215,937 | $4.44 | $4.44 | 一致 |
| POET 株数増 | 174.22 ÷ 42.49 | 4.10 倍(+310.0%) | 4.1 倍(+310%) | 一致 |
| POET 潜在株合算 | 174.22+78.73+5.22+5.79 | 263.9M | 263.9M | 一致 |
| POET 5 月公募価格比 | 4.30 ÷ 21.00 | 20.5% | 20% | 丸め |
| **POET 調達額の内訳合計** | 80+55+225+150+400 | **$910M** | 累計 $840M 超 | **不一致(出典側、未解決)** |

## (4) 解消できた未確認事項

- Cerebras の上場区分は Nasdaq Global Select Market(424B4 表紙で確認。メモは「前回ノートのみ」)。
- Core 売上の調整表(パススルー −$16.4M、ワラント償却 +$36.4M)と、GAAP 見通しを出さない理由の文言。前年同期の粗利率 GAAP 40.6%(メモは二次)も 8-K で確認。
- OpenAI ワラントの確定状況(10,033,508 株が確定・行使済み、残り 23,411,518 株)、付与日公正価値 $82.02、満期、AWS ワラントの確定状況(269,668 株確定、満期 2033-06-19)、G42 ワラント 2 本(1,857,516 株と 1,655,975 株、いずれも行使済み)。顧客ワラント資産の残高 $1.1B(2031年10月まで売上から控除)。
- 運転資金ローンの条件(6%、満期 2032-12-31、現金返済なし、MRA 終了時は即時返済になりうる)を 10-Q Note 10 で確認。リボルバーは 2026-04-14 契約、$250M → 6/17 に $850M、未使用。
- 未開始リース $8.5B(一次)、Q4 の追加 $217.8M、オペレーティング・リース負債 $621.1M。購入確約は少額(2026年残 $1.2M、2027年 $4.5M、2028年 $0.5M)で、TSMC との確約額は注記に無い。
- MBZUAI が Cerebras の相手先であることを示す一次資料(10-Q Exhibit 10.1、2025-12-30 付発注書の変更契約)。
- 説明会の「5% 未満」の条件(90 日以上の遅延、今年分の見積り、取り消し実績なし)と発言者。
- AAOI の ATM #1 の原契約日(2026-02-26)、#3 の完了日・株数・純額(10-Q 後発事象)、2025年1〜9 月の公募(17,052 千株・$342.6M)、四半期末ごとの株数。
- AAOI の借入の内訳(中国・台湾の銀行枠 計 $96.6M、銀行引受手形 $51.5M)と、$1.2B の枠が 10-Q に存在しないこと。
- AAOI の顧客集中の原文(Note 10)と、売掛金 $234.5M が Digicomm 向けであること。
- POET の 6/30 と 9/30 の現金+短期投資($796.3 million / $774.3 million)と出荷後ずれの原文、MD&A 日付時点の株数。
- Nvidia 協業の発表内容と、金額条件が一切無いこと。

## (5) なお不明な点

- **Cerebras のロックアップ条項の原文**: 424B4 後半が取得範囲外、会社 FAQ は HTTP 403。全面解除日は二次記事で 11/9(1 本は 11/10)。11/9 前後に実際に解除された株数の会社開示は見つからない。
- IPO の仮条件($150–160)。Cerebras の価格決定リリースは開いていない。
- Q3 2026 の顧客 C(G42)の比率「7%」、株式報酬 $155.1M、営業 CF、RPO の 2025年末値、内部者売却 $415M(いずれも sec-api.io、未再確認)。
- OpenAI 契約の総額の正確な値、MW あたり価格、トランシェの期日、遅延クレジットの金額(非開示)。稼働中の MW 数(非開示)。
- 12/4 の OpenAI 収益未達の元報道(媒体名・原文)。24/7 Wall St. 経由のみ。
- Cerebras と AMD の 11/17 発表(自社ブログ)は未確認。
- AAOI: GuruFocus の「$1.2 billion debt facility」の実体(一次資料で確認できるのは $200M+$50M)。#1 ATM の $500M 完了時期、#2 単独の実績、#4 の 11/17 以降の販売実績。2030年債の発行条件、新クレジット契約の金利。データセンター顧客 2 社(28%・23%)の社名。10-K 由来の通期集中と競合の列挙(今回未再確認)。ATM 届出が引け後だったか。Simply Wall St の「2030年までの複数年供給契約」の実体。
- POET: 5 月ワラントの満期(2029 か 2031 か)、調達額累計の不一致、Marvell/Celestial AI の発注取り消し(今回未確認)、Lumilens へのワラント付与の一次確認、訴訟の内容、$30M の貸付先、アナリスト予想(掲載なし)。
- CPO・市場シェアの推計、Nvidia の Coherent/Lumentum 出資、Marvell の Lumentum 買収(ブログ・二次のみ、今回未再確認)。
- 11/13 時点のコンセンサス(データサイトは最新値のみ)。
