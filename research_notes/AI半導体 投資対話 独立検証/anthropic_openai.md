# Anthropic / OpenAI(IPO・財務・バリュエーション)独立検証ノート

最終版: 2026-12-06 作成(前任者の 2026-11-14 暫定版を全面改稿)。主張は 2026-11-14 付の ChatGPT 対話(事実の基準日は 11/13 頃)。株価終値はすべて「Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md」。

出典の読み方: 【開封】= 当方がページ本文を開いて確認、【検索】= 検索結果の見出し・要約のみ(本文は 403/503/有料で未開封)。SEC の 424B4 本体(14.4MB)は取得ツールの上限(10MB)を超え開けなかったため、目論見書の内容は SEC 提出の「日本向け目論見書の英訳 FWP(2026-11-17 付、仮条件ベース)」「プライシング FWP(11-18 付)」「8-K(11-25 提出)」で確認した。WebFetch は要約モデル経由のため、数値は原文どおりだが引用文は逐語でない箇所がある。

## 判定一覧表

| ID | PDFの主張 | 判定(11/13時点) | 確認できた事実 | その後の変化(〜12/6) | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|---|
| AN1 | Anthropic は 2026-11-19 に ticker「ANT」で上場予定、仮条件 $70–78 | 正確 | 11/10 の S-1/A で仮条件 $70.00–78.00、825,000,000 株(会社 801,351,354 + 売出 23,648,646)+追加オプション 123,750,000 株、Nasdaq Global Select Market「ANT」。同時私募 Class N $26.0B。主幹事 Goldman Sachs / Morgan Stanley。11/9 に銀行宛メールで出回った「$70–80・867M 株」は約 80 分で撤回され、正式な仮条件は $70–78(その後の改定なし) | 11/18 に仮条件上限超の $83.00 で決定、980M 株に増額。11/19 取引開始、11/20 決済。オプション 147M 株は全量行使 | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm / https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm | 2026-11-17 / 2026-11-18 | 一次(SEC) |
| AN2 | SBI証券・楽天証券が申込(抽選)を受付 | 正確 | SBI証券: 11/11〜11/18 10:59、米ドル決済のみ、抽選、結果 11/19。楽天証券: 11/12〜11/19 2:00、円貨・外貨決済、抽選。ほかに みずほ証券(国内主幹事、ネット抽選 〜11/18 10:00)、三菱UFJモルガン・スタンレー証券。日本向けは 38.46M〜50.0M 株($3.0〜3.5B) | 公開価格 $83。各社の当選倍率・配分結果の公式公表は確認できず | https://search.sbisec.co.jp/v2/popwin/info/home/irpress/home_prestory261112_010830.pdf / https://www.rakuten-sec.co.jp/web/info/info20261102-02.html | 2026-11-12 / 2026-11-19更新 | 一次(証券会社公式・SEC) |
| AN3 | 想定時価総額 最大約 $1.4 兆、年換算売上 約 $81B(2026年10月)、PSR 約 17 倍 | 概ね正確 | Run-Rate Revenue は「約 $81B(2026-10-31 時点)」と目論見書に明記。$1.4 兆は仮条件上限 $78 × 完全希薄化株数(当方試算 約 17.58B 株 = $1.37 兆)に相当し、発行済株式ベースでは約 $1.02 兆。17 倍は「完全希薄化 ÷ ランレート」(当方試算 16.9 倍)で、GAAP 実績売上(直近12か月 $35.3B)に対する倍率ではない | 公開価格 $83: 発行済 $1.11 兆 / 完全希薄化 約 $1.48 兆(報道は約 $1.5 兆)。12/4 終値 $126.00: 発行済 約 $1.68 兆 / 完全希薄化 約 $2.25 兆、ランレート $81B の 20.8 倍 / 27.8 倍 | https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm | 2026-11-17 | 一次(SEC)+当方計算 |
| AN4 | 2026年1–9月 売上 $33.2B・営業損失 約 $1.3B、前年同期売上 約 $2.5B、直近四半期売上 約 $17.0B | 正確 | 9M 2026 売上 $33,242M、営業損失 $1,260M、9M 2025 売上 $2,545M、Q3 2026 売上 $17.0B(Q3 営業損失 $567M)。純損失は 9M 2026 で $104,039M(うち転換社債等の公正価値変動 $94,324M)。営業CF +$6,569M | 上場後の決算・業績開示は未公表(10-Q・決算 8-K なし)。初回決算は 2027 年 2 月下旬〜3 月上旬の見込み(報道) | 同上 | 2026-11-17 | 一次(SEC) |
| AN5 | (分析材料)売上構成・集中度・計算資源契約・株式構造・ロックアップ等 | 分析材料 | 従量課金 79% / サブスク 21%、クラウド経由 44%、上位5顧客 約25%、コミットメント総額 約 $900.9B、Class F 1株で議決権 50.1%、Amazon 14.6%・Google 13.4%(議決権なし Class N) | — | 同上 | 2026-11-17 | 一次(SEC)+二次 |
| AN6 | (分析材料)上場後の事実 | 分析材料 | $83 決定(11/18)、初日 始値 $111.50・高値 $115.10・終値 $97.17、総調達 約 $119.5B、12/4 終値 $126.00、Nasdaq-100 採用(12/21 発効) | — | https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm | 2026-11-25 | 一次(SEC・Nasdaq)+二次 |
| O1 | OpenAI 2026年7–9月 売上 約 $10.0B、調整後営業損失 約 $10.9B(報道ベース) | 正確(報道ベースとして) | WSJ が投資家向け内部資料に基づき 11/10〜11 頃に報道。売上 約 $10B(前四半期 約 $6.7B から約 +50%)、調整後営業損失 約 $10.9B(Q2 $10.1B)、調整後営業利益率 −109%。株式報酬 $2.6B は除外 | FT(12/1): 株式報酬込みの Q3 営業損失は 約 $13.5B | https://dealroom.co/news/172395-openai-raises-15b-at-a-1-25t-valuation-half-its-original-target-as-it-br/ / https://www.digitimes.com/news/a20261111PD256/openai-revenue-2026-loss-growth.html | 2026-11-12 / 2026-11-11 | 二次(WSJ 原記事は未開封) |
| O2 | OpenAI は IPO を 2026 年から延期し 2027 年を目標、EV 約 $1.25 兆、年換算売上 約 $50B(2026年9月)、売上倍率 約 25 倍 | 概ね正確 | $1.25 兆は進行中の資金調達ラウンドの評価額(CNBC 11/12: $15B を pre-money $1.25 兆で調達、未クローズ)で、厳密な EV ではない。年換算売上 約 $50B(9月)は Reuters/FT 10/8 報道。IPO は 2027 年見込み。25 倍 = 1.25 兆 ÷ 50B の単純計算 | FT(12/1): 調達目標を最大 $20B に縮小(当初 $30B・$1.4 兆以上)、IPO は 2027 年上期へ。WSJ(12/3): 11 月末の年換算売上も 約 $50B で横ばい、社内目標を約 20% 下回る | https://dealroom.co/news/172395-openai-raises-15b-at-a-1-25t-valuation-half-its-original-target-as-it-br/ / https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html | 2026-11-12 / 2026-12-04 | 二次 |
| O3 | (分析材料)OpenAI の計算資源契約・Microsoft 条件・価格低下・価値の帰属先 | 分析材料 | Microsoft の OpenAI 持分 27%→24%、Microsoft が OpenAI から得た収益 $10B/四半期、OpenAI の Azure 追加購入 $250B。計算資源コミットメントは $600B〜$1.4 兆と報道により幅 | — | https://techcrunch.com/2026/10/28/microsoft-recorded-10-billion-in-revenue-from-openai/ | 2026-10-28 | 二次 |
| O4 | (分析材料)11/14〜12/6 の OpenAI の動き | 分析材料 | 11/17 GPT-6.2 発売、12/1 FT(調達縮小・IPO 2027年上期)、12/3 WSJ(年換算売上横ばい)、12/4 AI関連株急落 | — | https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html | 2026-12-04 | 二次 |

## AN1: 上場日・ティッカー・仮条件・発行条件

### Takeaway
11/13 時点の主張(11/19 上場予定、ANT、仮条件 $70–78)は SEC 提出書類と証券会社公式発表で裏付けられ、正確。「$70–80」の撤回は 11/9 の銀行宛メールの話で、正式に提出された仮条件 $70–78 が撤回・改定された事実はない。最終的には仮条件を上回る $83 で決まり、株数も増えた。

### Cited Findings
- EDGAR の提出履歴: S-1(2026-10-26)、S-1/A(11-02、11-10、11-17)、FWP(11-12 に5本、11-18、11-19)、8-A12B(11-17)、EFFECT(11-18)、S-1MEF(11-18)、424B4(11-19)、8-K(11-25)、Form 4(11-23、12-01)。10-Q と決算 8-K は 12/6 時点でなし。【開封】— [SEC EDGAR 提出一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0002130357&type=&dateb=&owner=include&count=40)(閲覧 2026-12-06、一次)
- 仮条件ベースの条件(11/17 付): 仮条件 US$70.00〜78.00(中間 $74.00)、新株 801,351,354 株 + 売出 23,648,646 株 = 825,000,000 株、追加オプション最大 123,750,000 株(合計 948,750,000 株)、Nasdaq Global Select Market 上場承認済み、同時私募 Class N 約 $26.0B(Google、NVIDIA、AMD、Broadcom、Micron、Microsoft、TSMC Partners、IPO 価格で購入)、取締役等による最大 $303M の購入意向(拘束力なし)。【開封】— [SEC FWP 日本向け目論見書英訳](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm)(2026-11-17 付、11-18 提出、一次)
- 同 FWP は 11/17 提出の S-1/A 第3号と同日付で、仮条件は $70–78 のまま。つまり 11/10 の設定から条件決定まで仮条件の改定はなかった。【開封】— 同上
- ティッカー「ANT」、上場日(予定)米国時間 11/19、仮条件 1 株 $70〜78。【開封】— [SBI証券 プレスリリース](https://search.sbisec.co.jp/v2/popwin/info/home/irpress/home_prestory261112_010830.pdf)(2026-11-12、一次)
- 「$70–80」の件: Reuters 報道として、Anthropic は 11/9(月)に銀行宛メールで $70–80・867M 株(最大 $69.3B 調達)と伝えた後に撤回し、正しい条件を近く示すとした。【開封】— [Stocktwits](https://stocktwits.com/news-articles/markets/equity/anthropic-retracts-reported-70-80-ipo-price-range-says-pricing-update-is-coming-listing-expected-next-week/cNGud3sR970)(2026-11-09、二次)。約 80 分で「不正確」として撤回、11/10 に $70–78・825M 株で再提出との報道。【検索】— [FinanceFeeds](https://financefeeds.com/anthropic-pulls-ipo-pricing-details/)、[24/7 Wall St.](https://247wallst.com/investing/2026/11/10/anthropic-retracts-its-70-to-80-ipo-price-range-hours-after-it-leaked/)(2026-11-10、二次)
- 引受団(プライシング FWP): 主幹事 Goldman Sachs、Morgan Stanley。ブックランナー J.P. Morgan、Citigroup、Barclays、Wells Fargo、BofA、Deutsche Bank、RBC、UBS。コ・マネージャー 12 社(BMO、BNP Paribas、Credit Agricole、Jefferies、Mizuho、MUFG、TD、BTIG、Cantor Fitzgerald、Capital One、Macquarie、SG。1 回目の読み取りでは「11 社」と要約されたが、列挙では 12 社)。【開封】— [SEC FWP プライシング](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm)(2026-11-18 付、一次)
- 前任者ノート由来(当方未再確認): 11/10 の S-1/A の登録料表は最大単価 $78.00、登録株数 935,929,488 株。— [S-1/A 11-10 提出インデックス](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/0001628280-26-072484-index.htm)(2026-11-10、一次)

### Inferences
- Stocktwits の見出し「$70–80 の撤回」は、正式な仮条件の撤回ではなく、提出前に出回った数字の訂正を指す。PDF の「$70–78」は訂正後の正式な数字。
- 825M 株のうち売出は 2.9%で、ほぼ全量が新株発行(一次売出比率が低い資金調達型 IPO)。

### Gaps
- 424B4 本体と 11/10 の S-1/A 本体は容量超過で未開封。登録株数 935,929,488 株と 825M+123.75M=948.75M 株の差は説明できていない。
- Reuters の原記事は未開封(Stocktwits 経由)。

## AN2: 日本の個人投資家向け募集(SBI証券・楽天証券ほか)

### Takeaway
主張は正確。SBI証券と楽天証券は抽選方式で申込みを受け付けており、ほかに みずほ証券(国内主幹事)と三菱UFJモルガン・スタンレー証券も取り扱った。配分結果の公式な数字は見つからない。

### Cited Findings
- SBI証券: 購入申込期間 2026-11-11(水)〜11-18(水)10:59(日本時間)、決済は外貨(米ドル)のみ、預り区分は特定・一般・NISA 成長投資枠、抽選結果公表 11/19、購入手数料無料、SBIハイパー預金残高 10 万円以上で当選確率アップ。【開封】— [SBI証券 プレスリリース](https://search.sbisec.co.jp/v2/popwin/info/home/irpress/home_prestory261112_010830.pdf)(2026-11-12、一次)
- 楽天証券: ブックビルディング期間 2026-11-12(木)〜11-19(木)2:00、円貨決済・外貨決済、抽選日 11/19(結果発表 9:30 以降)、当選株式の資産反映 11/19 17:00 以降、上場日 11/19 予定・Nasdaq・ANT。申込時点で購入資金不要、抽選時に買付可能額が不足すればその範囲内の株数で抽選。【開封】— [楽天証券 お知らせ](https://www.rakuten-sec.co.jp/web/info/info20261102-02.html)(2026-11-19 更新、一次)
- 楽天証券は 11/4 に取扱い決定を発表(その時点で上場日・仮条件は未定)。対象は総合口座(未成年含む、法人口座は対象外)、特定・一般・NISA 成長投資枠。【開封】— [楽天証券 プレスリリース](https://www.rakuten-sec.co.jp/web/company/newsrelease/pdf/press2026110401.pdf)(2026-11-04、一次)
- SEC 提出の日本向け目論見書英訳: 日本国内の取扱いは みずほ証券(国内募集の主幹事)、三菱UFJモルガン・スタンレー証券、SBI証券、楽天証券、機関投資家向けに ゴールドマン・サックス証券 と モルガン・スタンレーMUFG証券。日本では引受けは行われず「取扱い」。日本向け株数 38,461,539〜50,000,000 株(US$3.0〜3.5B)、申込単位 1 株、需要申告は 11/11 から。みずほ証券のネット抽選申込は 11/18 10:00 まで、SBI証券は 11/18 10:59 まで(超過時抽選、結果 11/19 9:30 まで)、楽天証券は 11/19 2:00 まで(抽選、円または米ドル)。円換算は ¥157.97/US$(2026-10-01)。【開封】— [SEC FWP 日本向け目論見書英訳](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm)(2026-11-17 付、一次)
- みずほ証券: 抽選参加(購入)申込期間 2026-11-12(木)〜11-18(水)10:00。【検索】— [みずほ証券 アンソロピック上場のご案内](https://info.www.mizuho-sc.com/product/stock/ipo/ant.html)(公式、403 で未開封)
- 個人ブログの体験記(参考): SBI証券 落選(約 40 株申込)、みずほ証券 落選(100 株申込、円決済、ネット倶楽部は最大 1 万名への配分予定)、楽天証券 47 株当選(約 250 株申込)、公開価格 $83。【開封】— [くきの楽しい投資生活](https://investor-kzo.com/ipo/ipo-20261119/)(2026-11-20、二次・個人)
- 前任者ノートの Business Insider Japan 記事(11/12 更新)は楽天証券の期間を「11/11〜11/18 10:59」としていたが、楽天証券公式は 11/12〜11/19 2:00。公式を採用。— [Business Insider Japan](https://www.businessinsider.jp/article/2611-anthropic-ipo-guide/)(2026-11-12、二次、今回は未再開封)

### Inferences
- 日本向け枠は IPO 全体(980M 株)の約 4〜5% にあたる。個人ブログの 1 例では楽天証券の配分率は約 2 割だが、標本 1 件で一般化できない。

### Gaps
- 各社の当選倍率・配分株数の公式公表は見つからなかった(検索と公式ページ確認のみ)。みずほ証券の公式ページは 403 で開けなかった。

## AN3: 想定時価総額・ランレート売上・倍率

### Takeaway
ランレート $81B(2026-10-31)は目論見書の数字そのもの。「最大 $1.4 兆」「約 17 倍」は完全希薄化ベース × 仮条件上限の計算として成り立つが、発行済株式ベースでは約 $1.0 兆・約 12.6 倍で、どちらの株数かを明示しないと誤解を招く。

### Cited Findings
- Run-Rate Revenue は「2026-10-31 時点で約 $81B、9/30 から $10B 増」。営業指標であり GAAP 売上の代替でも将来売上の予測でもない、と注記。【開封】— [SEC FWP 日本向け目論見書英訳](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm)(2026-11-17 付、一次)
- 定義(要約モデル経由の要旨、逐語ではない): (i) 測定日時点の直近 28 日間の従量課金収入 × 13 と、(ii) 月額サブスクリプション料金の合計 × 12 の和。【開封】— 同上
- 株数(2026-09-30 時点、優先株・転換社債の転換後のプロフォーマ): Class A 6,626,640,437 株、Class N 5,307,329,452 株、Class T 1 株、Class F 1 株。仮条件中間 $74 前提の上場後は Class A 7,427,991,791 株、Class N 5,658,680,800 株(私募 351,351,348 株を含む)。【開封】— 同上
- 希薄化要素: オプション 1,774,342,693 株(加重平均行使価格 $2.91)、RSU 1,127,993,950 株、9/30 以降に承認された RSU 47,041,287 株、Amazon の残存転換社債から発行されうる Class N 1,563,617,444 株。Public Benefit Fund への 846,840,960 株は「2026-06-30 時点の完全希薄化株数の 5%」(= 約 16.9B 株)。【開封】— 同上
- 最終条件: 会社 956,351,354 株 + 売出 23,648,646 株 = 980,000,000 株、$83.00、オプション 147,000,000 株(全量新株)、私募 313,253,007 株。【開封】— [SEC FWP プライシング](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm)(2026-11-18 付、一次)
- 報道の評価額: 公開価格で約 $1.5 兆(CNBC は「完全希薄化で約 $1.5 兆」)。初日終値 $97 で「$1.8 兆弱」、RSU・転換社債による希薄化を除くと約 $1.3 兆。【開封】— [CNBC](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)(2026-12-04)、[Fortune](https://fortune.com/2026/11/19/anthropic-ipo-first-day-trading-nasdaq-record-valuation/)(2026-11-19、二次)
- 11/9 時点で「想定評価額 約 $1.4 兆」との試算が流通(Futurum Equities の Shay Boloor 氏の計算)。【開封】— [Stocktwits](https://stocktwits.com/news-articles/markets/equity/anthropic-retracts-reported-70-80-ipo-price-range-says-pricing-update-is-coming-listing-expected-next-week/cNGud3sR970)(2026-11-09、二次)

### Inferences
当方試算(上記の一次データから計算。私募株数は $26.0B ÷ 価格、追加オプションは仮条件段階では除外、最終条件では全量行使を反映。完全希薄化 = 発行済 + オプション + RSU + 9/30 後 RSU + Amazon 残存社債 = +4,512,995,374 株)。

| 価格 | 発行済株数 | 時価総額(発行済) | 完全希薄化株数 | 時価総額(完全希薄化) | ÷ランレート $81B(発行済 / 完全希薄化) |
|---|---:|---:|---:|---:|---:|
| $70(下限) | 13,106.7M | $917.5B | 17,619.7M | $1,233.4B | 11.3x / 15.2x |
| $74(中間) | 13,086.7M | $968.4B | 17,599.7M | $1,302.4B | 12.0x / 16.1x |
| $78(上限) | 13,068.7M | $1,019.4B | 17,581.6M | $1,371.4B | 12.6x / 16.9x |
| $83(公開価格、オプション行使後) | 13,350.6M | $1,108.1B | 17,863.6M | $1,482.7B | 13.7x / 18.3x |
| $97.17(11/19 終値) | 13,350.6M | $1,297.3B | 17,863.6M | $1,735.8B | 16.0x / 21.4x |
| $126.00(12/4 終値) | 13,350.6M | $1,682.2B | 17,863.6M | $2,250.8B | 20.8x / 27.8x |

- 検算: オプション行使前の発行済 13,203.6M 株に対し Amazon 1,920,511,218 株 = 14.5%、Google(1,654,463,134 + $10B ÷ $83)= 13.4% で、報道の最終目論見書の数字(14.6%・13.4%、約 132 億株)と一致する。
- 報道の「$1.5 兆 @ $83」から逆算した完全希薄化株数は約 18.1B 株で、当方試算(17.86B 株)より約 1% 多い。$126 では約 $2.25〜2.28 兆の幅で見るのが妥当。
- 直近 12 か月の GAAP 売上は $35,282M(2025 年通期 4,585 − 9M 2025 2,545 + 9M 2026 33,242)。上限 $78・完全希薄化なら実績 PSR は約 39 倍、Q3 年率($17.0B × 4 = $67.8B)に対しては約 20 倍。「17 倍」はランレートに対する倍率である。

### Gaps
- 完全希薄化株数の会社公表値(424B4 の記載)は未確認。Amazon 社債の保有上限、Google・Broadcom 向け社債枠、将来の Public Benefit 追加発行(株価 50% 上昇ごとに最大 2%)は試算に入れていない。
- ランレート定義の逐語引用は取得できなかった(要約のみ)。

## AN4: 2026年1–9月の業績

### Takeaway
売上・営業損失・前年同期・直近四半期の 4 つの数字はすべて目論見書と一致。営業損益はほぼ均衡だが、純損失は転換社債等の公正価値変動で $104B と巨額。売上総利益・フリーキャッシュフローという開示項目はない。

### Cited Findings
(すべて【開封】— [SEC FWP 日本向け目論見書英訳](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm)、2026-11-17 付、一次。単位 百万ドル)

| 項目 | 2023 | 2024 | 2025 | 9M 2025 | 9M 2026 |
|---|---:|---:|---:|---:|---:|
| 売上 | 41 | 386 | 4,585 | 2,545 | 33,242 |
| Compute and infrastructure 費用 | 433 | 2,522 | 7,326 | 4,381 | 18,808 |
| 人件費(株式報酬を含む) | 95 | 454 | 1,839 | 1,027 | 4,863 |
| うち株式報酬 | 29 | 192 | 約1,200 | 591 | 約3,300 |
| 営業損失 | — | (2,980) | (8,060) | (5,224) | (1,260) |
| 調整後営業損益(非GAAP) | (522) | (2,788) | (4,854) | (3,133) | 4,081 |
| 利息収入 | 69 | 106 | 431 | 239 | 2,359 |
| 転換社債・デリバティブ・SAFE の公正価値変動 | (1,045) | (5,434) | (34,308) | (20,107) | (94,324) |
| その他損益 | (2) | — | (8) | (3) | (10,397) |
| 純損失 | 約(1,500) | (8,309) | (41,965) | (25,107) | (104,039) |
| 営業CF | (1,627) | (5,692) | (2,637) | (2,024) | 6,569 |
| 投資CF | (2) | (22) | (3,077) | (2,007) | (36,546) |
| 財務CF | — | 7,248 | 19,960 | 18,508 | 110,735 |

- Q3 2026(7–9月): 売上 $17.0B(前年同期 $1.4B、+1,127%)、営業損失 $567M(前年同期 $3.1B)、営業利益率 (3)%、調整後営業利益 $2.5B(利益率 15%)。Q2 2026 は営業利益 $974M、調整後営業利益 $2.2B(利益率 19%)。
- 9M 2026 の売上成長率は前年同期比 +1,206%。四半期の前期比成長率は Q4 2025 +48%、Q1 2026 +132%。
- 2025 年には Bartz 著作権訴訟の和解費用 $1,500M を計上。寄付マッチング費用は 9M 2026 で $2.1B(営業費用の約 6%)。
- 貸借対照表(2026-09-30): 現金同等物 $95.6B、短期投資 $36.3B、総資産 $154,320M、総負債 $146,683M、償還可能転換優先株 $157,510M、株主資本 ($149,873M)。プロフォーマ後は株主資本 +$23,449M、IPO 調整後 +$108,089M($74 前提)。流動性 $146.6B(信用枠 $14.8B を含む)、有利子負債 $6.2B。
- 1 株当たり純損失 9M 2026 $(50.10)。
- 二次情報: Q3 2026 売上 $16,962M、Q3 純損失 約 $23.3B、Q2 売上 約 $11.6B(成長率からの導出)。【開封】— [sec-api.io](https://sec-api.io/insights/anthropic-ant-s-1-and-s-1-a-ipo-filings-analysis-q3-2026-revenue-17-0bn-and-895bn-compute-commitments)(2026-11-05、二次)

### Inferences
- 損益計算書に「売上原価」「売上総利益」はない。Compute and infrastructure 費用(学習用計算資源を含むため純粋な原価ではない)を売上で割ると、2024 年 653%、2025 年 160%、9M 2025 172%、9M 2026 56.6%。売上からこの費用を引いた比率は 9M 2026 で 43.4%。
- 四半期売上の導出値: Q4 2025 約 $2.04B(4,585 − 2,545)、Q1 2026 約 $4.7B、Q2 2026 約 $11.6B、Q3 2026 約 $17.0B。前期比成長は +132% → +144% → +47% と鈍化。
- 純損失 $104B の 9 割は公正価値変動(非現金)で、転換後は発生しなくなる性質のもの。事業の採算は営業損益(▲$1.3B)と営業CF(+$6.6B)で見るのが適切。
- 営業CF は黒字だが、投資CF ▲$36.5B の内訳(短期投資の取得と設備投資の区分)が不明なため、フリーキャッシュフローは算出できない。

### Gaps
- 設備投資額・フリーキャッシュフロー、四半期別の損益表、キャッシュフロー計算書の明細は未取得(英訳 FWP のテキストが MD&A 途中で切れ、424B4 は容量超過)。

## AN5: 目論見書に基づく分析材料

### Takeaway
売上の 8 割は従量課金、4 割強はクラウド事業者経由で、計算資源への支払い約束は約 $900.9B と年率売上の 10 倍超。議決権は創業者 LLC(Class F、50.1%)と Long-Term Benefit Trust(取締役会の過半を選任)に集中し、Amazon・Google は合計約 28% を無議決権株で持つ。

### Cited Findings
(特記なき限り【開封】— [SEC FWP 日本向け目論見書英訳](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm)、2026-11-17 付、一次)

売上構成・顧客
- 従量課金(consumption-based): 2024 年 $288M(75%)、2025 年 $3.8B(83%)、9M 2026 $26.3B(79%)。サブスクリプション: $98M(25%)、$789M(17%)、$6.9B(21%)。
- クラウド事業者(CSP)マーケットプレイス経由の売上比率: 2023 年 11%、2024 年 32%、2025 年 47%、9M 2026 44%。売掛金に占める比率は 2026-09-30 で 52%。
- 9M 2026 で売上の 10% を超える単一顧客はなし。上位 5 顧客で約 25%。Q3 2026 は上位 5 顧客以外が約 79%(Q1 2026 は約 64%)。
- 直近 12 か月売上 $100K 以上の顧客: 約 20(2023)→ 約 200(2024)→ 約 1,500(2025)→ 11,900 超(2026-09-30)、これらで直近 12 か月売上の 74%。$1M 以上 1,900 超、$10M 以上 約 250。Net Revenue Retention 約 900%。
- 利用規約違反顧客からの売上が 9M 2026 売上の約 5〜7%。政府機関向けは各期 2% 未満。従業員 約 5,300 人、1 人当たり直近 12 か月売上 $6.6M 超。
- Claude Code 単体の売上・ランレートは開示なし(Enterprise 利用者のうち Claude Code 利用の上位 5% は、非利用者平均(月 $75 未満)の約 20 倍を支出、との記述のみ)。
- 米国売上比率 71%(9M 2026)。【開封】— [sec-api.io](https://sec-api.io/insights/anthropic-ant-s-1-and-s-1-a-ipo-filings-analysis-q3-2026-revenue-17-0bn-and-895bn-compute-commitments)(2026-11-05、二次)

計算資源コミットメント
- 購入契約・リースの総額 約 $900.9B(ほぼ全額が計算資源・インフラ)。うち約 $451.6B が 2030-12-31 まで、約 $70.7B が 2026-09-30 から 12 か月以内、残りの大半は 2031〜2045 年。
- Broadcom との 2026 年リース契約: 5 年間で賃料 約 $125.2B(利息除く)。Broadcom(Infrastructure Partner 2026 NPA)向けに最大 $42.0B の転換社債枠(未発行)。Google 2026 NPA(2026 年 5 月)。社債による資金調達枠は合計最大 $77.0B、株式コミットメント最大 $5.0B。
- 相手先別の金額は総額内訳として開示されていない。名前が挙がるのは AWS(Trainium)、Google と Broadcom(TPU)、NVIDIA(Microsoft、SpaceXAI、Nscale、Lambda 経由)、AMD(Instinct MI450、Helios)、Fluidstack(データセンター)。
- 二次情報(S-1/A 第1号ベース): 総額 約 $895.4B、うち $213.8B は解約権または条件付き、Google の最低支出 $114.5〜121.3B、Microsoft との契約は 2033 年 5〜6 月まで、9/30 以降の新規契約 約 $100.2B。【開封】— [sec-api.io](https://sec-api.io/insights/anthropic-ant-s-1-and-s-1-a-ipo-filings-analysis-q3-2026-revenue-17-0bn-and-895bn-compute-commitments)(2026-11-05、二次)

株式の種類・支配
- Class A(1 株 1 議決権、上場株)、Class N(議決権なし、第三者への売却等で Class A に転換)、Class T(1 株、Long-Term Benefit Trust 保有、経済的権利なし、取締役会の過半を占める Class T 取締役を選解任)、Class F(1 株、Anthropic Founders, LLC 保有、Class T 取締役選任以外の事項で総議決権の 50.1%、転換不可)。
- 共同創業者 7 名の議決権は Founder LLC を除くと約 11.2%、含めると約 61.3%(上場後、9/30 時点の保有ベース)。創業者は個人持分の 80% を慈善に充てると誓約。
- Class F の 1 株は 11/20 に Founder LLC へ $7.00 で発行。【開封】— [SEC 8-K](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm)(2026-11-25 提出、一次)
- Public Benefit Fund に Class N 846,840,960 株(完全希薄化の 5%)を拠出。株価が前回基準から 50% 上がるごとに最大 2% の追加発行が可能。

大株主
- Amazon: Class N 1,920,511,218 株(上場前後で不変)+ 残存転換社債から 1,563,617,444 株。Google: 上場前 1,654,463,134 株、上場後 1,789,598,269 株($74 前提、私募で $10B 分を取得)。
- 最終目論見書ベースで Amazon 14.6%、Google 13.4%(約 132 億株に対して)。Amazon の社債が上限なしで全転換されると 23.8%。【検索(要約のみ、どの記事の記述かは特定できず)】— [Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/amazon-google-own-nearly-30-164417303.html)ほか(2026-11-19 頃、二次)。訂正届出書段階では 14.7% / 13.7%。【開封】— [Yahoo Finance(Gadget Review 転載)](https://finance.yahoo.com/technology/ai/articles/amazon-google-own-28-anthropic-192818744.html)(2026-11-17、二次)

ロックアップ(条件決定日 2026-11-18 起点)
- 会社: Q1 2027 決算発表後 2 営業日目、または 180 日目(2027-05-17)のいずれか早い時点まで。
- 創業者以外の役員・従業員等: 上場翌営業日から保有の最大 10%、2026 年度決算発表後 2 営業日目から追加 35%、残りは Q1 2027 決算後または 180 日目。
- その他の一部株主: 27 日後(2026-12-15)と 48 日後(2027-01-05)に各 6.0%、62 日後(01-19)と 76 日後(02-02)に各 7.0%、2026 年度決算後に 12.5%、以後 9.5% ずつ、最終は Q1 2027 決算後または 180 日目。
- 完全希薄化の 0.5% 超を持つ株主: 同じ日程でより小刻み(1.8%、2.1%、3.75%、2.85%、4.2%、5.6%、7.0%、6.3%)、最終は Q3 2027 決算発表後 2 営業日目または 365 日目(2027-11-18)。
- 共同創業者: Q1 2027 決算後または 180 日目から最大 29%、残りは Q3 2027 決算後または 365 日目。
- 上場翌営業日に最大 3.15 億株、その後も最大 34 億株が段階的に売却可能になる。同時私募の取得者(Google、NVIDIA 等)にはロックアップなし。主幹事は任意に解除可能。

株式報酬・希薄化
- RSU の未認識費用 $24.1B(約 2.0 年で認識)、その他 $2.1B。上場時に RSU 関連で累計 $8.2B を一括計上(9/30 に上場したと仮定した場合)。9/30 以降承認の RSU 47,041,287 株は約 $3.5B($74 前提、約 3.8 年)。RSU 決済の源泉税に手取金から約 $3.8B を充当。

主なリスク要因(見出し)
- 限られた数の CSP・サプライヤーへの依存(Amazon、Google、Microsoft が計算基盤の大部分を提供)。チップ・メモリ・電力の供給制約。多額の債務と固定的な計算資源契約。純損失の継続。競争の激化と価格体系の変更。著作権法理の不確実性(Bartz 和解 $1.5B)。輸出規制(2026 年 6 月に米商務省が Fable 5・Mythos 5 に全世界向け輸出規制、同社は両モデルを全顧客に対し停止)。国防権限法上の供給網リスク指定をめぐる訴訟(2026-09-25 に D.C. 巡回区で 2 対 1 の敗訴、大法廷再審理を請求中)。FTC の民事調査要求(2026 年 10 月)。議決権構造により Class A 株主は重要事項に影響を及ぼせない。

### Inferences
- コミットメント $900.9B は 10 月末ランレート $81B の約 11 倍、12 か月以内支払分 $70.7B だけで Q3 年率売上($67.8B)を上回る。HSBC が指摘する「需要が鈍れば固定的な計算費用が価値を毀損する」リスクの根拠になる数字。
- 私募の買い手 7 社(半導体・クラウド)は同時に Anthropic の主要な仕入先で、資金が循環する構図。しかも私募株はロックアップ対象外。

### Gaps
- API とアプリ別、Claude Code の売上は非開示。相手先別コミットメントの最終版の数字、5% 超株主の全一覧は未取得。

## AN6: 上場後の事実(11/14 以降)

### Takeaway
11/18 に $83 で決定し、総調達額は私募を含め約 $119.5B と過去最大。株価は初日 $97.17、11/24〜25 に公開価格割れ、その後 Nasdaq-100 採用決定などで 12/4 に $126.00(公開価格比 +52%)。上場後の業績開示はまだない。

### Cited Findings
- 条件決定 11/18、取引開始 11/19、決済 11/20。公開価格 $83.00、引受価格 $82.43878(引受手数料 $0.56122/株、オプション株は手数料なし)。【開封】— [SEC FWP プライシング](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074937/anthropicpbc-fwppricing.htm)(2026-11-18 付、一次)
- 11/20 クロージング。IPO 合計 1,127,000,000 株(会社 1,103,351,354 株、売出 23,648,646 株)、追加オプション 147,000,000 株は全量行使。同時私募 Class N 313,253,007 株(約 $26.0B)。売出分と私募を含む総額は約 $119.5B(手数料・費用控除前)。米国のほか豪州、カナダ、EEA の一部、日本、スイス、英国で公募。【開封】— [SEC 8-K](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm)(2026-11-25 提出、一次)
- 増額: 825M 株 → 980M 株。S-1MEF で 178,250,000 株(うちオプション 23,250,000 株)を追加登録。【開封】— [SEC S-1MEF](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074904/anthropic-sx1mef.htm)(2026-11-18、一次)、[Fortune](https://fortune.com/2026/11/19/anthropic-ipo-first-day-trading-nasdaq-record-valuation/)(2026-11-19、二次)
- 需要は最大 7 倍の応募超過、機関投資家の注文は約半分のみ充足、約 20% を個人向けに確保。【開封】— [Fortune](https://fortune.com/2026/11/19/anthropic-ipo-first-day-trading-nasdaq-record-valuation/)(2026-11-19、二次)
- 初日(11/19): 始値 $111.50(+34.3%)、高値 $115.10、出来高 8.57 億株超、終値 $97.17(+17.1%)。【開封】— [BNN Bloomberg](https://www.bnnbloomberg.ca/business/company-news/2026/11/19/anthropic-set-to-begin-trading-as-a-us15-trillion-company-in-the-biggest-ipo-on-record/)(2026-11-19)、[TipRanks(Yahoo 転載)](https://finance.yahoo.com/markets/stocks/articles/anthropic-stock-ant-back-above-211900077.html)(2026-11-30、二次)。安値 $92.72、初値成立 11:48 頃(米東部時間)。【検索】— [Yahoo Finance ライブ](https://finance.yahoo.com/technology/live/anthropic-ipo-live-company-said-to-price-stock-at-83-begin-trading-thursday-212656452.html)ほか(二次)
- 終値推移(Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md): 11/19 97.17 → 11/20 88.91 → 11/23 87.64 → 11/24 81.91 → 11/25 82.79 → 11/27 91.88 → 11/30 106.45 → 12/1 110.76 → 12/2 111.78 → 12/3 121.04 → 12/4 126.00。終値の安値は 11/24 の $81.91、公開価格割れの終値は 11/24 と 11/25 の 2 日。
- Nasdaq は 12/3 に、Anthropic を Fast Entry 規定で Nasdaq-100 に採用すると発表。発効は 12/21(月)の取引開始前、年次入替えの全体結果は 12/11(金)引け後に公表。【開封】— [Nasdaq プレスリリース(GlobeNewswire、Yahoo 掲載)](https://finance.yahoo.com/markets/stocks/articles/anthropic-pbc-join-nasdaq-100-010000958.html)(2026-12-03、一次)
- 12/3 は +8% の $121.04、Nasdaq-100 連動資産は $800B 超。【開封】— [CNBC](https://www.cnbc.com/2026/12/03/anthropic-will-join-the-nasdaq-100-on-dec-21.html)(2026-12-03、二次)。JPMorgan は指数連動ファンドの買い需要を約 $12.7B と推計。【検索】— [Quartz](https://qz.com/anthropic-nasdaq-100-fast-entry-passive-buying-120426)ほか(二次)
- 12/4 は OpenAI の売上減速報道で AI 関連株が急落する中、Anthropic は +4.1%。【開封】— [CNBC](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)(2026-12-04、二次)
- アナリスト: 12/1 に Dan Ives(Yorkville Ives)Outperform・目標 $120、Baird Outperform・$125、HSBC Hold・$90(需要鈍化シナリオ $37、売上拡大シナリオ $173)、CLSA Hold・$105。【開封】— [Chip Dispatch](https://chipdispatch.com/articles/ives-starts-anthropic-at-outperform-120-target-as-revenue-run-rate-hits-81-billi)(2026-12-01、二次)。初日に Wolfe Research、Citizens、Melius Research が買いで開始。【開封】— Fortune(同上)。11/30 時点の TipRanks 集計は買い 10・中立 1、平均目標 $150.50。【開封】— TipRanks(同上)
- 引受証券会社のアナリストの沈黙期間は 12/14 に明ける見込み(慣行の 25 日)。12/15 に最初のロックアップ解除(最大 3.03 億株)。初回決算は 2 月下旬〜3 月上旬。【開封】— TipRanks(同上、二次)。MarketBeat は沈黙期間明けを 12/29 と記載(食い違い)。【検索】— [MarketBeat](https://www.marketbeat.com/stocks/NASDAQ/ANT/)
- 上場後の会社発表の業績更新はなし。GF Securities の Jeff Pu 氏は 11 月のランレートを約 $89.1B、Q4 2026 売上を約 $21.8B と推計(会社公表値ではない)。【検索】— [FourWeekMBA](https://fourweekmba.com/ai-analyst-sees-anthropics-run-rate-near-89b-in-november/)ほか(二次)
- S&P 500 は上場後 12 か月と GAAP 黒字(直近四半期および直近 4 四半期合計)が要件で、早くても 2027 年 11 月以降。【検索】— [Motley Fool](https://www.fool.com/investing/2026/11/17/will-your-s-and-p-500-index-fund-be-forced-to-buy-anthropic-here-s-what-the-rules-say/)(2026-11-17、二次)

### Inferences
- 時価総額(当方試算、AN3 の表): 公開価格 $83 で発行済 $1,108.1B / 完全希薄化 $1,482.7B。12/4 終値 $126.00 で発行済 $1,682.2B / 完全希薄化 $2,250.8B(報道の株数なら約 $2.28 兆)。ランレート $81B に対し 20.8 倍 / 27.8 倍。アナリスト推計の 11 月ランレート $89.1B を使うと完全希薄化で約 25 倍。
- 会社の調達額(手取り前): IPO 新株 1,103,351,354 株 × $83 = $91.6B、私募 $26.0B、計 $117.6B。売出株主分は $1.96B。
- ロックアップの暦日(当方計算): 27 日後 2026-12-15、48 日後 2027-01-05、62 日後 01-19、76 日後 02-02、180 日後 2027-05-17、365 日後 2027-11-18。決算発表連動の解除日は発表日未定のため確定しない。
- 11/13 から 12/4 にかけ、PDF が示した上限評価額($1.4 兆・17 倍)に対し株価は $78 → $126 と 62% 上にあり、倍率は約 28 倍(完全希薄化)まで切り上がった。

### Gaps
- 検索要約に「月曜の終値 $100.76」「水曜に安値 $73.85」という記述があったが、price_data.md の終値(11/30 $106.45)や Chip Dispatch の記述と合わず、採用していない。日中安値は未確認。
- 引受証券会社のカバレッジ開始(12/14 以降)と Nasdaq-100 の除外銘柄は未発表。

## O1: OpenAI 2026年7–9月の売上と調整後営業損失

### Takeaway
数字は WSJ 報道(投資家向け内部資料に基づく、11/10〜11 頃)と一致し、「報道ベース」という但し書き付きで正確。監査済みの公表値ではなく、株式報酬 $2.6B を除いた調整後の数字である。

### Cited Findings
- Q3 2026 売上 約 $10B(前四半期比 約 +50%)、営業損失 約 $10.9B(WSJ)。【開封】— [Dealroom News](https://dealroom.co/news/172395-openai-raises-15b-at-a-1-25t-valuation-half-its-original-target-as-it-br/)(2026-11-12、二次)
- 売上 約 $10B(+50% 近く)、営業損失 約 $10.9B(Q2 約 $10.1B)、調整後営業利益率 約 −109%(Q2 約 −150%)。【開封】— [KnowFlow Hub](https://www.knowflowhub.com/en/content/news/2026-11-14/openai-15-billion-round-1-25-trillion-pre-money-2026-11-13)(2026-11-14、二次)
- 「OpenAI の売上は 2026 年第 3 四半期に US$10 billion に達した」。【開封(冒頭のみ、以降有料)】— [DIGITIMES](https://www.digitimes.com/news/a20261111PD256/openai-revenue-2026-loss-growth.html)(2026-11-11、二次)
- Q2 売上 約 $6.7B、調整計算は四半期の株式報酬 $2.6B を除外、Q3 に法人向けが個人向けサブスクを抜いて最大の収益源に。【検索】— [Forbes](https://www.forbes.com/sites/jonmarkman/2026/11/11/openai-revenue-hits-10-billion-in-q3-as-loss-per-dollar-falls-to-109/)(2026-11-11)、[Bloomberg Government 転載](https://news.bgov.com/private-equity/openai-third-quarter-revenue-soars-nearly-50-to-10-billion)(二次)
- 12/1 の FT 報道: 株式報酬を含む Q3 営業損失は約 $13.5B(Anthropic の同期は $567M)。【開封】— [CoinDesk](https://www.coindesk.com/markets/2026/12/01/openai-struggles-to-close-usd20-billion-round-after-cutting-valuation)(2026-12-01、二次)

### Inferences
- $10.9B + 株式報酬 $2.6B = $13.5B で、WSJ と FT の数字は整合する。
- Anthropic の Q3(売上 $17.0B、GAAP 営業損失 $0.57B、調整後営業利益 $2.5B)と比べると、OpenAI は売上が約 6 割で損失は 20 倍規模。ただし OpenAI の数字は非公開資料の報道で、調整項目の定義も異なる。

### Gaps
- WSJ 原記事は未開封で、掲載日(11/10 か 11/11 か)は確定できていない。OpenAI は数字を公式に確認していない。

## O2: OpenAI の IPO 時期・評価額・年換算売上・倍率

### Takeaway
11/13 時点で、IPO は 2027 年見込み、評価額 $1.25 兆(資金調達ラウンドの pre-money)、9 月の年換算売上 約 $50B はいずれも報道で裏付けられる。ただし「EV」は不正確な呼び方で、$50B は以前報じられた約 $70B から下方修正された数字である。

### Cited Findings
- CNBC(David Faber、11/12): OpenAI は $1.25 兆の評価額で $15B を調達(未クローズ)。当初は最大 $30B を $1.4 兆で募集。2027 年に見込まれる IPO までのつなぎ。3 月のラウンドは $122B を $852B の評価額で調達。【開封】— [Dealroom News](https://dealroom.co/news/172395-openai-raises-15b-at-a-1-25t-valuation-half-its-original-target-as-it-br/)(2026-11-12、二次)
- $1.25 兆は pre-money。【開封】— [KnowFlow Hub](https://www.knowflowhub.com/en/content/news/2026-11-14/openai-15-billion-round-1-25-trillion-pre-money-2026-11-13)(2026-11-14、二次)
- Bloomberg(11/6)見出し「OpenAI Completes $11 Billion Portion of Funding at $1.25 Trillion Value」。【検索、本文 403】— [Bloomberg](https://www.bloomberg.com/news/articles/2026-11-06/openai-completes-11-billion-portion-of-funding-at-1-25-trillion-value)(2026-11-06、二次)
- 年換算売上: OpenAI は投資家に 9 月の年換算売上を約 $50B と伝えた。以前は別の場で約 $70B に近づいていると示唆。差は主に Anthropic と直接比較できる数字にしようとしたことによる(Anthropic はクラウド提携先経由の売上を含め、OpenAI は含めない)。FT が最初に報道。【検索、本文 503】— [Reuters(US News 掲載)](https://money.usnews.com/investing/news/articles/2026-10-08/openais-annualized-revenue-20-billion-less-than-previously-signaled-ft-reports)(2026-10-08、二次)。Axios は 9/29 に「年間経常収益が $70B に近づく」と報道。【検索、本文 403】— [Axios](https://axios.com/2026/09/29/scoop-openais-annual-recurring-revenue-nears-70b)(2026-09-29、二次)
- CNBC(12/4)も「9 月末の数字は約 $50B で、広く報じられていた $68B を下回る」と記載。【開封】— [CNBC](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)(2026-12-04、二次)
- IPO 時期: OpenAI は 2026 年 6 月に非公開で申請、当初は 2026 年末までの上場を想定。【開封】— [BigGo Finance(FT 報道の転電)](https://finance.biggo.com/news/70f627a7-044f-40cb-a8ed-3c30d301635a)(2026-12-01、二次)。NYT が 6/26 頃に「2027 年まで待つ方向」と報道。【検索、本文 403】— [Quartz](https://qz.com/openai-ipo-delay-2027-valuation-062626)(2026-06-26、二次)。CFO の Sarah Friar 氏は 11/6 に「引き続き 2027 年の上場を検討」。【検索】(二次)
- その後(12/1、FT): 調達目標を最大 $20B・評価額 $1.25 兆に縮小(9 月時点は $30B・$1.4 兆以上)、応募期限を延長、IPO は 2027 年上期へ。OpenAI は 2026 年売上 $35B、2027 年 $105B の見通しを投資家に提示。週間利用者 12 億人、有料利用者 約 1 億人。【開封】— [CoinDesk](https://www.coindesk.com/markets/2026/12/01/openai-struggles-to-close-usd20-billion-round-after-cutting-valuation)、[BigGo Finance](https://finance.biggo.com/news/70f627a7-044f-40cb-a8ed-3c30d301635a)(2026-12-01、二次)
- その後(12/3、WSJ): 11 月末の年換算売上は約 $50B で 2 か月前からほぼ横ばい、社内の Q4 目標を 20% 近く下回る。手元資金は $130B 超。【開封】— [CNBC](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)、[TechCrunch](https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/)(2026-12-04、二次)

### Inferences
- 倍率 25 倍 = $1.25 兆 ÷ $50B。Anthropic の同じ基準(完全希薄化 ÷ ランレート)は仮条件上限で約 17 倍、12/4 終値で約 28 倍。ただし両社のランレートは定義が違い(クラウド経由売上の扱い)、単純比較はできない。
- 「延期」の表現: 6 月申請・年内上場想定 → 2027 年という流れは報道と整合。12/1 以降は「2027 年上期」とさらに具体化し、評価額は据え置きで調達額が縮小した。
- 最新の完了済みラウンドは 2026 年 3 月($122B、評価額 $852B)。$1.25 兆のラウンドは 12/6 時点で未クローズとみられ、調達額の報道は $11B(11/6)、$15B(11/12)、目標最大 $20B(12/1)と推移。

### Gaps
- 一次情報(OpenAI の公式発表・提出書類)はなく、すべて報道ベース。FT・WSJ・Reuters・Bloomberg・NYT の原記事は未開封。従業員向け株式売却(テンダーオファー)の直近の評価額は検索で見つからなかった。

## O3: OpenAI の計算資源契約・Microsoft 条件・価格低下・価値の帰属(分析材料)

### Takeaway
OpenAI の計算資源コミットメントは報道により $600B〜$1.4 兆と幅があり確定値がない。Microsoft は持分 24% と四半期 $10B の OpenAI 関連収益を得ており、モデル開発企業の売上がクラウド・半導体側に流れる構図は Anthropic の目論見書($900.9B の支払い約束)でも確認できる。

### Cited Findings
- Microsoft は 2026-09-30 までの四半期に OpenAI との商取引(レベニューシェア支払いを含む)から $10B の収益を計上(同社四半期売上 $92.3B の約 11%)、2026 年度通期では $24.1B。OpenAI への債権は 9 月末 $7.2B。Microsoft の OpenAI 持分は約 27%(2025 年 10 月)→ 約 25%(2026 年 6 月)→ 24%(2026 年 9 月)。OpenAI は 2025 年 10 月に Azure を追加で $250B 購入する約束。レベニューシェアは 2030 年まで継続、上限付き(料率 20% は両社未確認)。【開封】— [TechCrunch](https://techcrunch.com/2026/10/28/microsoft-recorded-10-billion-in-revenue-from-openai/)(2026-10-28、二次。出所は Microsoft の四半期報告書)
- 2026-04-27 の新条件: Microsoft は主要クラウド提携先だが独占ではなくなり、モデルのライセンスは 2032 年まで非独占。【検索】— [Let's Data Science](https://letsdatascience.com/blog/microsoft-openai-end-exclusivity-april-27-2026)(二次)
- 計算資源コミットメント(報道に幅): The Information(2026 年 6 月)約 $665B の購入約束、FT(7 月の資料)約 $856B と 2026〜2030 年のフリーキャッシュフロー累計 ▲$278B、名目総額では $1.4 兆超。Oracle との契約は 5 年 $300B(2027 年開始)。【検索】(二次、相互に不一致)。「前払い済みの計算資源コミットメント 約 $750B」との記述もある。【検索】— [Particle](https://particle.news/story/openai-lowers-valuation-trims-fundraise-and-delays-ipo-as-revenue-stalls)(二次)
- 個人向けと法人向け: Q3 に法人向け収益のランレートが倍増(OpenAI 広報)。広告事業は年換算 $3B(ただし Cyber Monday 1 日の実績からの外挿と CFO が注意喚起)。【開封】— [CNBC](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)、[TechCrunch](https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/)(2026-12-04、二次)
- トークン価格: Ramp の企業支出ベースの指数は 2 月下旬のピーク(100 万トークン当たり $1.22)から 48% 下落、OpenAI は廉価モデルを最大 80% 値下げ、Anthropic の実効単価は 6 月以降 約 $0.90 で横ばい。【検索】— [Fortune](https://fortune.com/2026/09/09/ai-compute-tokens-cheaper-boom/)(2026-09-09)、[Axios](https://axios.com/2026/10/22/ai-token-prices-demand)(2026-10-22、二次)
- Anthropic 側の一次データ: Compute and infrastructure 費用 ÷ 売上は 2025 年 160% → 9M 2026 57%。Q3 2026 は売上 +1,127% に対し同費用 +382%。CSP マーケットプレイス経由が売上の 44%。【開封】— [SEC FWP 日本向け目論見書英訳](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm)(2026-11-17 付、一次)
- 12/4 の市場反応: OpenAI の売上減速報道で CoreWeave −12.23%、Nebius −11.49%、Iren −11.17%、ARM −10.15%、AMD −8.01%、Broadcom −7.82%、NVIDIA −7.81%、Nasdaq −2.37%。【開封】— [CNBC](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)(2026-12-04、二次)

### Inferences
- 価値の帰属: モデル開発 2 社の売上(Anthropic の Q3 $17.0B、OpenAI の Q3 約 $10B)に対し、計算資源への支払い約束は Anthropic $900.9B、OpenAI は数千億ドル規模で、キャッシュの相当部分がクラウド事業者と半導体企業に向かう。Microsoft が 1 社で四半期 $10B を OpenAI から得ているのはその具体例。
- 一方で採算は 2 社で大きく分かれる。Anthropic は単価を維持したまま計算費用比率を下げ営業損益がほぼ均衡、OpenAI は値下げと売上横ばいで損失が売上を上回る。「モデルのコモディティ化で開発企業は儲からない」という一般論は、少なくとも 2026 年 Q3 の Anthropic には当てはまっていない。
- OpenAI の売上減速は下流(ネオクラウド、半導体)の株価に直結しており、インフラ側の需要が OpenAI の支払能力に依存していることを示す。

### Gaps
- OpenAI のコミットメント総額、粗利率、個人・法人の売上構成比はいずれも一次情報がなく、報道も不一致。トークン価格の出典(Fortune、Axios)は未開封。

## O4: OpenAI の 11/14〜12/6 の動き(分析材料)

### Takeaway
主張の基準日以降、OpenAI は新モデル発売後も売上が伸びず、調達目標の縮小と IPO の 2027 年上期への後ろ倒しが報じられた。評価額 $1.25 兆は維持されているが、12/4 の AI 関連株急落の引き金になった。

### Cited Findings
- 11/17: GPT-6.2 Astra と GPT-6.2 Sol を発売。課金の不具合で多くの利用者の使用量が割り引かれていた(修正済み)。【開封】— [TechCrunch](https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/)(2026-12-04、二次)。初期評価は厳しいものが目立った。【検索】— [The Rundown](https://www.therundown.ai/news/openai-gpt-6-2-astra-sol-reviews-anthropic-ipo)(二次)
- 11/18: Sam Altman 氏が NYT DealBook Summit で「We plan to be public」と発言。【検索】— [Yahoo Finance](https://finance.yahoo.com/markets/article/openai-ceo-sam-altman-on-potential-ipo-we-plan-to-be-public-184333485.html)(二次)
- 12/1(FT): 調達目標を最大 $20B に縮小(評価額 $1.25 兆)、期限延長、IPO は 2027 年上期。参加見込みは MGX ほかアブダビ勢、Coatue、Founders Fund、SoftBank、Sequoia、Andreessen Horowitz(未確定)。需要は過去のラウンドを大きく下回るとの声。Q3 営業損失(株式報酬込み)約 $13.5B。【開封】— [BigGo Finance](https://finance.biggo.com/news/70f627a7-044f-40cb-a8ed-3c30d301635a)、[CoinDesk](https://www.coindesk.com/markets/2026/12/01/openai-struggles-to-close-usd20-billion-round-after-cutting-valuation)(2026-12-01、二次)
- 12/3(WSJ): 11 月末の年換算売上 約 $50B、2 か月横ばい、社内 Q4 目標を約 20% 下回る。貸借対照表上の資金 $130B 超。【開封】— [CNBC](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)、[TechCrunch](https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/)、[Crypto Briefing](https://cryptobriefing.com/openai-revenue-misses-target-ipo-delayed-to-2027-wsj/)(2026-12-03〜04、二次)
- 12/3: CFO Friar 氏が Axios AI+ Summit で広告の年換算ランレート $3B(1 か月弱前は $2B)と発言。【開封】— TechCrunch(同上)
- 12/4: 報道を受け AI インフラ株が急落(O3 参照)。【開封】— CNBC(同上)

### Inferences
- PDF の「EV $1.25 兆・25 倍」は 12/6 時点でも数字としては変わっていない(評価額 $1.25 兆、年換算売上 約 $50B)。変わったのは成長の前提で、9 月から 11 月まで売上が横ばいなら 25 倍の根拠(高成長)は弱くなった。
- 2026 年売上見通し $35B は、Q3 実績 約 $10B・11 月の年換算 $50B(月 約 $4.2B)と整合的だが、2027 年 $105B(3 倍)は現在の横ばいと大きく乖離する。

### Gaps
- 期間中の大型契約、従業員向け株式売却、主幹事選定などの IPO 準備に関する報道は検索で見つからなかった。FT・WSJ の原記事は未開封。
