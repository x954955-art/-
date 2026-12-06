# 独立再検証: Vertiv / Eaton / Alphabet / Amazon

作成日 2026-12-06(日)。対象は第1次メモ vertiv_eaton_alphabet_amazon.md。株価は price_data.md(Yahoo Finance chart API、2026-12-06 取得)を所与とした。直近の米国市場終値は 2026-12-04。

読み方
- 「確認」= 当方がこのセッションで一次資料(会社リリース、SEC 提出書類、会社サイトの決算説明会記録)を開いて読んだ。「確認(二次のみ)」= データ集約サイト・報道・書き起こしサイトでのみ確認。
- WebFetch は要約モデル経由のため、引用は短い断片。Alphabet の決算リリースだけは PDF を pdftotext で本文化し、数字を直接読んだ(確度が最も高い)。
- SEC の 10-Q(Amazon、Alphabet、Vertiv)は取得ツールが冒頭約 10 万字で切れるため、後半(MD&A、税、Part II)は読めていない。

## 1. 検証表

| ID | メモの記載 | 出典で確認した内容(短い引用つき) | 判定 | 出典URLと日付 |
|---|---|---|---|---|
| V1 | Vertiv Q3 2026: 売上 $4,313M(+61%、organic +55%)、organic 受注 +100% 超、adj. 営業利益 $1,087M(25.2%)、adj. EPS $2.21(+78%)、通期見通し 売上 $14,450–14,850M / adj. EPS $7.10–7.20 / adj. FCF $2,600–2,800M。受注残・book-to-bill は Q3 非開示 | すべて一致。"Our more than 100% organic orders growth year over year"、"Diluted EPS grew 91% to $1.95"、"Adjusted operating margin of 25.2%"。Q4 見通し(売上 $4,313–4,513M、adj. EPS $2.22–2.28)も一致。リリースに受注残・book-to-bill の記載なし。説明会でも金額は示されず("we're not planning to share orders data going forward")。10-Q の読めた範囲(Note 9 まで)にも受注残の記載なし | 確認 | https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/ (2026-10-28)、https://stockanalysis.com/stocks/vrt/transcripts/718594-q3-2026/ (2026-10-28、二次)、https://www.sec.gov/Archives/edgar/data/1674101/000162828026067893/vrt-20260930.htm (2026-10-28 提出) |
| V1-a | 最後の受注残開示: 2025 年末 $15.0B(+109%)、Q4 2025 organic 受注 約 +252%、book-to-bill 約 2.9x、adj. EPS Q4 $1.36 / 通期 $4.20 | 一致。"backlog increased to $15.0 billion, up 109%"、"organic orders up approximately 252%"、"book-to-bill ratio was ~2.9x"。通期 2025 売上 $10,229.9M | 確認 | https://www.sec.gov/Archives/edgar/data/1674101/000167410126000006/exhibit991vrt02112026.htm (2026-02-11) |
| V1-b | 11/13 に年間配当 $0.25→$0.40(+60%)、Q4 配当 $0.10、基準日 11/24、支払 12/17(メモでは【検】) | 本文を開いて一致を確認。"raised its regular annual cash dividend by 60% from $0.25 to $0.40 per share"。EDGAR 一覧で 11/13 が最新の 8-K(以後なし) | 確認 | https://www.sec.gov/Archives/edgar/data/0001674101/000162828026073564/exhibit991vrt-q42026divide.htm (2026-11-13)、https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001674101&type=&dateb=&owner=exclude&count=40 (閲覧 2026-12-06) |
| V1-c | 説明会: 「受注から納入までは引き続き 12〜18 か月」 | "We're talking about that 12, 18 months" は受注残のカバー期間を問われた際の発言で、納期(受注→納入)と明言していない。受注残の定義 "We only call backlog what is squarely a purchase order" と地域別 organic(Americas 66% / APAC 48% / EMEA 19%)、期ずれ $100–150M、増分利益率 30–35% は一致 | 修正が必要(表現) | https://stockanalysis.com/stocks/vrt/transcripts/718594-q3-2026/ (2026-10-28、二次) |
| V2 | VRT 11/13 終値 $202.07、予想 PER 21.7x、「EPS 成長 +74%」は GAAP 実績と非 GAAP 予想の比較。12/4: PE 35.81、Forward PE 20.61、EPS(ttm)$5.35、385.06M 株、時価総額 $73.75B。コンセンサス FY2026 EPS $7.19 / FY2027 $9.91、売上 $14.72B / $19.59B | 12/4 時点の値は全て一致("VRT has a market cap or net worth of $73.75 billion"、"Earnings per share was $5.35"、"EPS and Forward PE are based on non-GAAP adjusted numbers")。10-Q 表紙の株数は 385,060,421(2026-10-26)。11/13 時点の Forward PE 21.74 は前任者の記録のみで再取得不能だが、逆算 EPS($9.29)が 12/4 と同一で整合。再計算: 37.77 ÷ 21.74 − 1 = +73.7% | 確認(二次のみ) | https://stockanalysis.com/stocks/vrt/statistics/ 、https://stockanalysis.com/stocks/vrt/forecast/ (取得 2026-12-06、表示「Last updated: Dec 6, 2026」) |
| V2-a | Baird 11/23 格下げ(Outperform→Neutral、$320→$200)、2027 年 EPS 予想 $9.91(3 か月前 $9.10)、2028 年 $12.63、約 20 倍(5 年平均 27 倍)、コンセンサス目標 $333 | 一致(Luke Junk、"wall of worry is too high"、"buyers' strike")。stockanalysis の平均目標は $321.29(32 名)で TIKR の $333 と出所が異なる | 確認(二次のみ) | https://www.tikr.com/blog/baird-just-downgraded-vertiv-with-a-200-target-and-its-not-about-earnings (2026-11-23) |
| E1 | ETN Q3 2026: 売上 $8,947M(+28%: organic 19 / 買収 8 / 為替 1)、セグメント利益率 25.3%、GAAP EPS $2.77 / adj. $3.68、通期 adj. EPS $13.70–13.80、受注・受注残の伸び、book-to-bill 1.2、買収案件 | すべて一致。調整項目(買収関連 $0.30、無形資産償却 $0.62、リストラ −$0.01)、営業 CF $1,310M、FCF $1,034M、Boyd $9.55B(3/12)、Ultra PCS $1.53B(1/23)、COL Group €810M(2027 Q1)、Mobility/Dana RMT(2027 年 1–4 月、Eaton 株主 50.1%)。9/30 の現金 $528M、有利子負債 $20,106M | 確認 | https://www.sec.gov/Archives/edgar/data/0001551182/000155118226000037/etn09302026exhibit99.htm (2026-11-03) |
| E1-a | 説明会: データセンター受注(12 か月)+101%、売上 +65%、Electrical 受注残 $20B 超(+46%)、366 GW、増産 18/25 完了、2027 年「higher than 11%」、Boyd $2.7B、Mobility 約 $800M | 一致。"Orders were up 101%."、"more than $20 billion, up 46% from last year"、"18 of our 25 expansion projects are complete"、"think about a growth path which is higher than 11% here"(前段は "we see our end markets growing at least 11% next year")、"price cost was positive on a dollar basis in Q3"。データセンターの売上構成比は単独では語られていない(データセンター+distributed IT+民間航空で "roughly a third of our sales")。全社受注残の金額は不記載 | 確認(二次のみ) | https://stockanalysis.com/stocks/etn/transcripts/721435-q3-2026/ (2026-11-03) |
| E1-b | ETN 11/13 $352.97、予想 PER 22.0x、「+60%」は GAAP と非 GAAP の比較。12/4: PE 34.24、Forward PE 21.39、EPS(ttm)$10.01、388.50M 株、$133.17B。FY2026 EPS $13.77 / FY2027 $16.49 | 12/4 の値は全て一致。売上予想 $33.64B / $37.73B も一致。11/3 以降の 8-K なし(最新は 2026-11-03)を EDGAR で確認 | 確認(二次のみ) | https://stockanalysis.com/stocks/etn/statistics/ 、https://stockanalysis.com/stocks/etn/forecast/ (取得 2026-12-06)、https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001551182&type=8-K&dateb=&owner=include&count=10 |
| G1 | Alphabet Q3 2026: 売上 $127,577M(+25%)、営業利益 $40,576M(31.8%)、その他損益 −$8,221M、純利益 $26,468M、普通株主帰属 $26,170M、EPS $2.12(前年 $2.87)、1–9 月 EPS $16.33、Cloud $30,709M(+103%)/ 営業利益 $11,121M、設備投資 Q3 $51,355M / 1–9 月 $131,953M、FCF Q3 −$9,065M / TTM +$19,747M、自社株買い 1–9 月ゼロ、配当 $0.22 | PDF 本文で全て一致。"the loss on equity securities of $8.7 billion decreased … diluted net income per common share by $1.9 billion, $6.7 billion, and $0.55"、"TPU systems sales were also a meaningful contributor to revenue growth"。現金・有価証券 $265,098M、長期債務 $125,102M。**メモに無い重要事項**: ATM による普通株発行(Q3 に Class A 12M 株 $4.3B + Class C 24M 株 $8.1B、1–9 月の普通株発行手取り $42,870M、残枠 $27.6B)、6.25% 強制転換型優先株 $19,063M、起債手取り $85,222M(1–9 月)。発行済普通株は 12,088M(2025 年末)→ 12,294M(9/30) | 修正が必要(資金調達の記載漏れ) | https://s206.q4cdn.com/479360582/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf (2026-10-28。abc.xyz の URL から転送) |
| G1-a | 10-Q: 残存履行義務 $567.7B(Cloud $560.8B、24 か月で 55% 強)、非上場株簿価 $128.2B、SpaceX $75.2B、株数 A 5,888M / B 827M / C 5,579M(10/21) | 一致。"We expect to recognize just over 55% of the revenue backlog as revenues over the next 24 months"、"Includes $75.2 billion of Space Exploration Technologies Corp."。読めた範囲に Anthropic の記載なし | 確認 | https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000084/goog-20260930.htm (2026-09-30 期) |
| G1-b | 説明会: Cloud 営業利益率 36.2%、受注残 $561B、2026 年設備投資 $195–205B 据え置き、2027 年「increase significantly」、現金 $265.1B / 長期債務 $125.1B、TPU 顧客「Nearly 100」、TPU 8t/8i、外部計算能力の利用 | 一致。"Our full year 2026 CapEx guidance range of $195 billion to $205 billion remain unchanged."、"We continue to expect our CapEx to increase significantly in 2027"、"Nearly 100 customers use TPUs today"、"We expect margin headwinds in the near term"。購入契約 $924B は読めたが、開始前リース $152B は引用が途切れ再確認できず | 確認(二次のみ) | https://stockanalysis.com/stocks/googl/transcripts/712854-q3-2026/ (2026-10-28) |
| G1-c | GOOGL 11/13 $295.77、予想 PER 21.5x。12/4: PE 14.92、Forward PE 20.76、EPS(ttm)$19.12、12.29B 株、$3.51T。FY2026 EPS $12.87(高 $19.35 / 安 $11.26)、FY2027 $15.41 | 一致。売上予想 FY2026 $499.64B / FY2027 $636.42B、FY2025 EPS $10.81 | 確認(二次のみ) | https://stockanalysis.com/stocks/googl/statistics/ 、https://stockanalysis.com/stocks/googl/forecast/ (取得 2026-12-06) |
| G1-d | Anthropic 持分: 上場前 1,654,463,134 株 + 私募 $10B、「最終目論見書ベースで 13.4%」(無議決権 Class N)、上限 14.99%、出資 2023 年 $2B・2026 年 $10B・追加最大 $30B | Motley Fool(11/18)は "14.7% and 13.7%"(公開価格決定前の届出書ベース)、"Alphabet has an ownership cap of 14.99%"、"$10 billion private placement" と記載。**13.4% は同記事の数字ではない**。SEC の FWP(約 98 万字)は 2 か所を読んだが持株表に到達できず、株数は並行メモ経由のまま | 修正が必要(出典の帰属) | https://www.fool.com/investing/2026/11/18/amazon-and-alphabet-will-own-28-percent-of-anthropic-after-ipo/ (2026-11-18、二次) |
| G1-e | 四半期の株式評価損益: Q2 +$99.0B(EPS +$6.26)、Q3 −$8.7B(−$0.55)、Q1 +$36.9B。1–9 月計 +$127.3B | Q2・Q3 は 24/7 Wall St. で一致、Q3 は一次でも一致(−$8,664M)。1–9 月合計は一次では「その他損益 +$127,478M」「債券・株式の評価益 $126,755M(CF 計算書)」まで。$127.3B は四半期値の合算で、Q1 は検索要約のみ | 確認(二次のみ) | https://247wallst.com/investing/2026/11/30/anthropics-insider-unlock-puts-amazons-and-alphabets-paper-gains-on-the-line/ (2026-11-30) |
| G1-f | 11/24 に C$6B 社債(40 年債 6.000%)、11/5 に €6B、「2026 年 6 回目」 | 11/24 の 8-K 本文を確認: "closed its underwritten public offering of C$6 billion"。4.100% 2029(C$2.0B)/ 4.800% 2034(C$1.25B)/ 5.325% 2038(C$1.5B)/ 6.000% 2066(C$1.25B)。11/5 の 8-K(Item 8.01)は存在のみ確認、€6B と「6 回目」は本文未確認 | 確認(C$6B)/ 確認(二次のみ)(€6B・回数) | https://www.sec.gov/Archives/edgar/data/1652044/000119312526475973/d91615d8k.htm (2026-11-24) |
| G1-g | 11/30 に +7.3%: Morgan Stanley「Fresh Money Buy List」、Musk 氏発言、SpaceX と月 $920M、Search「personal knowledge agent」 | 一致(記事時点は "up more than 5%"、終値ベースは price_data で +7.35%)。Search の計画は Business Insider 報道 | 確認(二次のみ) | https://finance.yahoo.com/technology/article/google-stock-jumps-amid-plan-to-make-search-a-personal-knowledge-agent-171646969.html (2026-11-30) |
| Z1 | Amazon Q3 2026: 売上 $201.9B(+12%)、営業利益 $28.1B、純利益 $20.7B、EPS $1.89(前年 $1.95)、AWS $46.0B(+39.3%)/ 営業利益 $17.8B、TTM 営業 CF $168.3B、TTM FCF −$42.4B、設備取得 Q3 $77.3B / TTM $215.2B、2026 年設備投資 約 $220B、Q4 見通し | 一致。"We continue to expect 2026 cash capital expenditures to be approximately $220 billion."。AWS の伸びはリリース表記では「39%」(+39.3% は丸め前の値とみられ、リリース本文では未確認)。現金 $55.8B + 有価証券 $58.4B、長期債務 $173.1B(2025 年末 $65.6B)、希薄化後加重平均 10,929M 株 | 確認 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx (2026-10-29) |
| Z1-a | 10-Q: 約定未認識 約 $578B(6.1 年)、10,813,138,306 株(10/21)、Anthropic 転換社債 $8.0B、Series G $5.0B、Series H $5.0B(融資枠 $20.0B→残 $15.0B)、優先株簿価 $14.8B→$92.5B、社債公正価値 $45.8B→$146.2B(OCI 未実現益 $39.5B→$140.3B)、評価増 1–9 月 $62.8B、振替益 $4.5B、Q3 評価増 $39M、上限 12%、OpenAI Series C 計 $50.0B | すべて一致。"From Q3 2023 to Q4 2025, we invested $8.0 billion in convertible notes from Anthropic"、"12% ownership cap, which may be waived at our election"、"were approximately $14.8 billion and $92.5 billion"、"was $39.5 billion and $140.3 billion"。税費用 $15.2B は読めた範囲(冒頭 10 万字+末尾)に無く未確認 | 確認(税 $15.2B は検証不能) | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm (2026-10-30 提出) |
| Z1-b | 説明会: "Backlog is $578 billion"、現金設備投資 Q3 $75.9B、2027 年 "meaningfully more"、AWS 2027・2028 年 +40% 超、自社チップ(節約 $2B 超、旧世代 Trainium 高値、外販 2027 年後半、Bedrock の大半が Trainium)、neocloud 3,500bp | 一致。"we believe that AWS can grow north of 40% in each of 2027 and in 2028"、"Customers using our custom silicon saved more than $2 billion in Q3 alone"、"We intend to do so late in 2027" | 確認(二次のみ) | https://stockanalysis.com/stocks/amzn/transcripts/720308-q3-2026/ (2026-10-29) |
| Z1-c | AMZN 11/13 $266.66、予想 PER 27.0x。12/4: PE 20.57、Forward PE 25.73、EPS(ttm)$12.37、10.81B 株、$2.75T。FY2026 EPS $9.60(高 $14.18 / 安 $7.95)、FY2027 $10.93 | 一致。売上予想 FY2026 $829.23B / FY2027 $960.55B、FY2025 EPS $7.17 | 確認(二次のみ) | https://stockanalysis.com/stocks/amzn/statistics/ 、https://stockanalysis.com/stocks/amzn/forecast/ (取得 2026-12-06) |
| Z1-d | Anthropic 持分: Class N 1,920,511,218 株(14.6%)+ 残存社債から 1,563,617,444 株、全転換で 23.8%(出典に Motley Fool を併記) | Motley Fool は "1.9 billion Class N shares"、"14.7% and 13.7%"、"approximately 23.8%"、"about 1.6 billion more shares"。**14.6% は同記事に無い**(並行メモでは検索要約のみ)。当方再計算では 14.5%(オプション行使前 13,203.6M 株)/ 14.4%(行使後 13,350.6M 株)。正確な株数は SEC FWP を開けず並行メモ経由 | 修正が必要(比率と出典) | https://www.fool.com/investing/2026/11/18/amazon-and-alphabet-will-own-28-percent-of-anthropic-after-ipo/ (2026-11-18、二次) |
| Z1-e | 12/1 条件決定・12/4 発行: 0.75% 転換社債(2030 年満期)$13.0B、手取り 約 $12.96B、キャップ $524.96、追加 $2.0B(メモでは【検】) | 8-K とプレスリリースの本文で確認。"completed its previously announced private unregistered offering"、"$13,000,000,000 aggregate principal amount of its 0.75% convertible senior notes due 2030"、"approximately $12.960 billion"。満期 2030-01-15、転換比率 2.9306 株 / $1,000(転換価格 約 $341.23、12/1 終値 $262.48 に約 30% 上乗せ)、キャップドコール費用 約 $1,385M、受託者 Computershare。Amazon の転換社債は異例だが、SEC 提出書類で事実と確認 | 確認 | https://www.sec.gov/Archives/edgar/data/0001018724/000110465926134848/tm2631152d1_8k.htm (2026-12-04 提出、報告日 12/1)、https://press.aboutamazon.com/2026/12/amazon-com-inc-announces-pricing-of-13-billion-0-75-convertible-senior-notes (2026-12-01) |
| Z1-f | Q2 2026 の税引前営業外収益 $53.4B、EPS $5.75、Q3 −$1.21B | 一致("$53.4 billion of pretax other income, mostly from Anthropic") | 確認(二次のみ) | https://247wallst.com/investing/2026/11/30/anthropics-insider-unlock-puts-amazons-and-alphabets-paper-gains-on-the-line/ (2026-11-30) |
| Z1-g | re:Invent: Trainium3SR、Trainium4 "already exceeding its performance goals ahead of a 2027 launch"、Graviton5 6 種、Ergo(400 トークン/秒超、Trainium3)、OpenAI 提携拡大、値下げ発表なし | 一致(ページ更新日 2026-12-03)。明示的な値下げは無く、近いのは AWS Context の無料化と S3 Metadata の課金項目削除 | 確認 | https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates (2026-12-03 更新) |
| X1 | 4 銘柄の時価総額・PER・コンセンサス・分割・一時要因 | 表の数字は再計算と一致(第 3 節)。分割歴(VRT なし、ETN 2011-03-01、GOOGL 2022-07-18、AMZN 2022-06-06)一致。Alphabet 1–9 月の営業利益 $121,042M は一次で確認 | 確認(倍率・予想は二次) | 上記各行 |
| X2 | 設備投資: Amazon 約 $220B、Alphabet $195–205B、Microsoft 約 $170B(暦年、約 $175B から引き下げ)、Meta $135–145B、合計 約 $720–740B。2027 年は金額未公表 | 4 社とも会社資料で確認(メモでは Microsoft・Meta は【検】)。Microsoft: "for the calendar year, spend should be approximately $170 billion due to the 3P capacity delays"、Q1 FY27 設備投資 $45.2B(ファイナンスリース $7.4B 含む)、Q2 は "over $50 billion"。従前の約 $175B は報道(検索要約)のみ。Meta: "in the range of $135-145 billion, narrowed from our prior outlook of $130-145 billion"、2027 年は "continue investing aggressively"。**定義は 4 社で異なる**(Amazon は現金ベース、Microsoft はファイナンスリース込み、Meta はファイナンスリース元本返済込み)。Alphabet の資金調達は社債だけでなく ATM 増資と優先株を含む(G1 行) | 修正が必要(Alphabet の資金調達を補う) | https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1 (2026-10-28)、https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx (2026-10-21) |
| X3 | 11/14〜12/6 の動きと株価変動の理由(11/4–5 は中間選挙後の規制懸念、11/20 は AI 株全面安、11/23 は Huang 氏復帰) | Trefis: 11/20 に VRT −10.1%(S&P 500 は −3.7%)、"There was no earnings report or filing from the company around the move"、同業 17 社が下落(中央値 −5.8%、Bloom Energy −15.3%)、11/19 Solenis 提携、11/23 "Nvidia's board reinstated Jensen Huang as CEO"。TIKR: 11/5 の約 14% 下落は民主党の中間選挙勝利でデータセンター建設が鈍るとの懸念。4 社の 8-K は VRT 11/13、ETN 11/3、GOOGL 11/5・11/24、AMZN 12/4 が最新で、業績見通しの変更を示す提出はない | 確認(二次のみ)(8-K の有無は一次で確認) | https://www.trefis.com/stock/vrt/articles/627712/what-is-behind-the-fall-in-vertiv-stock/2026-11-23 (2026-11-23)、TIKR 同上 |

再確認していない項目(第1次メモの記載のまま、二次・未再確認): Evercore ISI・JPMorgan・Erste・Argus の目標株価変更、Waymo の株式買付協議、YouTube の広告販売開放、Amazon の人員削減、12/4 のトランプ氏発言(Motley Fool)、TIKR 11/29 記事(「最大約 3.03 億株」「10% の変動で約 $15B」)、2027 年設備投資の市場予想 $934.5B、機器納期・生産者物価、Meta の TPU 契約報道、FourWeekMBA(税費用 $15.2B)、UtilityInnovation の GuruFocus 記事(ただし買収額 $1.45B+最大 $1.15B は Vertiv 10-Q で確認)。

## 2. 必要な訂正(根拠つき)

1. **Alphabet の資金調達(G1・X2・X3、重要度: 中)** — メモは「自社株買いゼロ」「年内に複数回起債」とするが、Alphabet は増資もしている。Q3 リリース: "we issued 12 million shares of Class A stock for net proceeds of $4.3 billion and 24 million shares of Class C stock for net proceeds of $8.1 billion … $27.6 billion remained available for future issuance under the ATM Program"。CF 計算書(1–9 月): 普通株発行 $42,870M、強制転換型優先株 $19,063M、起債 $85,222M、自社株買い 0(前年同期 $39,810M)。発行済普通株は 9 か月で 12,088M → 12,294M(+1.7%)。訂正文: 「Alphabet は 2026 年 1–9 月に自社株買いを停止し、ATM で普通株 $42.9B、6.25% 強制転換型優先株 $19.1B、社債等 $85.2B を調達した」。確度: 高(PDF 本文を直接確認、2 回読み直し)。
2. **Anthropic 持株比率の出典(G1・Z1、重要度: 低〜中)** — メモは Amazon 14.6%・Alphabet 13.4% を「最終目論見書ベース」とし Motley Fool を併記するが、同記事(11/18)の数字は "14.7% and 13.7%"(公開価格決定前)。14.6% / 13.4% は並行メモでも検索要約のみ。当方の再計算は Amazon 14.5% / Alphabet 13.4%(オプション行使前 13,203.6M 株)、14.4% / 13.3%(行使後 13,350.6M 株)。訂正文: 「Amazon 約 14.4〜14.7%、Alphabet 約 13.3〜13.7%(無議決権 Class N。基準株数により幅)」。確度: 中(株数は並行メモ経由、SEC 原文は未到達)。
3. **Vertiv の「12〜18 か月」(V1、重要度: 低)** — 「受注から納入まで 12〜18 か月」ではなく、受注残のカバー期間に関する質問への回答 "We're talking about that 12, 18 months"。訂正文: 「受注の先行期間は 12〜18 か月程度(CEO 発言。納期とは明言していない)」。確度: 中(書き起こしを 2 回確認、要約モデル経由)。
4. **AWS の成長率(Z1、重要度: 低)** — リリース表記は「+39%」。「+39.3%」はリリース本文で確認できない。$46.0B ÷ $33.0B は +39.4%(丸め値)。「+39%」と書くのが安全。確度: 高。
5. **出典の格上げ(訂正ではなく改善)** — Vertiv 増配、Amazon 転換社債、Alphabet C$6B 社債、Microsoft・Meta の設備投資は本文を開いて確認したので【検】→【開・一次】。
6. **stockanalysis の更新日** — メモは「更新日 12/5」、当方取得時の表示は "Last updated: Dec 6, 2026"。数値は同一。

反証に至った記載はなし。判定(正確 / 一部誤り / 分析材料)を変える必要もない。

## 3. 派生数値の再計算(Python、2026-12-06 実行)

| 項目 | メモ | 再計算 | 差 |
|---|---|---|---|
| 11/13→12/4 騰落 VRT / ETN / GOOGL / AMZN | −5.2% / −2.9% / −3.5% / −4.6% | −5.21% / −2.89% / −3.51% / −4.55% | 一致 |
| 時価総額 11/13(終値 × 株数) | $77.8B / $137.1B / $3.64T / $2.88T | $77.81B(385.06M 株)/ $137.13B(388.50M)/ $3,636.2B(12,294M)/ $2,883.4B(10,813.1M) | 一致 |
| 時価総額 12/4 | $73.75B / $133.17B / $3.51T / $2.75T | $73.75B / $133.17B / $3,508.6B / $2,752.2B | 一致 |
| GAAP 実績 PER 11/13 → 12/4 | VRT 37.8→35.8、ETN 35.3→34.2、GOOGL 15.5→14.9、AMZN 21.6→20.6 | 37.77→35.80、35.26→34.24、15.47→14.93、21.56→20.58 | 一致 |
| FY2026 予想 PER 11/13 | 28.1 / 25.6 / 23.0 / 27.8 | 28.10 / 25.63 / 22.98 / 27.78 | 一致 |
| FY2027 予想 PER 11/13 | 20.4 / 21.4 / 19.2 / 24.4 | 20.39 / 21.41 / 19.19 / 24.40 | 一致 |
| 逆算 EPS(終値 ÷ Forward PE)11/13 / 12/4 | VRT 9.29 / 9.29、ETN 16.05 / 16.03、GOOGL 13.79 / 13.75、AMZN 9.89 / 9.89 | 同じ | 一致 |
| 実績 PER ÷ 予想 PER − 1 | VRT +74%、ETN +60%、GOOGL −28%、AMZN −20% | +73.7%、+60.4%、−27.9%、−20.1% | 一致 |
| FY2027 ÷ FY2026 − 1 | VRT +38%、ETN +20% | +37.8%、+19.8%(GOOGL +19.7%、AMZN +13.9%) | 一致 |
| VRT 調整後実績 EPS と成長 | 約 $6.26、+48% | 1.36 + (7.15 − 2.25) = 6.26、9.29 ÷ 6.26 − 1 = +48.4%、202.07 ÷ 6.26 = 32.3x | 一致(見通し中間値を使う推定) |
| ETN 調整後実績 EPS と成長 | 約 $13.0、+24% | 16.05 ÷ 13.0 − 1 = +23.5%、352.97 ÷ 13.0 = 27.2x。$13.0 は Q4 2025 の実績値が未確認のため推定のまま | 一致(推定) |
| ETN Q3 の GAAP と調整後の差 | $0.91 | 3.68 − 2.77 = 0.91 = 0.30 + 0.62 − 0.01 | 一致 |
| Alphabet 評価益の EPS 換算 | 約 $8.0、本業 EPS 約 $11、約 27 倍 | 127.3 × (6.26 ÷ 99.0) = 8.05、19.12 − 8.05 = 11.07、295.77 ÷ 11.07 = 26.7x | 一致(Q4 2025 の評価損益は未調整) |
| Alphabet TTM EPS | $19.12〜19.15 | 10.81 − 7.99 + 16.33 = 19.15 | 一致 |
| Alphabet Q4 設備投資の逆算 | $63–73B | 195 − 131.953 = 63.0、205 − 131.953 = 73.0 | 一致 |
| Amazon 一時要因 | $67.3B − 税 $15.2B = 約 $52B、約 $4.8 / 株、本業 EPS 約 $7.6、約 35 倍 | 52.1 ÷ 10,929M 株 = $4.77、12.37 − 4.77 = 7.60、266.66 ÷ 7.60 = 35.1x | 一致(税 $15.2B は二次、Q4 2025 分は未調整) |
| Anthropic 株の評価(Alphabet) | 約 17.75 億株、$83 で約 $147B、$126 で約 $224B | 1,654,463,134 + 10B ÷ 83 = 1,774,945,062 株、$147.3B、$223.6B | 一致 |
| Anthropic 株の評価(Amazon) | 株 $159B / $242B、社債転換分 $130B / $197B | $159.4B / $242.0B、$129.8B / $197.0B | 一致 |
| Amazon の Anthropic 簿価合計(9/30) | $238.7B | 92.5 + 146.2 = 238.7 | 一致 |
| 4 社の 2026 年設備投資合計 | 約 $720–740B | 220 + 195 + 170 + 135 = 720、220 + 205 + 170 + 145 = 740 | 一致 |
| Amazon 転換社債 | キャップ $524.96 = $262.48 × 2 | 262.48 × 2 = 524.96、262.48 × 1.3 = 341.22、1,000 ÷ 2.9306 = 341.23 | 一致 |
| GOOGL 11/30 | +7.3% | 295.16 ÷ 274.96 − 1 = +7.35% | 一致 |

1% を超える不一致はなし。当方が追加で計算した値: Amazon 転換社債の転換株数は $13.0B ÷ $341.23 = 約 38.1M 株(発行済の 0.35%、追加枠込みで約 44.0M 株)。Vertiv の純現金は 3,512.9 + 198.8 − 2,928.5 = $783.2M(リース負債を含まない)。Amazon の 9/30 簿価から見た 1 株あたり換算は、優先株 $92.5B ÷ 19.2 億株 = $48、社債 $146.2B ÷ 15.6 億株 = $94 と不揃いで、上場時に社債の一部が株式に転換された可能性がある(未解決。Q4 の損益影響は算定不能)。

## 4. 解消できた未確認事項

1. Amazon の転換社債: 8-K(12/4 提出)とプレスリリース(12/1)で確認。$13.0B、0.75%、満期 2030-01-15、転換価格 約 $341.23、キャップ $524.96、追加枠 $2.0B、手取り 約 $12.96B、非登録の私募。
2. Alphabet の 11/24 社債: 8-K で C$6B・4 トランシェを確認。
3. 設備投資見通し: Microsoft(暦年 2026 約 $170B、会社サイトの説明会記録)と Meta($135–145B、会社リリース)を一次で確認。2027 年の金額は 4 社とも未公表(Alphabet "increase significantly"、Amazon "meaningfully more"、Meta "continue investing aggressively"、Microsoft は下期に加速と述べるのみ)。
4. Amazon の Anthropic 会計: 10-Q で投資額・簿価・評価増・OCI を確認。
5. Vertiv: Q3 の受注残・book-to-bill は非開示(リリース・説明会・10-Q の読めた範囲)。増配は 8-K 本文で確認。10-Q 表紙の株数 385,060,421(10/26)。
6. Eaton: データセンター受注 +101%(12 か月)、売上 +65%、Electrical 受注残 $20B 超を書き起こしで確認。
7. FCF: Alphabet Q3 −$9,065M / TTM +$19,747M、Amazon TTM −$42.4B を各リリースで確認。
8. Alphabet の資金調達の全体像(ATM、優先株、社債)を新たに確認。

## 5. なお不明な点

- Anthropic の持株数・比率の SEC 原文(424B4 は容量超過、FWP は持株表に到達できず)。Alphabet は 10-Q で Anthropic の簿価を単独開示していない。
- Amazon の上場前優先株・社債と上場後 Class N 株数の対応、Q4 に計上される評価損益の額。
- Amazon の Anthropic 関連税費用 $15.2B(10-Q の読めない部分)。
- Alphabet の 1–9 月の株式評価益の内訳(Q1 +$36.9B は検索要約のみ)、開始前リース $152B、11/5 の €6B 社債と「年 6 回目」。
- Alphabet の強制転換型優先株の転換条件(転換日、転換比率)と、10 月以降の ATM 発行額。
- Microsoft の従前見通し(約 $175B)は報道のみ。
- Vertiv の Q3 末受注残(会社は非開示方針)。Eaton の全社受注残の金額、データセンターの売上構成比。
- 11/13 時点のコンセンサス(年度別 EPS)の記録。stockanalysis の Forward PE の定義文。
- S&P 500 の 11/13→12/4 騰落(price_data.md に指数が無く、並行メモの値)。
- アナリストの目標株価変更の日付(Baird 以外)。
