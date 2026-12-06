# anthropic_openai.md の独立再検証(第二検証者)

作成: 2026-12-06。対象: anthropic_openai.md(2026-12-06 版)。目的は反証で、下記はすべて当方がこのセッションで出典を開いて読んだ内容に基づく。株価終値は price_data.md を所与とした。

検証経路の要点
- SEC EDGAR の提出一覧、プライシング FWP、8-K(11-25)、S-1MEF、日本向け目論見書英訳 FWP(11-17 付、全 983,821 文字を 10 万文字ずつ offset で通読)を直接開いた。
- 424B4 本体(anthropicpbc-424b4.htm、14,400,425 バイト)と S-1/A 第3号本体(14,896,046 バイト)は取得上限(10MB)超過で開けなかった。最終目論見書ベースの数字は二次情報(sec-api.io、Fortune、FourWeekMBA、TipRanks)でのみ確認。
- 日本向け FWP の本文は MD&A の「Results of Operations」途中(約 98 万文字)で終わっており、流動性・契約債務の表、財務諸表注記、主要株主表は読めなかった。
- WebFetch は要約モデル経由。重要な数字は同じ箇所を狭い質問で 2 回読んだ。
- 開けなかったもの: MarketBeat(403)、US News 掲載の Reuters 10/8 記事(503)、WSJ・FT・Bloomberg・NYT の原記事(未試行または有料)。

## 1. 検証表

| ID | メモの記載 | 出典で確認した内容(短い引用つき) | 判定 | 出典URLと日付 |
|---|---|---|---|---|
| AN1 | 11/19 上場、ANT、仮条件 $70–78、825M 株(会社 801,351,354 + 売出 23,648,646)+オプション 123.75M、私募 $26.0B、最終 $83・980M 株・オプション 147M 全量行使 | FWP(11-17 付): "from US$70.00 ... to US$78.00"、"801,351,354 Shares for the primary offering"、"23,648,646 Shares for the secondary offering"、"up to 123,750,000 Shares"、"expected to be 948,750,000 shares"。プライシング FWP: "$83.00 per share"、"956,351,354 shares"、"980,000,000 Shares of Class A Common Stock"、"Up to 147,000,000 shares ... (100% Primary)"、"ANT"、"Nasdaq Global Select Market"、Trade date "November 19, 2026"、Settlement "November 20, 2026"。SBI証券: 「仮条件 1 株あたり 70 米ドル～78 米ドル」「上場日(予定)米国時間 2026 年 11 月 19 日(木)」。主幹事 2 社・ブックランナー 8 社・コ・マネージャー 12 社も列挙どおり。Stocktwits(11/9): $70–$80・867M 株・最大 $69.3B を撤回、Reuters 報道、Shay Boloor 氏の約 $1.4 兆試算 | 確認 | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm(2026-11-17 付)/ https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm(11-18 付、11-19 提出)/ https://search.sbisec.co.jp/v2/popwin/info/home/irpress/home_prestory261112_010830.pdf(2026-11-12) |
| AN2 | SBI証券・楽天証券が抽選で受付。SBI 11/11〜11/18 10:59・米ドルのみ、楽天 11/12〜11/19 2:00・円貨/外貨、みずほ(国内主幹事)、日本向け 38.46M〜50.0M 株($3.0〜3.5B)、¥157.97/US$ | SBI証券 PDF: 「2026 年 11 月 11 日(水)から 2026 年 11 月 18 日(水)10 時 59 分まで」「外貨決済(米ドル)のみ」「抽選結果公表日 2026 年 11 月 19 日(木)」「購入手数料無料」「SBI ハイパー預金の残高が 10 万円以上のお客さまは当選確率がアップ」。楽天証券: 「2026年11月12日(木)～11月19日(木)2:00」「円貨決済」「外貨決済」、結果「同日9:30以降」、資産反映「17:00以降」。FWP: "Mizuho Securities Co., Ltd. will act as the lead manager"、38,461,539〜50,000,000 株、US$3,000,000,000〜3,500,000,000、US$1 = ¥157.97(2026-10-01) | 確認 | 同上 SBI PDF(2026-11-12)/ https://www.rakuten-sec.co.jp/web/info/info20261102-02.html(2026-11-19 更新)/ SEC FWP(2026-11-17 付) |
| AN3 | ランレート 約 $81B(2026-10-31)、$1.4 兆は $78 × 完全希薄化 約 17.58B 株、発行済ベース 約 $1.02 兆。$83 で発行済 $1.11 兆 / 完全希薄化 約 $1.48 兆、$126 で $1.68 兆 / $2.25 兆 | FWP: "our Run-Rate Revenue was approximately $81 billion as of October 31, 2026, up $10 billion from September 30, 2026"。定義は逐語で取得(下記 4-3)。株数: "6,626,640,437 shares of our Class A common stock outstanding"、"5,307,329,452 shares of our Class N common stock outstanding"、"a total of 7,427,991,791 shares of Class A ... and 5,658,680,800 shares of Class N"($74 前提)、"options to purchase an aggregate of 1,774,342,693 shares"($2.91)、"1,127,993,950 shares ... RSUs"、"47,041,287 RSUs"、"additional 1,563,617,444 shares of Class N ... all of which are held by Amazon"。再計算は表の全行と一致。ただし最終目論見書の発行済株数は二次情報で 13,219,642,276 株(オプション込み 13,366,642,276 株)で、メモの推計より 16.07M 株(0.12%)多い。会社が「完全希薄化株数」の合計を明示した箇所は読めた範囲にない | 修正が必要(軽微) | SEC FWP(2026-11-17 付)/ https://sec-api.io/insights/anthropic-ant-ipo-83-00-a-share-81-3bn-offering-and-first-trading-days-sec-filing-analysis(2026-11-19、二次) |
| AN4 | 9M 2026 売上 $33,242M、営業損失 $1,260M、9M 2025 売上 $2,545M、Q3 売上 $17.0B・営業損失 $567M、純損失 $104,039M、営業CF +$6,569M | FWP の表: "Revenue $ 41 $ 386 $ 4,585 $ 2,545 $ 33,242"、"Operating loss (551) (2,980) (8,060) (5,224) (1,260)"、"Net loss $ (1,531) $ (8,309) $ (41,965) $ (25,107) $ (104,039)"、"Our revenue was $17.0 billion for the three months ended September 30, 2026"、"operating loss was $567 million"。営業CF 6,569、投資CF (36,546)、財務CF 110,735、1 株損失 $(50.10) も一致。メモの明細表の 2023 年列に 3 か所の欠落・丸め(下記 2-C2) | 確認(明細表に軽微な修正) | SEC FWP(2026-11-17 付) |
| AN5 | 従量課金 79% / サブスク 21%、CSP 経由 44%、上位5顧客 約25%、コミットメント 約 $900.9B、Class F 50.1%、Amazon 14.6%・Google 13.4%、ロックアップ日程、Broadcom リース $125.2B、「相手先別の金額は開示されていない」 | FWP: "$26.3 billion, or 79% of total revenue"、"$6.9 billion, or 21%"、CSP "approximately 11%, 32%, 47%, and 44%"、売掛金 "42%, 60%, and 52%"、上位 5 顧客 約 25%、"approximately $900.9 billion"、"approximately $451.6 billion expected to be incurred before December 31, 2030"、"Approximately $70.7 billion ... due in the 12 months"、"approximately $125.2 billion"(Broadcom 2026 Lease Arrangement、利息除く)、"up to $42.0 billion"、"$24.1 billion related to RSUs"(約 2.0 年)。ロックアップの比率・日数はメモどおり、"up to 315 million shares ... beginning on the first trading day following the Pricing Date"、"up to 3.4 billion additional shares"。8-K: Class F "for a purchase price of $7.00"、"50.1% of the total voting power"。一方、(a) 相手先別金額は二次情報に存在、(b) Amazon 全転換時は最終目論見書ベースで 23.6%(メモは 23.8%)、(c) 「上場時 RSU 費用 $8.2B」「$77.0B」「$5.0B」「$3.8B」「$3.5B」は読めた範囲で見つからず($14.2B という別の数字あり) | 修正が必要 | SEC FWP(2026-11-17 付)/ https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm(2026-11-25)/ https://finance.yahoo.com/technology/ai/articles/amazon-google-own-nearly-30-164417303.html(Fortune、2026-11-19、二次)/ https://www.unite.ai/anthropic-details-long-term-compute-commitments-in-amended-ipo-filing/(2026-11-02、二次) |
| AN6 | $83 決定(11/18)、初日 始値 $111.50・高値 $115.10・終値 $97.17、総調達 約 $119.5B、12/4 終値 $126.00、Nasdaq-100 採用(12/21 発効) | 8-K: "completed its IPO of 1,127,000,000 shares"、"1,103,351,354 shares sold by the Company and 23,648,646 shares sold by certain selling stockholders"、"exercise in full"、"313,253,007 shares of its Class N common stock"、"approximately $119.5 billion, before deducting underwriting discounts"。Nasdaq: "effective prior to market open on Monday, December 21, 2026"、Fast Entry、結果公表 "after the close on Friday, December 11, 2026"。BNN: "began trading at US$111.50"、終値 US$97.17。TipRanks: 高値 $115.10、"More than 857 million shares"、沈黙期間 "ends on December 14"、12/15 "Up to 303 million additional shares"。CNBC 12/3: +8%・$121.04・"more than $800 billion"。Chip Dispatch: Ives $120、Baird $125、HSBC $90($173/$37)、CLSA $105。Fortune: 最大 7 倍、機関の注文は約半分、個人向け約 20%。日中安値はメモ未確認だが、データ集約サイトの 52 週レンジは 73.85〜128.27 | 確認(追記あり) | 8-K(2026-11-25)/ https://finance.yahoo.com/markets/stocks/articles/anthropic-pbc-join-nasdaq-100-010000958.html(2026-12-03)/ https://finance.yahoo.com/markets/stocks/articles/anthropic-stock-ant-back-above-211900077.html(2026-11-30)/ https://stockanalysis.com/stocks/ant/(閲覧 2026-12-06) |
| O1 | OpenAI Q3 売上 約 $10.0B、調整後営業損失 約 $10.9B、WSJ が 11/10〜11 頃に報道、株式報酬 $2.6B は除外 | Reuters(The Star 掲載、dateline "Nov 10 (Reuters)"): revenue "rose about 50% to $10 billion in the third quarter"、operating losses "widened to $10.9 billion from $10.1 billion"、"adjusted operating margin improved to -109% from -150%"、WSJ は "on Tuesday" に報道(= 2026-11-10)、"OpenAI did not immediately respond"。aiweekly: "reported by the Wall Street Journal on Nov 10"。Dealroom・KnowFlow も同じ数字。株式報酬 $2.6B の除外は開いた記事には記載なし(検索要約のみ)。CoinDesk(FT、12/1): "about $13.5 billion ... including stock-based compensation" | 確認(二次のみ) | https://www.thestar.com.my/tech/tech-news/2026/11/11/openai-posts-steep-losses-even-as-quarterly-revenue-rises-to-10-billion-wsj-reports(2026-11-11、Reuters)/ https://aiweekly.co/alerts/wsj-openai-q3-operating-loss-jumps-to-109b-as-adjusted-margin-narrows-to-109(2026-11-11) |
| O2 | IPO は 2027 年、$1.25 兆は進行中ラウンドの pre-money、年換算売上 約 $50B(9月)。その後 FT(12/1)が調達目標を最大 $20B に縮小と報道、IPO は 2027 年上期 | Dealroom(CNBC、11/12): "$15B at a $1.25T valuation"、"has not formally closed"、"as much as $30 billion at a $1.4 trillion valuation"、IPO "expected in 2027"、3 月 "$122 billion at an $852 billion valuation"。CNBC 12/4: 9 月末 約 $50B、"$68 billion" より低い、2026 年 6 月に非公開申請。Crypto Briefing(10/8): 9 月下旬 約 $50B。反証点: Bloomberg News(BGOV 掲載、"Oct. 31, 2026, 5:09 AM UTC")が FT を引いて "now seeking about $20 billion at a $1.25 trillion valuation, down from $30 billion at a $1.4 trillion valuation last month" と報道済み。$20B への縮小は主張の基準日より前。pre-money の表記は KnowFlow のみで、Dealroom・Bloomberg は明記なし | 修正が必要 | https://dealroom.co/news/172395-openai-raises-15b-at-a-1-25t-valuation-half-its-original-target-as-it-br/(2026-11-12)/ https://news.bgov.com/private-equity/openai-funding-goal-cut-by-10-billion-as-ai-stocks-dip-ft-says(2026-10-31)/ https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html(2026-12-04) |
| O3 | Microsoft 持分 27%→24%、OpenAI からの収益 $10B/四半期、Azure 追加購入 $250B、コミットメントは $600B〜$1.4 兆と幅 | TechCrunch(10/28): "Microsoft generated $10 billion in revenue from commercial arrangements with OpenAI"、"nearly 11% of Microsoft's total quarterly revenue of $92.3 billion"、通期 "$24.1 billion"、"$7.2 billion in outstanding receivables"、持分 約 27% → 約 25%(6 月)→ 24%(9 月)、"additional $250 billion in Azure services"、"through 2030, subject to a cap"、20% は未確認。CNBC 12/4 の騰落率(CoreWeave −12.23% ほか)も一致。The Information $665B、FT $856B、Oracle $300B、トークン価格は今回未開封 | 確認(二次のみ) | https://techcrunch.com/2026/10/28/microsoft-recorded-10-billion-in-revenue-from-openai/(2026-10-28)/ CNBC(2026-12-04) |
| O4 | 11/17 GPT-6.2 発売、12/1 FT(調達縮小・IPO 2027年上期)、12/3 WSJ(年換算売上横ばい)、12/4 AI関連株急落 | TechCrunch(12/4): GPT-6.2 Astra / Sol を 11/17 発売、課金不具合(11/25 発言)、11 月末 約 $50B、"More than $130 billion"、Friar 氏 12/3 "$3 billion run rate"。CNBC(12/4): "almost 20% below" 社内 Q4 目標、WSJ が木曜夜に報道。CoinDesk・Finviz・BigGo(12/1): 最大 $20B・$1.25 兆、期限延長、IPO "first half of 2027"、2026 年 $35B・2027 年 $105B、MGX・Coatue・Founders Fund・SoftBank・Sequoia・Andreessen Horowitz、週間 12 億人・有料 約 1 億人(CoinDesk には利用者数・投資家名の記載なし)。ただし $20B への縮小自体は 10/31 に報道済み(O2 参照) | 修正が必要 | https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/(2026-12-04)/ https://finance.biggo.com/news/70f627a7-044f-40cb-a8ed-3c30d301635a(2026-12-01)/ BGOV(2026-10-31) |

## 2. 必要な訂正(根拠つき)

C1(O2・O4、重要度 中、確度 中)調達目標の縮小は「その後の変化」ではない
- メモ: 「FT(12/1): 調達目標を最大 $20B に縮小(当初 $30B・$1.4 兆以上)」「12/1 以降は…評価額は据え置きで調達額が縮小した」。
- 出典: Bloomberg News(BGOV 掲載)の記事「OpenAI Funding Target Cut by $10 Billion as AI Slumps, FT Says」の日付は "Oct. 31, 2026, 5:09 AM UTC"(2 回読んで同じ)。本文冒頭 "now seeking about $20 billion at a $1.25 trillion valuation"。Bloomberg 11/6「$11B 完了」、CNBC 11/12「$15B、当初目標の半分」とも時系列が合う。
- 訂正文案: 「調達目標の $20B・$1.25 兆への引き下げは 10/31 に FT(Bloomberg 転電)が報道済みで、11/13 時点で既知。12/1 の FT 続報で新しいのは、ラウンドが未クローズで応募期限が延長されたこと、IPO が 2027 年上期とされたこと、株式報酬込みの直近四半期営業損失 約 $13.5B」。
- 留保: 12/1 の二次記事 3 本と CNBC 12/4("first reported by the Financial Times, Tuesday")は縮小を 12/1 の報道として書いている。FT 原記事は 2 本とも未開封。

C2(AN4、重要度 低、確度 高)明細表の 2023 年列
- メモ: 2023 年の営業損失「—」、財務CF「—」、純損失「約(1,500)」。
- 出典: "Operating loss (551) ..."、Financing activities 2,320、"Net loss $ (1,531)"。
- 訂正文案: 営業損失 (551)、財務CF 2,320、純損失 (1,531)。Bartz 和解 1,500 は 2025 年通期と 9M 2025 の両方に計上。

C3(AN5、重要度 中、確度 中)相手先別コミットメントは「非開示」ではない
- メモ: 「相手先別の金額は総額内訳として開示されていない」。
- 出典: sec-api.io(424B4 に基づく分析): "incl. Google $121.3bn, SpaceXAI up to $120.5bn, Amazon $110.0bn and Microsoft at least $47.2bn"。Unite.AI(11/2 の S-1/A): "at least $110.0 billion to Amazon between May 2026 and April 2036"、"at least approximately $121.3 billion to Google between April 2026 and July 2033"、"at least $44.9 billion to Microsoft"、"approximately $161.2 billion of rent excluding interest"("Five-year master equipment leases with Broadcom and financing entities")。
- 訂正文案: 「当方が読めた日本向け FWP の範囲(MD&A 途中まで)には相手先別の表がないが、目論見書本体には相手先別の最低支払額が記載されていると二次情報が伝える(Google 約 $121.3B、SpaceXAI 最大 $120.5B、Amazon $110.0B、Microsoft 最低 $47.2B)」。

C4(AN5、重要度 低〜中、確度 中)Amazon の株数と全転換時比率
- メモ: 「Amazon: Class N 1,920,511,218 株(上場前後で不変)」「全転換されると 23.8%」。
- 出典: FWP の 1,920,511,218 株は $74 前提。Fortune(最終目論見書を引用): Amazon 14.6%・約 1.94B 株、Google 13.4%・約 1.77B 株、全転換で約 3.48B 株・23.6%、転換上限は 12%。当方計算では 23.8% は $74 前提の値(23.78%)。
- 訂正文案: 「最終目論見書ベースで Amazon 約 1.94B 株(14.6%)、全転換時 約 3.48B 株(23.6%)」。

C5(AN3・AN6、重要度 低、確度 中)上場後の発行済株数
- メモ: オプション行使前 13,203.6M 株、行使後 13,350.6M 株(当方試算)。
- 出典: sec-api.io(424B4 に基づく、検索結果の要約で確認。ページ本文では "13.22bn shares of all classes" のみ確認): 13,219,642,276 株(Class A 7,583,103,996 / Class N 5,636,538,278 / T 1 / F 1)、オプション込み 13,366,642,276 株。差は +16,068,026 株(+0.12%)。
- 訂正文案: 発行済ベース時価総額は $83 で $1,109.4B、$126.00 で $1,684.2B(メモは $1,108.1B / $1,682.2B)。完全希薄化はオプション・RSU・Amazon 残存社債(約 1.54B 株)を足して約 17.86B 株で、メモの値($1,482.7B / $2,250.8B)とほぼ同じ。完全希薄化は会社公表値ではなく推計である旨を明記する。

C6(AN6、重要度 低、確度 中)日中安値
- メモ: 「日中安値は未確認」「水曜に安値 $73.85 は採用していない」。
- 出典: stockanalysis.com の ANT ページ(閲覧 12/6)に 52 週レンジ "73.85 - 128.27"。上場来の日中安値 $73.85(公開価格比 −11.0%)、日中高値 $128.27 と読める。検索要約では RTTNews が 11/24(火)に $75.61 まで下落と記載。
- 訂正文案: 「終値の安値は 11/24 の $81.91 だが、日中には $73.85 まで下落した(データ集約サイト、日付未確認)」。

C7(O1、重要度 低、確度 高)WSJ の報道日
- メモ: 「11/10〜11 頃」「掲載日は確定できていない」。
- 出典: Reuters dateline "Nov 10 (Reuters)"、WSJ は "on Tuesday" に報道。11/10 は火曜。aiweekly も "on Nov 10"。
- 訂正文案: WSJ の報道日は 2026-11-10(火)。なお Reuters は営業損失に "adjusted" を付けておらず、adjusted と明記されるのは営業利益率のみ。「株式報酬 $2.6B を除外」は開いた記事で確認できていない。

C8(AN1、重要度 低、確度 中)登録株数 935,929,488 株
- メモ: 前任者由来「登録株数 935,929,488 株」、差は説明できず。
- 当方計算: S-1MEF の追加 178,250,000 株 × $83 = $14.79B は、Rule 462(b) の 20% 上限に対し 948,750,000 株 × $78 × 20% = $14.80B なら収まるが、935,929,488 株 × $78 × 20% = $14.60B では超過する。S-1MEF 本文: "no more than 20% of the maximum aggregate offering price"。
- 訂正文案: 935,929,488 株は引用しない(登録株数は 948,750,000 株とみるのが整合的。登録料表は未開封)。

C9(O2、重要度 低、確度 低)pre-money の断定
- メモ: 「$15B を pre-money $1.25 兆で調達」。
- 出典: Dealroom・Bloomberg(BGOV)は pre/post を明記せず、KnowFlow のみ "pre-money"。検索要約には「FT は post-money とした」との記述あり(未開封)。差は約 1.2%。
- 訂正文案: 「評価額 $1.25 兆(pre-money との報道があるが未確定)」。

C10(AN5、重要度 低、確度 低)RSU の一括計上額など
- メモ: 「上場時に RSU 関連で累計 $8.2B を一括計上」「社債枠 合計最大 $77.0B、株式コミットメント最大 $5.0B」「源泉税に約 $3.8B」「約 $3.5B」。
- 出典: FWP の 20 万〜30 万文字区間では "$8.2 billion" は NOT FOUND、代わりに "stock-based compensation expense of $14.2 billion related to RSUs subject to the RSU Settlement, reflecting modifications of such RSUs subsequent to September 30, 2026"。$77.0B・$5.0B・$3.8B・$3.5B も読んだ区間(20 万〜30 万、60 万〜70 万)では見つからず。
- 扱い: 反証ではなく未再確認。最終報告で引用するなら再確認が必要。

## 3. 派生数値の再計算(Python、1% 超の不一致なし)

| 項目 | メモ | 再計算 | 差 |
|---|---:|---:|---|
| 希薄化要素の合計 | 4,512,995,374 株 | 4,512,995,374 株 | 一致 |
| $70 / $74 / $78 発行済時価総額 | $917.5B / $968.4B / $1,019.4B | 同じ | 一致 |
| $78 完全希薄化 | 17,581.6M 株・$1,371.4B・16.9x | 同じ | 一致 |
| $83 発行済 / 完全希薄化 | $1,108.1B / $1,482.7B(13.7x / 18.3x) | 同じ。424B4 二次の株数なら $1,109.4B / 約 $1,482.0B | 0.12% |
| $97.17 | $1,297.3B / $1,735.8B | 同じ | 一致 |
| $126.00 | $1,682.2B / $2,250.8B(20.8x / 27.8x) | 同じ。424B4 二次の株数なら $1,684.2B / 約 $2,249.9B | 0.12% |
| 報道からの逆算株数 | 約 18.1B 株 | $1.5 兆 ÷ $83 = 18.07B、$2.01 兆 ÷ $111.50 = 18.03B | メモ推計より約 1% 多い |
| 総調達額 | 約 $119.5B | 1,127,000,000 × $83 + $26.0B = $119.541B | 一致 |
| 会社分 | $91.6B + $26.0B = $117.6B、売出 $1.96B | $91.578B、$117.578B、$1.963B | 一致 |
| 引受手数料 | $0.56122/株 | 83 − 82.43878 = 0.56122、× 980M = $550.0M | 一致 |
| 私募株数 | 313,253,007 株 | $26.0B ÷ $83 = 313,253,012 | 一致 |
| S-1MEF | 178,250,000 株 | 155,000,000 + 23,250,000。948.75M + 178.25M = 1,127.0M | 一致 |
| 直近 12 か月売上 | $35,282M | 4,585 − 2,545 + 33,242 = 35,282 | 一致 |
| 9M 成長率 | +1,206% | +1,206.2% | 一致 |
| Compute 費用 ÷ 売上 | 653% / 160% / 172% / 56.6% | 653.4% / 159.8% / 172.1% / 56.6% | 一致 |
| 実績 PSR($78・完全希薄化) | 約 39 倍、Q3 年率に対し約 20 倍 | 38.9 倍、20.2 倍 | 一致 |
| Q3 年率 | $17.0B × 4 = $67.8B | 17.0 × 4 = 68.0(67.8 は 16,962 × 4) | 0.3%、表記の不整合 |
| コミットメント ÷ ランレート | 約 11 倍 | 11.1 倍 | 一致 |
| 初日騰落 | 始値 +34.3%、終値 +17.1% | +34.3%、+17.1% | 一致 |
| 12/4 対公開価格、対 $78 | +52%、+62% | +51.8%、+61.5% | 一致 |
| 12/3、12/4 の前日比 | +8%、+4.1% | +8.28%、+4.10% | 一致 |
| 11 月ランレート $89.1B での倍率 | 約 25 倍 | 25.3 倍 | 一致 |
| OpenAI | 10.9 + 2.6 = 13.5、25 倍、−109% | 13.5、25.0、−109% | 一致 |
| Microsoft | 約 11% | 10 ÷ 92.3 = 10.8% | 一致 |
| ロックアップ暦日(11/18 起点) | 12/15、1/5、1/19、2/2、5/17、11/18 | 2026-12-15、2027-01-05、01-19、02-02、05-17、11-18 | 一致 |
| 沈黙期間 | 12/14(25 日)、MarketBeat 12/29 | 11/19 + 25 日 = 12/14(月)、+40 日 = 12/29(火) | 一致 |
| 転換社債の比率(検算) | — | (1,563.6M + 276.8M) ÷ 全株 = 12.56%、÷ Class N = 25.48%。FWP の "25.5%"・"12.6%" と一致 | — |

## 4. 解消できた未確認事項

1. 上場後株数(一部解消、二次のみ): 最終目論見書ベースで 13,219,642,276 株(Class A 7,583,103,996、Class N 5,636,538,278、T 1、F 1)、オプション込み 13,366,642,276 株(sec-api.io)。Fortune の「Amazon 約 1.94B 株 = 14.6%」「Google 約 1.77B 株 = 13.4%」、TipRanks の「共同創業者 約 1.69B 株 = 約 12.7%」(逆算 約 13.3B 株)と整合。希薄化要素は FWP で確認(オプション 1,774,342,693、RSU 1,127,993,950、9/30 後 RSU 47,041,287、Amazon 残存社債 $74 前提 1,563,617,444 / 最終は約 1.54B)。ワラントの記載は見つからず。Public Benefit Fund 846,840,960 株は "5% of our fully diluted shares as of June 30, 2026 (assuming full conversion of the Amazon Notes)"。
2. ロックアップ(解消、二次で株数も取得): FWP の比率・日数はメモどおり。FourWeekMBA(424B4 を引用、11/24): 11/19 最大 315M 株、12/15 最大 303M 株、1/5 303M 株、1/19 353M 株、2/2 353M 株、2026 年度決算後 2 営業日目に最大 1.7B 株。2/2 までの累計は約 1.63B 株。TipRanks: 12/15 に最大 303M 株、全 23 段階。sec-api.io: 約 15.5B 株がロックアップまたはマーケットスタンドオフの対象。比率の基準は「Pricing Date の 7 日前時点の保有」。私募株は "will not be subject to market standoff agreements with us or lock-up agreements"。
3. ランレートの逐語定義(解消、一次): "'Run-Rate Revenue' is an operating metric that refers to the estimated annualized value of our revenue-generating activity as of a measurement date, calculated as the sum of (i) our consumption-based fees during the trailing 28-day period ended on the measurement date, multiplied by 13, and (ii) our aggregate monthly subscription fees as of the measurement date, multiplied by 12. For purposes of calculating Run-Rate Revenue, consumption-based fees and subscription-based fees are derived from customer usage and active subscriptions."(要約モデル経由の断片を連結。原文に改行由来の空白あり)。金額は "approximately $81 billion as of October 31, 2026, up $10 billion from September 30, 2026"。
4. コミットメント内訳(一部解消): 総額 $900.9B・$451.6B・$70.7B・"between 2031 and 2045" は一次で確認。相手先別は二次のみ(C3)。$125.2B は 11/17 付 FWP の "Broadcom 2026 Lease Arrangement"(5 年、利息除く)、$161.2B は 11/2 の S-1/A を読んだ Unite.AI の「Broadcom および金融事業体との 5 年マスター機器リース、利息除く」で、対象範囲と提出書類の版が異なる。どちらが最終版の数字かは未確定。
5. 最終条件の算術(解消、一次): 会社 1,103,351,354 株(基本 956,351,354 + オプション 147,000,000)、売出 23,648,646 株、計 1,127,000,000 株、私募 313,253,007 株、総額 約 $119.5B。sec-api.io によれば売出人は共同創業者、会社の手取り(オプション前、私募込み)は約 $104.8B。
6. OpenAI(一部解消): Q3 の数字は Reuters(11/10)、aiweekly、Dealroom、KnowFlow の 4 本で一致、原報道は WSJ 11/10(火)。$15B・$1.25 兆は CNBC 11/12(木)を Dealroom と KnowFlow が転電(記者名は Dealroom が David Faber、KnowFlow が Kate Rooney で不一致)。9 月の約 $50B は Crypto Briefing(10/8、Bloomberg を引用)と CNBC 12/4 の 2 本。11 月末 約 $50B は CNBC と TechCrunch の 2 本(原報道 WSJ 12/3)。FT 12/1 は CoinDesk・Finviz・BigGo の 3 本。
7. 沈黙期間: TipRanks が "cannot publish research until the regulatory quiet period ends on December 14" と明記。上場日 +25 日 = 12/14、+40 日 = 12/29 で、MarketBeat の 12/29 は旧来の 40 日基準による機械計算とみられる(MarketBeat は 403 で未確認)。採用は 12/14。

## 5. なお不明な点

- 424B4 本体が開けないため、上場後株数・主要株主表・ロックアップ株数・相手先別コミットメントはすべて二次情報どまり。試したこと: 本体 URL(10MB 超過)、提出ディレクトリ一覧、S-1/A 第3号(同じく超過)、S-1MEF、8-K、FWP 全文通読、検索 2 回。
- stockanalysis.com は発行済株数を 13.68B 株(時価総額 $1.72 兆)と表示し、424B4 二次の 13.37B 株より 2.3% 多い。差は約 313M 株で私募株数とほぼ同じ(二重計上の可能性があるが未確認)。12/4 終値の発行済ベース時価総額は $1.68〜1.72 兆の幅。
- 会社が明示した「完全希薄化株数」の合計は見つからない。報道の $1.5 兆・$2.01 兆から逆算すると約 18.0〜18.1B 株で、当方の積み上げ(約 17.86B 株)との差 約 1% の内訳は不明。
- Broadcom リースの $125.2B と $161.2B のどちらが最終目論見書の数字か。
- 日本向け FWP は Pricing Date を "assumed to be November 19, 2026" とし、上場日を "the U.S. business day immediately following the Pricing Date" としている(日本時間表記とみられる)。ロックアップの暦日は会社記載ではなく計算値だが、12/15・1/5・1/19・2/2 は二次情報と一致。
- FT の 10/31 頃の記事と 12/1 の記事の原文、WSJ 原記事、Reuters 10/8 記事(503)は未開封。OpenAI の数字に一次情報はない。
- メモの【検索】項目のうち今回再確認していないもの: JPMorgan の買い需要 $12.7B、GF Securities の $89.1B、S&P 500 要件、The Information $665B、FT $856B、Oracle $300B、トークン価格、NYT 6/26、Altman 氏 11/18 発言、初日安値 $92.72、みずほ証券の申込期間。
- 検索要約のみで見つかった追加情報(未開封): MSCI が 11/30 引け後に Anthropic をグローバル標準指数に採用(Reuters 経由)。
- 12/5〜12/6 の新しい提出書類・訂正・撤回は EDGAR 一覧と検索で見つからなかった(最新は 12/1 の Form 4)。
