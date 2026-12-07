# Anthropic(ANT)/ OpenAI ファクトシート(訂正反映済み・統合版)

作成 2026-12-06(日)。直近の米国市場終値は 12-04(金)。対象は 2026-11-14 付 ChatGPT 対話の主張(基準日 11/13)。第1次メモ anthropic_openai.md と第二検証 verification_anthropic_openai.md を統合し、食い違う点は出典を再読した検証側を採用した。株価終値は price_data.md(Yahoo Finance chart API、取得 12-06、二次データ)。派生値は本セッションで Python により再計算した。

読み方
- 一次 = SEC 提出書類・取引所・証券会社公式。二次 = 報道・分析サイト・データ集約サイト。【検索のみ】= 本文未開封(見出し・要約だけ)で、引用するなら再確認が要る。
- 424B4(最終目論見書)本体は容量超過で誰も開けていない。最終条件ベースの株数・株主比率・相手先別契約額はすべて二次情報。日本向け目論見書英訳 FWP は仮条件中間 $74 前提の数字である。
- OpenAI に一次情報はない。全項目が報道ベース(WSJ・FT・Bloomberg の原記事は未開封、転電で確認)。

出典キー(本文の [ ] はここを指す。日付は資料日付)
- [FWP] https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm (Anthropic FWP(日本向け目論見書の英訳)、2026-11-17 付、一次)
- [PR] https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm (Anthropic 価格決定 FWP、2026-11-18 付・11-19 提出、一次)
- [8K] https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm (Anthropic Form 8-K、2026-11-25 提出、一次)
- [MEF] https://www.sec.gov/Archives/edgar/data/2130357/000162828026074904/anthropic-sx1mef.htm (Anthropic Form S-1MEF(増額登録)、2026-11-18、一次)
- [EDGAR] https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0002130357&type=&dateb=&owner=include&count=40 (SEC EDGAR Anthropic の提出書類一覧、閲覧 2026-12-06、一次)
- [SBI] https://search.sbisec.co.jp/v2/popwin/info/home/irpress/home_prestory261112_010830.pdf (SBI証券 プレスリリース、2026-11-12、一次)
- [RAK] https://www.rakuten-sec.co.jp/web/info/info20261102-02.html (楽天証券 お知らせ、2026-11-19 更新、一次)
- [NDX] https://finance.yahoo.com/markets/stocks/articles/anthropic-pbc-join-nasdaq-100-010000958.html (Nasdaq 発表、2026-12-03、一次)
- [SECAPI] https://sec-api.io/insights/anthropic-ant-ipo-83-00-a-share-81-3bn-offering-and-first-trading-days-sec-filing-analysis (sec-api.io の 424B4 分析、2026-11-19、二次)
- [SECAPI0] https://sec-api.io/insights/anthropic-ant-s-1-and-s-1-a-ipo-filings-analysis-q3-2026-revenue-17-0bn-and-895bn-compute-commitments (sec-api.io の S-1/A 第1号の分析、2026-11-05、二次)
- [UNITE] https://www.unite.ai/anthropic-details-long-term-compute-commitments-in-amended-ipo-filing/ (2026-11-02、二次)
- [FORT-OWN] https://finance.yahoo.com/technology/ai/articles/amazon-google-own-nearly-30-164417303.html (Fortune、2026-11-19、二次)
- [FORT] https://fortune.com/2026/11/19/anthropic-ipo-first-day-trading-nasdaq-record-valuation/ (2026-11-19、二次)
- [BNN] https://www.bnnbloomberg.ca/business/company-news/2026/11/19/anthropic-set-to-begin-trading-as-a-us15-trillion-company-in-the-biggest-ipo-on-record/ (2026-11-19、二次)
- [TIP] https://finance.yahoo.com/markets/stocks/articles/anthropic-stock-ant-back-above-211900077.html (TipRanks、2026-11-30、二次)
- [CHIP] https://chipdispatch.com/articles/ives-starts-anthropic-at-outperform-120-target-as-revenue-run-rate-hits-81-billi (2026-12-01、二次)
- [CNBC3] https://www.cnbc.com/2026/12/03/anthropic-will-join-the-nasdaq-100-on-dec-21.html (2026-12-03、二次)
- [CNBC4] https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html (2026-12-04、二次)
- [SA] https://stockanalysis.com/stocks/ant/statistics/ https://stockanalysis.com/stocks/ant/forecast/ https://stockanalysis.com/stocks/ant/history/ https://stockanalysis.com/stocks/ant/financials/ (stockanalysis.com Anthropic の各ページ、閲覧 2026-12-06、データ元は S&P Global Market Intelligence、二次)
- [STW] https://stocktwits.com/news-articles/markets/equity/anthropic-retracts-reported-70-80-ipo-price-range-says-pricing-update-is-coming-listing-expected-next-week/cNGud3sR970 (2026-11-09、二次)
- [STAR] https://www.thestar.com.my/tech/tech-news/2026/11/11/openai-posts-steep-losses-even-as-quarterly-revenue-rises-to-10-billion-wsj-reports (The Star(Reuters の転電)、掲載 2026-11-11、Reuters 11/10 配信、二次)
- [AIW] https://aiweekly.co/alerts/wsj-openai-q3-operating-loss-jumps-to-109b-as-adjusted-margin-narrows-to-109 (2026-11-11、二次)
- [DEAL] https://dealroom.co/news/172395-openai-raises-15b-at-a-1-25t-valuation-half-its-original-target-as-it-br/ (Dealroom(CNBC の転電)、2026-11-12、二次)
- [KNOW] https://www.knowflowhub.com/en/content/news/2026-11-14/openai-15-billion-round-1-25-trillion-pre-money-2026-11-13 (2026-11-14、二次)
- [BGOV] https://news.bgov.com/private-equity/openai-funding-goal-cut-by-10-billion-as-ai-stocks-dip-ft-says (Bloomberg News、2026-10-31 5:09 UTC、二次)
- [COIN] https://www.coindesk.com/markets/2026/12/01/openai-struggles-to-close-usd20-billion-round-after-cutting-valuation (CoinDesk(FT の転電)、2026-12-01、二次)
- [BIGGO] https://finance.biggo.com/news/70f627a7-044f-40cb-a8ed-3c30d301635a (BigGo Finance(FT の転電)、2026-12-01、二次)
- [TC4] https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/ (2026-12-04、二次)
- [TC10] https://techcrunch.com/2026/10/28/microsoft-recorded-10-billion-in-revenue-from-openai/ (2026-10-28、二次、出所は Microsoft の四半期報告書)

## 1. 最終判定表

判定は 2026-11-13 時点の主張に対するもの。第1次メモから判定ラベルの変更はない(変更は事実欄と「その後」欄)。

| ID | PDFの主張(要約) | 最終判定 | 正しい事実(定義つき) | その後の変化(〜12-06) | 出典URL(資料日付) | 一次・二次 | 確度 |
|---|---|---|---|---|---|---|---|
| AN1 | Anthropic は 11/19 に「ANT」で上場予定、仮条件 $70–78 | 正確 | 仮条件 $70.00–78.00、825,000,000 株(新株 801,351,354 + 売出 23,648,646)+追加オプション最大 123,750,000 株、Nasdaq Global Select Market「ANT」、同時私募 Class N 約 $26.0B。11/9 に銀行宛メールで出た「$70–80・867M 株」は撤回済みで、正式な仮条件の改定はない。募集株数と追加オプションの合計は 948,750,000 株(825,000,000 株+123,750,000 株)。登録料表は確認できておらず、一部の資料にある登録株数「935,929,488 株」はこの内訳と合わないため採用していない | 11/18 に仮条件上限超の $83.00 で決定、基本 980,000,000 株に増額。11/19 取引開始、11/20 決済。オプション 147,000,000 株は全量行使 | [FWP] https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm (2026-11-17)/ [PR] https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm (2026-11-18) | 一次 | 高 |
| AN2 | SBI証券・楽天証券が申込(抽選)を受付 | 正確 | SBI証券 11/11〜11/18 10:59、米ドル決済のみ、抽選、結果 11/19。楽天証券 11/12〜11/19 2:00、円貨・外貨決済、抽選。ほかに みずほ証券(国内主幹事)、三菱UFJモルガン・スタンレー証券。日本向け 38,461,539〜50,000,000 株(US$3.0〜3.5B)、日本では「取扱い」で引受けなし | 公開価格 $83。当選倍率・配分結果の公式公表は見つからない | [SBI] https://search.sbisec.co.jp/v2/popwin/info/home/irpress/home_prestory261112_010830.pdf (2026-11-12)/ [RAK] https://www.rakuten-sec.co.jp/web/info/info20261102-02.html (2026-11-19 更新)/ [FWP] | 一次 | 高 |
| AN3 | 想定時価総額 最大約 $1.4 兆、年換算売上 約 $81B(2026年10月)、PSR 約 17 倍 | 概ね正確 | Run-Rate Revenue 約 $81B(2026-10-31 時点、営業指標で GAAP 売上ではない)は目論見書の数字。$1.4 兆は $78 × 完全希薄化株数(当方推計 約 17.58B 株 = $1,371B)で、発行済ベースなら 約 $1,019B・12.6 倍。17 倍(16.9 倍)は「完全希薄化 ÷ ランレート」で、直近12か月 GAAP 売上 $35.3B に対しては 約 39 倍。完全希薄化株数は会社公表値ではなく推計 | $83: 発行済 $1,109B / 完全希薄化 約 $1,482B。12/4 終値 $126.00: 発行済 $1,684B / 完全希薄化 約 $2,250B、ランレート $81B の 20.8 倍 / 27.8 倍 | [FWP](2026-11-17)/ [SECAPI] https://sec-api.io/insights/anthropic-ant-ipo-83-00-a-share-81-3bn-offering-and-first-trading-days-sec-filing-analysis (2026-11-19) | 一次+二次(株数)+当方計算 | 中(ランレートは高) |
| AN4 | 2026年1–9月 売上 $33.2B・営業損失 約 $1.3B、前年同期売上 約 $2.5B、直近四半期売上 約 $17.0B | 正確 | すべて GAAP。9M 2026 売上 $33,242M、営業損失 $1,260M、9M 2025 売上 $2,545M、Q3 2026 売上 $17.0B(営業損失 $567M)。純損失 9M 2026 $104,039M(うち転換社債等の公正価値変動 $94,324M)、営業CF +$6,569M | 上場後の決算開示なし(10-Q・決算 8-K なし)。初回決算は 2027 年 2 月下旬〜3 月上旬の見込み(TipRanks) | [FWP](2026-11-17)/ [EDGAR](閲覧 2026-12-06) | 一次 | 高 |
| AN5 | (分析材料)売上構成・集中度・計算資源契約・株式構造・ロックアップ | 分析材料 | 従量課金 79% / サブスク 21%、CSP 経由 44%、上位5顧客 約25%、コミットメント総額 約 $900.9B(相手先別の最低支払額は目論見書本体に記載ありと二次情報)、Class F 1 株で議決権 50.1%、Amazon 14.6%(全転換時 23.6%)・Google 13.4%(無議決権 Class N) | — | [FWP](2026-11-17)/ [8K](2026-11-25)/ [FORT-OWN](2026-11-19)/ [SECAPI](2026-11-19) | 一次+二次 | 高(一次分)・中(二次分) |
| AN6 | (分析材料)上場後の事実 | 分析材料 | $83 決定(11/18)、初日 始値 $111.50・高値 $115.10・安値 $92.72・終値 $97.17、総調達 約 $119.5B、終値安値 $81.91(11/24)、日中安値 $73.85(11/25)、12/4 終値 $126.00、Nasdaq-100 採用(12/21 取引開始前に発効) | — | [8K](2026-11-25)/ [NDX](2026-12-03)/ [SA](閲覧 2026-12-06)/ price_data.md | 一次+二次 | 高 |
| O1 | OpenAI 2026年7–9月 売上 約 $10.0B、調整後営業損失 約 $10.9B(報道ベース) | 正確(報道ベース) | WSJ が 2026-11-10(火)に投資家向け資料に基づき報道。売上 約 $10B(前四半期比 約 +50%)、営業損失 $10.9B(Q2 $10.1B)、調整後営業利益率 −109%(Q2 −150%)。未監査・会社未確認。Reuters は損失額に adjusted を付けていない。「株式報酬 $2.6B 除外」は【検索のみ】 | FT(12/1): 株式報酬込みの直近四半期営業損失 約 $13.5B | [STAR] https://www.thestar.com.my/tech/tech-news/2026/11/11/openai-posts-steep-losses-even-as-quarterly-revenue-rises-to-10-billion-wsj-reports (2026-11-11)/ [COIN](2026-12-01) | 二次 | 中 |
| O2 | OpenAI は IPO を 2026 年から延期し 2027 年目標、EV 約 $1.25 兆、年換算売上 約 $50B(9月)、約 25 倍 | 概ね正確 | $1.25 兆は EV ではなく進行中の資金調達ラウンドの評価額(pre-money との報道があるが未確定)。11/12 CNBC: $15B を調達、未クローズ。調達目標の $30B・$1.4 兆 → 約 $20B・$1.25 兆への引下げは 10/31 に報道済みで 11/13 時点で既知。年換算売上 約 $50B(9 月末)。IPO は 2027 年見込み(2026 年 6 月に非公開申請)。25 倍 = 1.25 兆 ÷ 50B | FT(12/1): ラウンドは未クローズで応募期限延長、IPO は 2027 年上期。WSJ(12/3): 11 月末の年換算売上も 約 $50B で横ばい、社内 Q4 目標を 20% 近く下回る | [DEAL] https://dealroom.co/news/172395-openai-raises-15b-at-a-1-25t-valuation-half-its-original-target-as-it-br/ (2026-11-12)/ [BGOV] https://news.bgov.com/private-equity/openai-funding-goal-cut-by-10-billion-as-ai-stocks-dip-ft-says (2026-10-31)/ [CNBC4](2026-12-04) | 二次 | 中 |
| O3 | (分析材料)OpenAI の計算資源契約・Microsoft 条件・価格低下・価値の帰属先 | 分析材料 | Microsoft の OpenAI 持分 約 27% → 約 25% → 24%(2026 年 9 月)、OpenAI からの収益 $10B/四半期(Microsoft 売上 $92.3B の 10.8%)、Azure 追加購入 $250B。コミットメント総額は $600B〜$1.4 兆と報道に幅【検索のみ】 | — | [TC10] https://techcrunch.com/2026/10/28/microsoft-recorded-10-billion-in-revenue-from-openai/ (2026-10-28) | 二次 | 中(総額は低) |
| O4 | (分析材料)11/14〜12/6 の OpenAI の動き | 分析材料 | 11/17 GPT-6.2 Astra / Sol 発売、12/1 FT(ラウンド未クローズ・期限延長・IPO 2027 年上期)、12/3 WSJ(年換算売上 約 $50B で横ばい、手元資金 $130B 超)、12/4 AI 関連株急落。調達額の縮小自体は期間前(10/31)の報道 | — | [TC4] https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/ (2026-12-04)/ [BIGGO](2026-12-01)/ [CNBC4](2026-12-04) | 二次 | 中 |

## 2. レポートで引用する主要数値

Anthropic: IPO 条件と調達額
- 最終条件: 公開価格 $83.00、引受価格 $82.43878(手数料 $0.56122/株、オプション株は手数料なし)。基本 980,000,000 株(新株 956,351,354 + 売出 23,648,646)、オプション 147,000,000 株(全量新株、全量行使)、合計 1,127,000,000 株(会社 1,103,351,354 株)。同時私募 Class N 313,253,007 株(約 $26.0B、IPO 価格。買い手は Google、NVIDIA、AMD、Broadcom、Micron、Microsoft、TSMC Partners)。[PR][8K][FWP]
- 総額 約 $119.5B(手数料控除前)= 1,127,000,000 × $83 + $26.0B = $119.54B。会社分(手取り前)= 1,103,351,354 × $83 + $26.0B = $117.58B、売出株主分 $1.96B(売出人は共同創業者、[SECAPI])。[8K]
- 主幹事 Goldman Sachs、Morgan Stanley。ブックランナー 8 社、コ・マネージャー 12 社。[PR]
- 日本向け枠は基本 980M 株の 3.9〜5.1%(38,461,539〜50,000,000 ÷ 980,000,000)。目論見書の円換算は ¥157.97/US$(2026-10-01)。[FWP]
- 増額の経緯: 825M 株 → 980M 株。S-1MEF で 178,250,000 株を追加登録(948.75M + 178.25M = 1,127.0M)。[MEF] 需要は最大 7 倍、機関投資家の注文は約半分のみ充足、約 20% を個人向け。[FORT]

Anthropic: 業績(GAAP、会計年度は暦年、単位 百万ドル、[FWP] 2026-11-17 付)

| 項目 | 2023 | 2024 | 2025 | 9M 2025 | 9M 2026 |
|---|---:|---:|---:|---:|---:|
| 売上 | 41 | 386 | 4,585 | 2,545 | 33,242 |
| Compute and infrastructure 費用 | 433 | 2,522 | 7,326 | 4,381 | 18,808 |
| 人件費(うち株式報酬) | 95(29) | 454(192) | 1,839(約1,200) | 1,027(591) | 4,863(約3,300) |
| 営業損失 | (551) | (2,980) | (8,060) | (5,224) | (1,260) |
| 調整後営業損益(非GAAP) | (522) | (2,788) | (4,854) | (3,133) | 4,081 |
| 利息収入 | 69 | 106 | 431 | 239 | 2,359 |
| 転換社債・デリバティブ・SAFE の公正価値変動 | (1,045) | (5,434) | (34,308) | (20,107) | (94,324) |
| 純損失 | (1,531) | (8,309) | (41,965) | (25,107) | (104,039) |
| 営業CF | (1,627) | (5,692) | (2,637) | (2,024) | 6,569 |
| 投資CF | (2) | (22) | (3,077) | (2,007) | (36,546) |
| 財務CF | 2,320 | 7,248 | 19,960 | 18,508 | 110,735 |

- Q3 2026: 売上 $17.0B(二次情報では $16,962M [SECAPI0]、前年同期 $1.4B、+1,127%)、GAAP 営業損失 $567M、調整後営業利益 $2.5B(利益率 15%)。Q2 2026: GAAP 営業利益 $974M、調整後 $2.2B(19%)。[FWP]
- 9M 2026 売上成長率 = 33,242 ÷ 2,545 − 1 = +1,206%。四半期売上の導出値: Q4 2025 $2.04B(4,585 − 2,545)、Q1 2026 約 $4.7B(+132%)、Q2 約 $11.5〜11.6B(+144%)、Q3 約 $17.0B(+47%)。[FWP、当方計算]
- 直近 12 か月(2025-10〜2026-09、GAAP): 売上 = 4,585 − 2,545 + 33,242 = $35,282M、営業損失 = −8,060 + 5,224 − 1,260 = −$4,096M、純損失 = −41,965 + 25,107 − 104,039 = −$120,897M、営業CF = −2,637 + 2,024 + 6,569 = +$5,956M。[FWP、当方計算。[SA] の TTM 値と一致]
- 1 株当たり純損失: 9M 2026 $(50.10)[FWP]。TTM $(59.74)、2025 年 $(23.04)[SA]。転換前の普通株ベース。
- その他損益 9M 2026 (10,397)。Bartz 著作権訴訟の和解費用 $1,500M は 2025 年通期と 9M 2025 の両方に計上。寄付マッチング費用 9M 2026 $2.1B。[FWP]
- 「売上原価」「売上総利益」の開示はない。Compute 費用(学習用を含む)÷ 売上 = 2024 年 653%、2025 年 160%、9M 2025 172%、9M 2026 56.6%。[FWP、当方計算] データサイトの粗利は同一サイト内で $7.85B と $29.5B が併存し、引用しない。[SA]

Anthropic: ランレート
- Run-Rate Revenue: "approximately $81 billion as of October 31, 2026, up $10 billion from September 30, 2026"。定義: 測定日までの直近 28 日間の従量課金収入 × 13 と、測定日時点の月額サブスクリプション料金合計 × 12 の和("the sum of (i) our consumption-based fees during the trailing 28-day period ended on the measurement date, multiplied by 13, and (ii) our aggregate monthly subscription fees as of the measurement date, multiplied by 12")。GAAP 売上の代替でも予測でもない。[FWP]
- 上場後の会社による更新はない。GF Securities の Jeff Pu 氏の推計は 11 月ランレート 約 $89.1B、Q4 2026 売上 約 $21.8B【検索のみ】 https://fourweekmba.com/ai-analyst-sees-anthropics-run-rate-near-89b-in-november/ 。

Anthropic: 株価と時価総額(終値は price_data.md)
- 終値: 11/19 97.17 → 11/20 88.91 → 11/23 87.64 → 11/24 81.91 → 11/25 82.79 → 11/27 91.88 → 11/30 106.45 → 12/1 110.76 → 12/2 111.78 → 12/3 121.04 → 12/4 126.00。公開価格割れの終値は 11/24 と 11/25 の 2 日。
- 12/4 終値 $126.00 は公開価格比 +51.8%(126 ÷ 83 − 1)、仮条件上限 $78 比 +61.5%、初日終値比 +29.7%。
- 初日(11/19): 始値 $111.50(+34.3%)、高値 $115.10、安値 $92.72、終値 $97.17(+17.1%)、出来高 約 8.57 億株。[BNN][TIP][SA]
- 日中安値 $73.85(11/25、公開価格比 −11.0%)、11/24 の安値 $75.61、日中高値 $128.27(12/4)。[SA history、閲覧 2026-12-06]
- 時価総額(発行済、全クラス)= 13,366,642,276 株 × 価格。$83 → $1,109.4B、$97.17 → $1,298.8B、$126.00 → $1,684.2B。株数は [SECAPI](424B4 ベース、二次)。
- 時価総額(完全希薄化、当方推計 約 17.856B 株)= $83 → 約 $1,482B、$126.00 → 約 $2,250B。報道は $83 で「約 $1.5 兆」(逆算 約 18.07B 株、当方推計より約 1.2% 多い)。[FORT][CNBC4]
- 仮条件時点(11/13 の主張に対応、825M 株・$26.0B 私募を前提にした当方推計株数): $78 × 13,068.7M 株 = $1,019.4B(発行済)、$78 × 17,581.6M 株 = $1,371.4B(完全希薄化)。÷ ランレート $81B = 12.6 倍 / 16.9 倍。
- 倍率(12/4 終値、発行済 / 完全希薄化): ÷ ランレート $81B = 20.8 倍 / 27.8 倍。÷ 直近 12 か月 GAAP 売上 $35.28B = 47.7 倍 / 63.8 倍。÷ 2026 年度コンセンサス売上 $54.71B = 30.8 倍 / 41.1 倍。÷ 2027 年度 $130.99B = 12.9 倍 / 17.2 倍。
- Nasdaq-100: 12/3 に Fast Entry 規定での採用を発表、発効は 12/21(月)取引開始前、年次入替え結果は 12/11(金)引け後。[NDX] 12/3 は +8.3% の $121.04、連動資産 $800B 超。[CNBC3] JPMorgan 推計の指数連動買い 約 $12.7B は【検索のみ】。
- アナリスト: Yorkville Ives $120、Baird $125、HSBC Hold $90(強気 $173 / 弱気 $37)、CLSA Hold $105(12/1、[CHIP])。18 人集計は Buy、平均目標 $131.09(中央値 $125、$90〜$300)、内訳 Strong Buy 11・Buy 3・Hold 3・Sell 1。[SA forecast] 11/30 時点の TipRanks は買い 10・中立 1、平均 $150.50。[TIP]

OpenAI(すべて報道ベース、未監査)
- Q3 2026(7–9月): 売上 約 $10B(前四半期 約 $6.7B【検索のみ】から 約 +50%)、営業損失 $10.9B、調整後営業利益率 −109%(= −10.9 ÷ 10)。WSJ 2026-11-10。[STAR][AIW][DEAL]
- 株式報酬込みの直近四半期営業損失 約 $13.5B(FT 12/1、[COIN])。10.9 + 2.6 = 13.5 で WSJ と整合するが、$2.6B は【検索のみ】。
- 評価額と調達: 2026 年 3 月に $122B を評価額 $852B で調達(完了済みの最新ラウンド、[DEAL])。9 月の目標は最大 $30B・$1.4 兆 → 10/31 FT: 約 $20B・$1.25 兆に引下げ [BGOV] → 11/6 Bloomberg 見出し「$11B 分を完了」【検索のみ】 https://www.bloomberg.com/news/articles/2026-11-06/openai-completes-11-billion-portion-of-funding-at-1-25-trillion-value → 11/12 CNBC: $15B を調達、正式クローズ前 [DEAL] → 12/1 FT: 最大 $20B、未クローズ、期限延長 [COIN][BIGGO]。
- 年換算売上: 9 月末 約 $50B(以前報じられた約 $68〜70B から下方修正)。[CNBC4] 「OpenAI はクラウド提携先経由の売上を含めず、Anthropic は含める」という定義の違いは、FT の報道を伝える Reuters の転電(US News 掲載、2026-10-08、https://money.usnews.com/investing/news/articles/2026-10-08/openais-annualized-revenue-20-billion-less-than-previously-signaled-ft-reports )の検索結果だけが根拠で、本文は確認できていない(HTTP 503)。CNBC の記事はこの指標を「有効な契約と直近の利用の年換算」と説明するだけで、クラウド提携先には触れていない(2026-12-06 の査読で確認)。11 月末も 約 $50B(WSJ 12/3)。[CNBC4][TC4] 倍率 = $1.25 兆 ÷ $50B = 25.0 倍。
- 見通し: 2026 年売上 $35B、2027 年 $105B(投資家向け、FT 12/1)。[COIN][BIGGO] $1.25 兆 ÷ $35B = 35.7 倍。
- 手元資金 $130B 超(WSJ 12/3、[TC4])。広告の年換算ランレート $3B(CFO、12/3、[TC4])。週間利用者 12 億人・有料 約 1 億人(FT 12/1、[BIGGO])。

## 3. シナリオ分析の起点データ

### ANT(Anthropic, PBC)

| 項目 | 値 | 定義・出典 |
|---|---|---|
| 12/4 終値 | $126.00 | price_data.md |
| 発行済株式数(basic、全クラス) | 13,366,642,276 株(Class A 7,583,103,996 + オプション 147,000,000 = 7,730,103,996、Class N 5,636,538,278、Class T 1、Class F 1) | オプション行使後。424B4 ベースの二次情報 [SECAPI](2026-11-19)。行使前 13,219,642,276 株(この数字が 424B4 本文にあることは EDGAR 全文検索で確認、2026-12-06)。[SA] の Class A 7.73B と一致。確度 中 |
| 同(別表示) | 13.68B 株 | [SA]。上記より 約 313M 株多く、私募株の二重計上の可能性(未確認)。Class N 5,636.5M は私募 313.3M 株を含むとみられる(9/30 プロフォーマ 5,307.3M + 313.3M = 5,620.6M) |
| 完全希薄化株数 | 約 17.86B 株(推計) | 発行済 + オプション 1,774,342,693(加重平均行使価格 $2.91)+ RSU 1,127,993,950 + 9/30 後 RSU 47,041,287 + Amazon 残存転換社債 約 1.54B。[FWP](2026-09-30 時点)+ [FORT-OWN]。会社公表の合計値は見つからない。報道逆算は 約 18.0〜18.1B 株 |
| 時価総額(12/4) | 発行済 13,366,642,276 × $126.00 = $1,684.2B。完全希薄化 約 17.856B × $126.00 = 約 $2,250B | [SA] 表示は $1.72 兆(13.68B 株ベース)。発行済ベースは $1.68〜1.72 兆の幅 |
| ネットキャッシュ(2026-09-30、上場前) | 現金同等物 $95.6B + 短期投資 $36.3B = $131,845M、負債総額(total indebtedness)$6.2B → 差引 約 $125.6B | [FWP]。転換社債(公正価値計上、上場時に大半が株式へ転換)は含めない。[SA] はこれを負債に含め「総負債 $134.99B、ネット −$3.14B」と表示するが、上場前の姿 |
| 同(上場後、推計) | 現金・短期投資 約 $245B、負債 $6.2B 控除後 約 $239B | 131.8 + 956,351,354 × $82.43878(78.8)+ 私募 26.0 + オプション 147M × $83(12.2)− RSU 源泉税 3.8 = 245.1。発行費用と 10 月以降の収支は未反映。参考: $74・基本株数前提の会社プロフォーマ調整後は $212,684M [FWP] |
| 流動性・調達枠 | 流動性 $146.6B(現金 $95.6B、短期投資 $36.3B、信用枠の未使用分 $14.8B)。NPA に基づく調達余力 最大 $77.0B | [FWP](2026-09-30 時点) |
| 株主資本 | 2026-09-30 実績 ($149,873M)、プロフォーマ $23,449M、調整後 $108,089M($74 前提) | [FWP] |
| 直近 12 か月(〜2026-09) | 売上 $35,282M、GAAP 純損失 $120,897M、EPS $(59.74)、営業CF $5,956M | [FWP] から計算、EPS は [SA] |
| 設備投資・FCF(直近 12 か月) | 設備投資 $945M、FCF $5.01B | [SA] のみ(二次)。会社開示では未確認 |
| コンセンサス売上 | 2026 年度 $54.71B(22 人、$50.0〜57.5B)、2027 年度 $130.99B(+139.4%) | [SA forecast](S&P Global、取得 2026-12-06、ページ更新 12-02)。暦年決算 |
| コンセンサス EPS(非GAAP 調整後) | 2026 年度 $0.62($0.22〜1.27)、2027 年度 $0.50 | 同上。GAAP 純損益の 2026 年度予想は −$112.46B |
| 予想 PER(非GAAP、forward) | 126 ÷ 0.62 = 203 倍(2026 年度)、126 ÷ 0.50 = 252 倍(2027 年度) | GAAP の trailing PER は赤字で算出不能。[SA] の統計ページは Forward PE 1,404.97 と別の値を表示(定義不明、不採用) |
| 配当・自社株買い | 配当なし。自社株買いの発表は見当たらない | [SA]、[EDGAR] |
| 株数の推移(希薄化) | 加重平均普通株(純損失 ÷ EPS の逆算、転換前): 2023 年 約 1.08B → 2024 年 約 1.53B → 2025 年 約 1.82B → 9M 2026 約 2.08B。全クラス(優先株・社債転換後のプロフォーマ)は 2026-09-30 11.93B → 上場後 13.37B(+12.0%) | [SA][FWP]。転換前後で母数が違い、3 年の単純比較はできない。[SA] の「前年比 +32.35%」は定義不明 |
| 潜在株式 | 約 4.49B 株(発行済の 33.6%)。RSU の未認識費用 $24.1B(約 2.0 年) | [FWP] |

### OpenAI(非公開。報道の最新値)

| 項目 | 値 | 媒体・日付 |
|---|---|---|
| 評価額 | $1.25 兆(進行中ラウンド、未クローズ。pre-money との記載は [KNOW] のみ)。完了済みは $852B(2026 年 3 月、$122B 調達) | CNBC 11/12 [DEAL]、FT 10/31 [BGOV]、FT 12/1 [COIN] |
| 年換算売上 | 約 $50B(9 月末、11 月末とも) | FT/Reuters 10/8、WSJ 12/3 [CNBC4][TC4] |
| 四半期売上・損失 | Q3 2026 売上 約 $10B、営業損失 $10.9B(株式報酬込み 約 $13.5B) | WSJ 11/10 [STAR]、FT 12/1 [COIN] |
| 手元資金 | $130B 超 | WSJ 12/3 [TC4] |
| 売上見通し | 2026 年 $35B、2027 年 $105B | FT 12/1 [COIN][BIGGO] |
| IPO | 2026 年 6 月に非公開申請、2027 年上期見込み | [CNBC4]、FT 12/1 [BIGGO] |

## 4. 分析材料

競争優位とその限界(Anthropic)
- 成長と採算: 売上は 9M で前年同期の 13 倍、Compute 費用比率は 160% → 56.6% に低下、Q2・Q3 は調整後営業黒字、営業CF 黒字。[FWP]
- 顧客基盤: 直近 12 か月売上 $100K 以上の顧客 11,900 超(2025 年 約 1,500)で売上の 74%、$1M 以上 1,900 超、$10M 以上 約 250、Net Revenue Retention 約 900%。従業員 約 5,300 人。[FWP]
- 限界: 売上の 79% が従量課金でランレートは直近 28 日の外挿。利用規約違反顧客からの売上が 9M 2026 の約 5〜7%。Claude Code や API・アプリ別の売上は非開示。米国売上 71%([SECAPI0])。
- 価格(二次、2026-12-06 に記事本文を確認): Ramp の指数(米国企業が 100 万トークンあたりに払う実効単価)は 3 月のピーク $1.15 から 68 セントへ約 41% 下落。8/1 以降、OpenAI は 38% 下落して 48 セント(廉価モデル GPT-5.6 Luna は 80% 値下げ)、Anthropic は 22% 下落して 90 セントで、6 月以降は 90 セント付近が下限になっている。Anthropic も 8 月に値下げを発表(Fortune 2026-09-09 https://fortune.com/2026/09/09/ai-compute-tokens-cheaper-boom/ )。第1次メモの「ピーク比 −48%、Anthropic は横ばい」は検索要約の読み違いで、48 は OpenAI の単価(セント)である。

顧客・仕入先の集中
- 顧客: 10% 超の単一顧客なし、上位 5 顧客で約 25%(Q3 は上位 5 以外が約 79%)。CSP マーケットプレイス経由が売上の 44%、売掛金の 52%。政府向けは 2% 未満。[FWP]
- 仕入先: 計算基盤の大部分を Amazon、Google、Microsoft に依存。購入契約・リース総額 約 $900.9B(うち 約 $451.6B が 2030 年末まで、約 $70.7B が 12 か月以内、残りは 2031〜2045 年)。ランレートの 11.1 倍、12 か月以内分は Q3 年率売上($17.0B × 4 = $68.0B)を上回る。[FWP]
- 相手先別の最低支払額(二次、目論見書本体ベース): Google 約 $121.3B、SpaceXAI 最大 $120.5B、Amazon $110.0B、Microsoft 最低 $47.2B。[SECAPI][UNITE]
- Broadcom: 2026 年リース契約(Broadcom 2026 Lease Arrangement)5 年・賃料 約 $125.2B(利息除く、[FWP])。これを含む Broadcom および金融事業体との 5 年マスター機器リース全体の賃料は 約 $161.2B(利息除く。[UNITE] と、2026-11-12 提出の FWP https://www.sec.gov/Archives/edgar/data/2130357/000162828026072952/anthropicpbc-fwpukmaterials.htm の 7.7 項「including the 2026 Lease Arrangement」)。両方の数字が 424B4(2026-11-19 提出)にあることを EDGAR 全文検索で確認しており、版の違いではなく対象範囲の違い(整合性監査 2026-12-06)。Broadcom 向け転換社債枠 最大 $42.0B。[FWP]
- 循環: 私募の買い手 7 社は主要な仕入先でもあり、私募株はロックアップ対象外。[FWP]

希薄化と需給
- ロックアップ(条件決定日 11/18 起点、比率は [FWP]、株数は FourWeekMBA 2026-11-21 https://fourweekmba.com/ai-lock-up-expiry-explained-anthropics-4-dates-worth-117b/ と [TIP] の二次情報): 11/19 最大 315M 株、12/15 最大 303M 株、2027-01-05 303M、01-19 353M、02-02 353M(ここまで累計 約 1.63B 株。うち 12/15〜02-02 の 4 回で 約 1.31B 株)、2026 年度決算発表後 2 営業日目に最大 1.7B 株。会社と一般株主の最終解除は Q1 2027 決算後または 180 日目(2027-05-17)、大口株主(完全希薄化の 0.5% 超)と共同創業者の残りは Q3 2027 決算後または 365 日目(2027-11-18)。創業者以外の役員・従業員は条件決定日の翌取引日(11/19=上場日)から保有の最大 10%、2026 年度決算後に追加 35%。約 15.5B 株が対象。[SECAPI] 主幹事は任意に解除できる。
- Public Benefit Fund に Class N 846,840,960 株(2026-06-30 時点の完全希薄化株数の 5%)。株価が基準から 50% 上がるごとに最大 2% の追加発行が可能。[FWP]
- 株式報酬: 9/30 に上場したと仮定した場合の RSU 累計費用 $8.2B、決済条件変更分 $14.2B(プロフォーマ注記)、9/30 後付与分 約 $3.5B、源泉税充当 $3.8B。[FWP]

統治・規制
- Class A 1 株 1 議決権、Class N 無議決権。Class T(1 株、Long-Term Benefit Trust)が取締役会の過半を選解任。Class F(1 株、Anthropic Founders, LLC、11/20 に $7.00 で発行)がそれ以外の事項で総議決権の 50.1%。[FWP][8K] 共同創業者 7 名の議決権は Founder LLC 込みで約 61.3%。[FWP]
- 大株主: Amazon 約 1.94B 株(14.6%)、社債全転換で 約 3.48B 株(23.6%)。Google 約 1.77B 株(13.4%)。両社で Class N の 34.4% と 31.5%。[FORT-OWN][SECAPI] 比率はオプション行使前の発行済 13,219,642,276 株に対する値とみられ(1.94 ÷ 13.22 = 14.7%、1.77 ÷ 13.22 = 13.4%、3.48 ÷ (13.22 + 1.54) = 23.6%)、行使後の 13,366,642,276 株に対しては 約 14.5%・13.3%(当方計算、整合性監査 2026-12-06)。
- リスク要因: 輸出規制(2026 年 6 月、米商務省が Fable 5・Mythos 5 を全世界向けに規制、両モデルを停止)、供給網リスク指定をめぐる訴訟(2026-09-25 に D.C. 巡回区で敗訴、大法廷再審理を請求中)、FTC の民事調査要求(2026 年 10 月)、著作権(Bartz 和解 $1.5B)。[FWP]

OpenAI と価値の帰属
- Microsoft は 2026 年 7–9 月期に OpenAI から $10B の収益(通期 $24.1B)、債権 $7.2B、持分 24%。レベニューシェアは 2030 年まで(上限付き)。[TC10]
- 計算資源コミットメント: The Information 約 $665B、FT 約 $856B、名目 $1.4 兆超、Oracle 5 年 $300B はいずれも【検索のみ】で相互に不一致。
- 12/4 の市場反応(OpenAI 売上横ばい報道): CoreWeave −12.23%、Nebius −11.49%、ARM −10.15%、AMD −8.01%、Broadcom −7.82%、NVIDIA −7.81%、Nasdaq −2.37%、Anthropic +4.1%。[CNBC4]
- 両社のランレートは定義が違うと報じられており(クラウド経由売上の扱い。根拠は上記 Reuters の転電 2026-10-08 のみで、本文は未確認)、倍率の単純比較はできない。

日付の決まっている今後の予定
- 2026-12-11 引け後: Nasdaq-100 年次入替え結果。12-21: ANT 採用発効。[NDX]
- 12-14: 引受証券会社アナリストの沈黙期間明け(上場日 + 25 日、[TIP])。MarketBeat は 12-29 と表示(40 日基準とみられる、未開封)。
- 12-15、2027-01-05、01-19、02-02: ロックアップ解除(上記)。
- 2027 年 2 月下旬〜3 月上旬: 初回決算(2026 年度)。[TIP] 2027-05-17、2027-11-18: ロックアップ最終期限(当方計算)。
- S&P 500 は早くても 2027 年 11 月以降【検索のみ】。OpenAI の IPO は 2027 年上期見込み。[BIGGO]

## 5. 第1次メモからの訂正点

1. O2・O4: 調達目標の $20B・$1.25 兆への引下げは「その後の変化」ではなく 10/31 に報道済み。根拠は [BGOV] の日付 "Oct. 31, 2026, 5:09 AM UTC" と本文 "now seeking about $20 billion at a $1.25 trillion valuation"(本セッションでも同じ内容を確認)。12/1 FT の新情報は未クローズ・期限延長・IPO 2027 年上期・株式報酬込み損失。確度 中(FT 原記事は未開封、12/1 の転電は縮小を新情報として書いている)。
2. O2: 「pre-money $1.25 兆」の断定を取り下げ。明記は [KNOW] のみで、[BGOV] も pre/post に触れていない。
3. O1: WSJ の報道日は 2026-11-10(火)と確定。[STAR][AIW] 損失額に adjusted を付けるのは一部媒体のみ。
4. AN3・AN6: 上場後の発行済株数を当方推計 13,350.6M 株から 13,366,642,276 株に差替え(+0.12%)。時価総額は $83 で $1,109.4B、$126 で $1,684.2B。[SECAPI]
5. AN5: 「相手先別コミットメントは非開示」を訂正。目論見書本体に記載があると二次情報が伝える。[SECAPI][UNITE]
6. AN5: Amazon の株数は最終ベースで 約 1.94B 株、全転換時 23.6%(メモの 1,920,511,218 株と 23.8% は $74 前提)。[FORT-OWN]
7. AN4: 明細表の 2023 年列を営業損失 (551)、財務CF 2,320、純損失 (1,531) に修正。[FWP]
8. AN6: 日中安値 $73.85 を採用し、日付は 11/25(水)と特定。初日安値 $92.72 も同じ表で確認。[SA history]
9. AN1: 登録株数 935,929,488 株は Rule 462(b) の 20% 上限と整合せず不採用。[MEF]
10. Q3 年率売上の表記を $17.0B × 4 = $68.0B に統一($67.8B は $16,962M × 4)。
11. 本セッションで [FWP] を再読して確認できたもの: RSU 累計費用 $8.2B、9/30 後 RSU 約 $3.5B、源泉税 $3.8B、負債総額 $6.2B、流動性 $146.6B、信用枠 $14.8B、NPA 調達余力 $77.0B。検証側が「未再確認」とした数字は「株式コミットメント最大 $5.0B」を除き一次で裏付けられた。
12. 沈黙期間明けは 12/14 を採用。[TIP]

## 6. 不明・未確認

未解決
- 完全希薄化株数の会社公表値(推計 17.86B 株と報道逆算 18.0〜18.1B 株の差 約 1% の内訳)。
- 発行済株数の 13.37B 株([SECAPI])と 13.68B 株([SA])の差。
- (解決済み、整合性監査 2026-12-06)Broadcom リースの $125.2B と $161.2B は両方とも最終目論見書にあり、前者は 2026 年契約単体、後者はそれを含むマスター機器リース全体。424B4 本体の該当箇所は未読(文字列の存在を EDGAR 全文検索で確認したのみ)。
- OpenAI の $1.25 兆が pre-money か post-money か(差は約 1.2%)。
- 「株式コミットメント最大 $5.0B」(第1次メモ)。[FWP] の文字列検索では別文脈の $5.0B しか見つからず、引用しない。
- [SA] の設備投資 $945M は、有形固定資産純額の増加($272M → $5,900M)と整合しない。会社開示では確認できていない。

二次情報のみに依拠するもの
- 最終目論見書ベースの株数・株主比率・ロックアップ株数・相手先別コミットメント(424B4 本体は未開封)。ロックアップ株数の出典 FourWeekMBA は 2026-11-21 付(URL は第 4 節。検証記録の「11/24」は記事の署名日と合わない)。
- OpenAI の全数値。9 月の年換算売上を報じた Reuters 10/8 記事( https://money.usnews.com/investing/news/articles/2026-10-08/openais-annualized-revenue-20-billion-less-than-previously-signaled-ft-reports )は 503 で未開封。
- コンセンサス予想・目標株価(データ集約サイト)。

【検索のみ】で再確認していないもの
- JPMorgan の買い需要 $12.7B、GF Securities の $89.1B、S&P 500 要件、OpenAI のコミットメント各推計、トークン価格、NYT 6/26 の IPO 延期報道、CFO Friar 氏 11/6 発言、Altman 氏 11/18 発言、Q2 売上 $6.7B と株式報酬 $2.6B、Bloomberg 11/6「$11B 完了」、みずほ証券の申込期間、MSCI 指数への採用(11/30 引け後)。

その他
- 各証券会社の当選倍率・配分結果の公式公表は見つからない。個人ブログ 1 件(楽天証券で約 250 株申込み・47 株当選)は一般化できない。
- 12/5〜12/6 に EDGAR の新規提出・訂正はない(最新は 12/1 の Form 4)。[SA] のニュース欄には 12/5〜6 付で「EU が AI エージェントの問題で両社の調査を検討(Bloomberg)」「暗号技術の脆弱性発見(Reuters、WSJ)」の見出しがあるが、本文は未開封で内容は未確認。
