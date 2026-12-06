# market_timeline.md の独立再検証(第2検証者)

検証日: 2026-12-06(日)。対象: `market_timeline.md` の M1〜M6 と日付順タイムライン。
方法: メモが引用した出典を自分で開き直し、数値・日付・名称を照合した。指数は Yahoo Finance chart API(^GSPC, ^NDX, ^SOX, ^IXIC, ^DJI, ^TNX, ^VIX, ^KS11)を curl で独立に再取得した。派生数値は Python で再計算した。個別株の終値は `price_data.md` を所与とした。

結論: 判定表 M1〜M6 の骨格(日付・終値・騰落率・一次資料の引用)に反証は見つからなかった。訂正・補足が必要な点は 8 件(下記 2 章)。重いものは、(a) 利上げ局面は 2026-09-16 に始まっており 12/9 は 2 回目になること、(b) NT 10-Q の調査対象に「Huang 氏と Megaspeed 元幹部との関係」が明記されていること、(c) 11/16 の輸出規則の官報掲載・発効は 11/19 であること、(d) WSJ の OpenAI 報道は「未達」ではなく「達成に苦戦」であること。

## 1. 照合表

| ID | メモの記載 | 出典で確認した内容(短い引用つき) | 判定 | 出典URLと日付 |
|---|---|---|---|---|
| M1 | 11/5 終値: S&P500 −4.36% 7,353.73、Nasdaq総合 −5.52% 24,315.00、Dow −1,833.06(−3.44%)51,523.06。Nasdaq-100 −6.36%、SOX −12.25% | CNBC: "The S&P 500 dropped 4.36% to end at 7,353.73." "The Nasdaq Composite declined 5.52% to close at 24,315.00." "shed 1,833.06 points, or 3.44%, and settled at 51,523.06"。Yahoo 再取得: ^NDX 26,629.81(−6.36%)、^SOX 9,011.14(−12.25%) | 確認 | https://www.cnbc.com/2026/11/04/stock-market-today-live-updates.html (2026-11-05)、Yahoo chart API(2026-12-06 取得) |
| M1 | 引き金は中間選挙で民主党が上下両院を制し、DC 建設の減速懸念 | CNBC: "fears of a data-center buildout slowdown"、"a Democratic sweep of both chambers of Congress as well as victories in key gubernatorial races"。StockTitan(CNBC・Reuters を引用): "fears that the Democrats' win will slow AI spending on data centers"。TIKR: "That revived fears that US data-center construction could slow." | 確認(原因の説明は報道ベース) | CNBC 同上、https://www.stocktitan.net/articles/stock-market-today-live-november-5-2026 (2026-11-05)、https://www.tikr.com/blog/eaton-lost-23-in-a-month-rbc-sees-58-upside-from-here (更新 2026-11-09) |
| M1 | 民主党が上下両院を獲得 | NPR(OPB 掲載): "Democrats have cemented control of both chambers of Congress"。NBC: "Democrats have captured full control of Congress, NBC News projects." | 確認 | https://www.opb.org/article/2026/11/04/2026-midterms-democrats-win-the-senate/ (2026-11-04)、https://www.nbcnewyork.com/elections/democrats-control-of-congress/6567437/ (2026-11-04 更新) |
| M1 | Sanders 議員が全国 DC モラトリアム要求、Qualcomm −9% | CNBC: Sanders "has called for a national data center moratorium"。Qualcomm は "beat estimates" だが "weaker-than-expected earnings outlook" で −9% | 確認 | CNBC 同上 |
| M1 | Mag 7 は「最後の 1 時間で」約 $900B を失い、うち Nvidia が約 $374B | CNBC: "The Mag7 stocks were losing close to an aggregate $900 billion heading into the final hour of trading Thursday." "Nvidia alone was worth some $374 billion less than at Wednesday's close." → 最後の 1 時間の損失ではなく、前日終値からの当日累計 | 修正が必要 | CNBC 同上 |
| M1 | テキサス州知事当選者 Gina Hinojosa が「新ルール成立まで DC 新規認可を停止」と公約 | 当選は確認(KSAT: "Democrat Gina Hinojosa defeated Gov. Greg Abbott Tuesday")。公約の文言は TIKR のみ("has pledged to halt new data-center approvals until lawmakers pass new rules")。KSAT は "force lawmakers to regulate data centers" と記すだけで認可停止には触れない | 確認(二次のみ) | https://www.ksat.com/news/texas/2026/11/04/democrat-gina-hinojosa-topples-greg-abbott-to-become-first-latina-governor-of-texas/ (2026-11-03)、TIKR 同上 |
| M1 | Eaton Q3(売上 +28% $8.9B、調整後 EPS $3.68、通期 $13.70〜13.80)、RBC $526→$539、Meta 10/21、Vertiv +61% $4.31B、GE Vernova 受注 $29B・受注残 $197B | TIKR: "Sales rose 28% to $8.9 billion." "Adjusted EPS was $3.68" "adjusted EPS of $13.70-$13.80" "raised its target to $539 from $526 on Nov. 4" "raised the low end of its 2026 capex range, to $135-145 billion" | 確認(二次のみ) | TIKR 同上 |
| M2 | SOX 11/6 +4.21%、11/9 +6.85%、11/11 +5.66%(10,564.11)、11/13 −3.43%。S&P500 11/9 +2.35%、11/11 +1.31% | Yahoo 再取得で全て一致(^SOX 9,390.25 / 10,033.93 / 10,564.11 / 10,146.32) | 確認(二次データ) | Yahoo chart API(2026-12-06 取得) |
| M2 | NVDA: 11/8 取締役会が調査公表、11/9 −4.27%、11/10 −5.47%、11/11 Bernstein 格下げ($400→$200) | Admiral Markets: "On Sunday 8 November, the board announced an independent investigation." "The shares fell 4.27% on Monday 9 November." "Bernstein cut its target to $200 on 11 November"。NT 10-Q(一次)でも調査開始は "On November 8, 2026" | 確認(11/8 は一次、アナリスト変更は二次) | https://admiralmarkets.com/analytics/traders-blog/why-is-nvidia-stock-down-november-2026 (2026-11-23) |
| M2 | AMD=Oppenheimer 格上げ(目標 $600)と Google Cloud 採用、MU=CoreWeave 受注残 $132.5B | 今回のセッションでは Fool・TIKR(MU)・Quantisnow・CoreWeave の資料を開いていない | 検証不能(未読) | — |
| M3 | 11/12 8-K: Huang 氏が社長・CEO・取締役を即時辞任、Kress が暫定 CEO、Q3 決算は 11/17 | "Jensen Huang has resigned as President, Chief Executive Officer, and a member of the Board, effective immediately." 日付行 "November 12, 2026"。理由・調査の記載なし | 確認 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm (2026-11-12) |
| M3 | 11/23 8-K: 全会一致で即日復帰、政府高官から意見、国家安全保障上のリスクなし、調査は継続 | "effective immediately, Jensen Huang has been reinstated as President and Chief Executive Officer, and as a member of the Board." "The Board of Directors voted unanimously" "the Board is confident that Mr. Huang's reinstatement poses no national security risk." "the committee's investigation will proceed to conclusion" | 確認 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm (2026-11-23) |
| M3 | 8-K 提出日 11/12(5.02)、11/17(2.02)、11/23(5.02) | EDGAR 一覧で 3 件とも一致(受付番号 -000082、-000088、-000090) | 確認 | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001045810&type=8-K&dateb=&owner=include&count=10 |
| M3 | 11/20 終値: S&P500 −3.7% 6,910.39、Nasdaq総合 −5.28% 22,617.73、Dow −949.73(−1.93%)48,147.33、Nasdaq-100 −5.6%、SOX −10.73% | CNBC: "dropped 3.7% to end at 6,910.39" "shed 5.28% to close at 22,617.73" "fell 949.73 points, or 1.93%, to 48,147.33"。Yahoo: ^NDX 25,028.98(−5.61%)、^SOX 8,408.59(−10.73%) | 確認 | https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html (2026-11-20) |
| M3 | Reuters「SEC が Nvidia の会計問題の可能性を調査」 | Reuters 原文(The Print 転載)を確認: 見出し "Exclusive-Nvidia's accounting is a focus of US SEC investigation, sources say"、Chris Prentice / Alexandra Alper、Nov 20。"The US Securities and Exchange Commission is probing Nvidia's accounting practices, said two people briefed on the matter." SEC は "declined to comment"、Nvidia は "did not immediately respond"。ただし同記事は "The Wall Street Journal on Tuesday reported that the SEC was probing Nvidia" とも記す(=SEC 調査の存在は 11/17 に WSJ が先に報道) | 確認(補足あり) | https://theprint.in/world/exclusive-nvidias-accounting-is-a-focus-of-us-sec-investigation-sources-say/3104790/ (2026-11-20 Reuters) |
| M3 | Cook 理事「If we fall behind, additional and larger rate increases may be required later to catch up.」 | CNBC 11/20 に同文あり | 確認 | CNBC 同上 |
| M3 | VIX 32.27(タイムライン表は修飾なし) | CNBC: "rose another 13% intraday Friday to 32.27"(12:55 p.m. ET 時点)。Yahoo ^VIX は 11/20 終値 35.89、高値 40.03 | 修正が必要 | CNBC 同上、Yahoo chart API |
| M3 | 10 年債利回り 4.989% に低下 | CNBC の 5:31 a.m. ET の記述(早朝)。Yahoo ^TNX の 11/20 終値は 4.91% | 修正が必要(時点の明記) | 同上 |
| M3 | 11/17 Q3 FY2027 売上 $115.8B(+103%)、Q4 見通し $130.0B ±3%(メモは二次扱い) | 8-K EX-99.1(一次)を確認: "$115.8 billion, up 20% from the previous quarter and up 103% from a year ago." "Revenue is expected to be $130.0 billion, plus or minus 3%." DC 売上 $107.6B(+110%)、GAAP EPS $2.70 | 確認(一次に格上げ) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm (2026-11-17) |
| M3 | CNBC の経緯(11/8、11/10 Wachtell、11/21〜22、NYT、約 33% 下落、議会日程) | CNBC: "The stock had shed nearly 33% from the time Huang admitted to an extramarital affair on Nov. 8."、要点欄 "Huang resigned as CEO on Nov. 13"(一次は 11/12)。12/1 下院、12/2 Teter 氏、12/3 上院銀行委。再計算: 11/6 $186.64→11/20 $125.53 は −32.7% | 確認(二次) | https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html (2026-11-23、12/3 更新) |
| M3 | 11/23 NVDA +31.48% は「過去 3 番目、2003年5月以来」 | 引用元(Yahoo Finance ライブ)は未読。Chase の総括にはこの記述なし | 検証不能 | — |
| M4 | NT 10-Q(12/4 提出): 調査開始 11/8、Puri 氏と Super Micro、輸出管理、内部統制の重要な欠陥、12/3 に非依拠の決定、過去の財務諸表に虚偽表示なし | "On November 8, 2026, following media reports, the Board ... commenced an independent investigation of Jen-Hsun Huang, its President and Chief Executive Officer's relationship with a former executive of Megaspeed International Pte. Ltd."、"violations of NVIDIA's policies by Mr. Huang related to relationships with NVIDIA employees"、"whether there have been violations of export control rules"、"NVIDIA did not design and maintain an effective control environment as senior management failed to set an appropriate tone at the top."、"These material weaknesses did not result in a misstatement of NVIDIA's previously issued historical consolidated financial statements." | 修正が必要(調査対象の記載が不足) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm (2026-12-04) |
| M4 | 12/4 終値: S&P500 −1.47% 7,297.07、Nasdaq総合 −2.37% 24,186.78、Dow −396.08(−0.77%)50,760.79、SOX −6.40%、雇用 −6 千人(予想 +8.6 万)、失業率 4.0% | CNBC: "shed 396.08 points, or 0.77%, to close at 50,760.79"、雇用 −6,000(予想 +86,000)、失業率 4%。Yahoo: ^SOX 9,362.48(−6.40%)、^NDX 26,895.39(−2.59%) | 確認 | https://cnbc.com/2026/12/03/stock-market-today-live-updates.html (2026-12-04) |
| M4 | WSJ「OpenAI が社内の Q4 収益目標に未達」(判定表・タイムライン) | CNBC: "OpenAI is struggling to meet its internal revenue targets for the fourth quarter."。Korea Times: "had fallen nearly 20 percent short of its internal fourth-quarter revenue target"(11 月までの数値)。WSJ 原文は検索で見つからず(出てくるのは 2026-04-28 の別報道) | 修正が必要(表現)/確認(二次のみ) | CNBC 同上、https://www.koreatimes.co.kr/economy/20261204/kospis-seven-day-rally-derailed-by-openai-revenue-concerns (2026-12-04) |
| M4 | 11/23 公表: Megaspeed など 7 社(シンガポール・マレーシア・タイ)をエンティティリストに追加、原則不許可、官報 11/25 | Federal Register 91 FR 76148(FR Doc 2026-23999)"Additions to the Entity List"、最終規則、"This rule is effective November 23, 2026."、掲載 2026-11-25。7 社: MSFusion Sdn. Bhd.、PT Megaspeed International、Speedmatrix Sdn Bhd.(マレーシア)、Apex Enterprise Solutions (Singapore) Private Limited、Megaspeed International Pte. Ltd.、Swiftdata Pte. Ltd.(シンガポール)、Megaspeed (Thailand) Co., Ltd.(タイ)。"Presumption of denial"、対象は "For all items subject to the EAR" | 確認(一次) | https://www.federalregister.gov/api/v1/documents/2026-23999.json、https://www.federalregister.gov/documents/full_text/text/2026/11/25/2026-23999.txt (2026-11-25) |
| M4 | NVDA 12/4 $138.81(−7.81%)、出来高 3.289 億株(3 か月平均 1.943 億株) | Fool: "closing at $138.81" "fell 7.81%" "328.9 million shares, approximately 69% above its three-month average of 194.3 million"(同ページのサイドバーは 345.8M / 196.5M と別の値) | 確認(二次) | https://www.fool.com/coverage/stock-market-today/2026/12/04/stock-market-today-dec-4-nvidia-stock-sinks-8-as-sec-filing-fears-spark-a-semiconductor-sell-off/ (2026-12-04) |
| M4 | 12/4 KOSPI −5.01% 5,241.55、「7 連騰を止めた」 | Korea Times: "closed at 5,241.55, down 5.01 percent"、見出し "KOSPI's 7-day rally derailed"。Yahoo ^KS11 では 12/3 までの連続上昇は 6 営業日(11/26〜12/3) | 確認(連騰日数は不一致) | Korea Times 同上、Yahoo chart API |
| M4 | BNP の MU 目標 $1,700→$775、SK hynix 自社株買い倍増・MSCI、Nvidia–Cerebras 協業、CBRS の役員売却など | 今回は開いていない(メモでも大半が【検】) | 検証不能(未読) | — |
| M5 | 指数: S&P500 11/13 7,561.67(+10.5%)→12/4 7,297.07(+6.6%)、NDX 27,943.74(+10.7%)→26,895.39(+6.5%)、SOX 10,146.32(+43.2%)→9,362.48(+32.2%)、10 年債 5.15%→5.02% | Yahoo 再取得で終値はすべて一致。再計算も一致(3 章) | 確認(二次データ) | Yahoo chart API |
| M5 | FF 金利 3.75〜4.00%、12/9 に利上げ見込み(確率 94% 超) | Fed 10/28 声明: "The Committee decided to maintain the target range for the federal funds rate at 3-3/4 to 4 percent"(10 対 2、Cook・Hammack は 0.25% 利上げを主張)。Fed 9/16 声明: "The Committee decided to raise the target range for the federal funds rate by 1/4 percentage point to 3-3/4 to 4 percent"(12 対 0)。CNBC: "a more than 94% likelihood" | 確認(一次)。利上げ開始時期は補足が必要 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm、https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm、https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm |
| M5 | AI 関連債: DC 債 +118bp、大手クラウド +18bp、半導体 +30bp、Oracle +178bp、CoreWeave +557bp・約 17.5%、Galaxy +290bp、Broadcom 123bp、発行 $500B 超・$279B | Reuters(AOL 掲載、Patturaja Murugaboopathy / Vidya Ranganathan、Dec 2): "have widened by a median 118 basis points over the past three months" "widened by a median 557 basis points" "pushing yields to around 17.5%" "at 123 basis points" "raising $279 billion, more than 2.5 times their bond issuance in all of 2025" | 確認(Reuters 配信記事) | https://www.aol.com/articles/analysis-ai-debt-selloff-exposes-050257000.html (2026-12-02) |
| M5 | 「起債の中止・失敗の報告はなし」 | 記事には起債の中止・延期に関する記述そのものがない(「なし」と書いてあるわけではない) | 修正が必要(表現) | 同上 |
| M5 | NAND: TrendForce 11/19 が 4Q26 見通しを +15〜20%→+8〜13%、1Q27 0〜−5%、2Q27 から全品目下落 | TrendForce 原文(19 November 2026): "has lowered its forecast for quarterly contract price increases to 8–13%"、1Q27 は 0–5% QoQ の下落、2Q27 から全品目が下落局面。旧予想 15〜20% は原文になく 24/7 Wall St. の記述 | 確認(一次。旧予想のみ二次) | https://www.trendforce.com/presscenter/news/20261119-13314.html (2026-11-19) |
| M5 | 128Gb MLC NAND 11 月契約価格 −8.0% $28.20(23 か月ぶり下落、11/30)、DDR4 8Gb +1.8% $28 | 24/7 Wall St.: "fell 8.0% to $28.20" "first decline in 23 months"、"rose 1.8% in November to a record $28, its eighth straight monthly gain"。DRAMeXchange の原データは未確認 | 確認(二次のみ) | https://247wallst.com/investing/2026/12/03/is-the-memory-chip-boom-over-nand-prices-just-cracked/ (2026-12-03) |
| M5 | DRAM: TrendForce 11/27、4Q26 +10〜15%→1Q27 +3〜8%、2H27 横ばい、1Q28 から下落、弱気は 4Q27 | TrendForce 原文(27 November 2026)にパーセントはない。"prices potentially leveling off in the second half of the year before declining in 2028"、弱気は "begin declining in 4Q27"。+10〜15%/+3〜8% は EE Times Japan(2026-12-01)が TrendForce の数値として記載 | 確認(シナリオは一次、%は二次のみ) | https://trendforce.com/presscenter/news/20261127-13327.html、https://eetimes.itmedia.co.jp/ee/spv/2612/01/news042.html |
| M5 | 11/16: 先端 AI チップのインドネシア・マレーシア・シンガポール・タイ・ブラジル向けに許可義務 | Federal Register 91 FR 74970(FR Doc 2026-23529)"Addressing Remote Access to Advanced Semiconductors"、暫定最終規則、"This rule is effective November 19, 2026."、掲載 2026-11-19。"a license will be required to export, reexport, or transfer (in-country) advanced semiconductors to ... Indonesia, Malaysia, Singapore, Thailand, or Brazil."、米国本社企業向けは報告義務つきで除外、AI Diffusion Rule を正式撤回。11/16 は BIS の発表日とする法律事務所解説(検索要約のみ) | 修正が必要(日付と範囲) | https://www.federalregister.gov/api/v1/documents/2026-23529.json、https://www.federalregister.gov/documents/full_text/text/2026/11/19/2026-23529.txt (2026-11-19) |
| M5 | 11 月の月間: S&P500 −3.1%(3 か月連続安)、Nasdaq −3.8%、Dow −1.8%、2008 年以来最悪の 11 月、7 日続落、Nvidia は S&P500 の約 6% | Chase(Dec 4, 2026): "The S&P 500 fell 3.1% for the month" "worst November since 2008" "fell seven sessions in a row from November 12 through November 20" "nearly 6% of the S&P 500"。再計算も一致 | 確認(二次) | https://www.chase.com/personal/investments/learning-and-insights/article/november-2026-stock-market-recap (2026-12-04) |
| M5 | 大手クラウドの設備投資(Microsoft $175B→$170B、Alphabet、Amazon)、関税、司法省の召喚状、HBM4 価格 | 今回は開いていない(Meta の $135〜145B だけ TIKR で確認) | 検証不能(未読) | — |
| M6 | 12/8〜9 FOMC | Fed カレンダー: 2026 年 "December 8-9*"(SEP つき)。次回は 2027 年 January 26-27 | 確認(一次) | https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm |
| M6 | 12/9 頃 Nvidia 10-Q の延長期限 | NT 10-Q は "intends to file its Form 10-Q within the extension period"、具体的な日付なし。再計算: 10/25 + 40 日 = 12/4(金)、+5 暦日 = 12/9(水) | 確認(推定として妥当) | NT 10-Q 同上 |
| M6 | 12/9 Broadcom 決算(引け後) | Broadcom IR の発表ページが検索結果に表示("...Fourth Quarter and Fiscal Year 2026 Financial Results on Wednesday, December 9, 2026")。本文は未読 | 確認(二次のみ) | https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026 (検索結果のみ) |
| M6 | 12/17 Micron 決算 | 24/7 Wall St.: "Micron reports fiscal first-quarter results on December 17, 2026, with its call at 2:30 p.m. Mountain time." | 確認(二次のみ) | 24/7 Wall St. 同上 |
| M6 | Anthropic ロックアップ: 12/15、01-05(最大 3.03 億株)、01-19(最大 3.53 億株)、02-02、最終 2027-05-17 | FourWeekMBA(424B4 を引用、2026-11-21): "up to 303 million more on 15 December" "303 million on 5 January" "353 million on 19 January" "353 million on 2 February"。4 日程の合計は最大 13.12 億株。最終期限は二次情報どうしで食い違う | 修正が必要(12/15 と 2/2 の株数が抜けている)/確認(二次のみ) | https://fourweekmba.com/ai-lock-up-expiry-explained-anthropics-4-dates-worth-117b/ (2026-11-21) |
| M6 | 12/10 TSMC 11 月売上・米 CPI、Warsh 議長会見、1 月の新議会・州知事就任 | TSMC・CPI の日付と議長名は今回確認していない(Fed の声明ページは議長名を記さない)。1 月就任は TIKR: "Neither the new Congress nor Texas' new governor takes office until January." | 検証不能(一部は二次のみ) | TIKR 同上 |

## 2. 必要な訂正(根拠つき)

1. **M5(利上げ局面の開始)**: メモは「12/9 が初回かどうか確認できていない」とする。Fed の声明によれば 2026-09-16 に 0.25% 利上げで 3.75〜4.00% とし(12 対 0)、10/28 は据え置き(10 対 2、Cook・Hammack が利上げを主張)。12/9 に利上げがあれば今回の局面で 2 回目。Chase も "markets expect another rate hike" と書く。訂正文: 「FF 金利は 2026-09-16 の利上げで 3.75〜4.00%。10/28 は据え置き。12/9 は 2 回目の利上げ見込み」。確度: 高。
2. **M4(NT 10-Q の調査対象)**: メモは「Huang 氏の社内規程違反の疑い」と要約するが、原文は調査の第一の対象を「Huang 氏と Megaspeed International Pte. Ltd. の元幹部との関係、およびそれが米国法・社内規程に違反したか」と明記する。Megaspeed は 11/23 にエンティティリストに追加された会社と同じ。訂正文: 「調査対象は (1) Huang 氏と Megaspeed 元幹部との関係が米国法や行動規範・利益相反規程に違反したか、(2) Huang 氏の社員との関係に関する規程違反、(3) Puri 氏と Super Micro の元営業幹部との関係、(4) 輸出管理規則違反の有無」。また欠陥は複数形("material weaknesses")で、内容は「経営上層部が適切な tone at the top を示さず、関係を報告しなかった」こと。確度: 高。
3. **M5/タイムライン 11/16(輸出規則)**: 官報(91 FR 74970)での掲載と発効は 2026-11-19。11/16 は BIS の発表日とされるが、今回確認できたのは検索要約だけ。規則名は "Addressing Remote Access to Advanced Semiconductors"(暫定最終規則)で、5 か国向けの許可義務に加えて、海外 DC 経由の遠隔利用の規制、米国本社企業向けの除外(報告義務つき)、AI Diffusion Rule の正式撤回、2027-01-19 までの意見募集を含む。訂正文: 「11/16 発表(二次)、11/19 官報掲載・発効」。確度: 高(11/19)、中(11/16)。
4. **M4/M5(WSJ の OpenAI 報道)**: 判定表・タイムライン・M5 の「未達」は言い過ぎ。CNBC の記述は "struggling to meet its internal revenue targets for the fourth quarter"(第 4 四半期は未了)。Korea Times は「11 月までの数値で Q4 目標を約 20% 下回っている」と書く。メモの「11 月の収益が目標を約 20% 下回った」も不正確。訂正文: 「WSJ: OpenAI は Q4 の社内収益目標の達成に苦戦(韓国紙によれば 11 月までで目標を約 20% 下回る)」。WSJ 原文は未確認。確度: 中。
5. **M3(SEC 調査の初報)**: Reuters 記事自身が「WSJ が火曜(11/17)に SEC の調査を報じた(焦点は不明)」と書いている。11/20 の Reuters は「会計が焦点」という点が新情報。タイムラインに 11/17 の WSJ 報道(および同日の FT「地域別売上の開示変更でシンガポールが内訳から消えた」)を追加すべき。確度: 高(Reuters 転載で確認)。
6. **M1(Mag 7 の $900B)**: 「最後の 1 時間で失った」ではなく、「最後の 1 時間に入る時点で、当日の下落額が合計約 $900B(Nvidia は前日終値比で約 $374B)」。確度: 高。
7. **M3(VIX と 10 年債)**: タイムライン 11/20 の「VIX 32.27」は場中 12:55 p.m. ET の値。Yahoo の終値は 35.89(高値 40.03)。10 年債 4.989% は早朝の値で、終値は 4.91%。確度: 高(CNBC の時刻)、中(Yahoo の終値は二次データ)。
8. **M6(Anthropic のロックアップ)**: 二次情報によれば 12/15 も最大 3.03 億株、2/2 も最大 3.53 億株で、4 日程の合計は最大 13.12 億株。メモの推論「1/5 と 1/19 だけで最大 6.56 億株」は計算として正しいが、供給の全体像としては過小。最終期限 2027-05-17 は裏づけが取れず、別の二次情報は 2027 年 11 月まで続くとする。424B4 は未確認。確度: 中。

軽微な点:
- M5「起債の中止・失敗の報告はなし」→ Reuters 記事はこの点に触れていない(「触れていない」と書くべき)。
- M4 のエンティティリストについて、官報の本文は Nvidia・Alibaba・中国に言及しない(理由は "diversion of advanced computing commodities" のリスク)。「Alibaba 系」「先端 AI チップの購入禁止」は二次情報の表現で、規則上は EAR 対象の全品目に許可義務・原則不許可。
- Korea Times の「7 連騰」は Yahoo ^KS11 では 6 営業日連続の上昇(11/26〜12/3)。

## 3. 派生数値の再計算(Python、差が 1% を超えるものはなし)

| 項目 | メモ | 再計算 | 差 |
|---|---|---|---|
| S&P500 年初来(11/13、12/4) | +10.5%、+6.6% | +10.46%、+6.60% | 一致 |
| Nasdaq-100 年初来(11/13、12/4) | +10.7%、+6.5% | +10.67%、+6.52% | 一致 |
| SOX 年初来(11/13、12/4) | +43.2%、+32.2% | +43.25%、+32.18% | 一致 |
| Nasdaq総合 年初来(11/13、12/4) | +8.2%、+4.1% | +8.15%、+4.07% | 一致 |
| 11/13→12/4(S&P500、NDX、SOX) | −3.5%、−3.8%、−7.7% | −3.50%、−3.75%、−7.73% | 一致 |
| NDX 高値比(12/4、11/20) | −13.9%、−19.8% | −13.86%、−19.84% | 一致 |
| SOX 高値比(12/4) | −36.0% | −36.03% | 一致 |
| 11/20 までの週(S&P500、Nasdaq総合) | −8.6%、約 −10% | −8.61%、−10.02% | 一致 |
| 11 月月間(S&P500、Nasdaq総合、Dow) | −3.1%、−3.8%、−1.8% | −3.10%、−3.77%、−1.83% | 一致 |
| S&P500 の月次 3 連続安 | 3 か月 | 9 月 −0.45%、10 月 −0.93%、11 月 −3.10% | 一致 |
| NVDA 11/23→12/4 | −15.9% | −15.90% | 一致 |
| NVDA 11/20 までの週 | −22.9% | −22.92% | 一致 |
| NVDA 11/6→11/20(CNBC「約 33%」) | 約 33% | −32.74% | 一致 |
| ANT 公開価格 $83→初日終値 $97.17 | +17% | +17.07% | 一致 |
| ANT 1/5+1/19 の解除株数 | 6.56 億株 | 3.03+3.53=6.56 | 一致 |
| ANT 売出額(9.8 億株 × $83) | (記載なし) | $81.34B | 報道の $81.3B と一致 |
| NVDA 出来高/3 か月平均 | 3.289 億/1.943 億 | +69.3% | Fool の「約 69%」と一致 |
| CBRS: 12/1 の上昇分の約 2/3 を喪失 | 約 3 分の 2 | (116.77−105.36)/(116.77−99.56)=66.3% | 一致 |
| 選挙急落からの戻り(「5 分の 3」) | 5 分の 3 | SOX: (10,033.93−9,011.14)/(10,600.40−9,011.14)=64% | 概ね一致 |
| 10-Q の期限 | 12/9 前後 | 10/25+40 日=12/4、+5 暦日=12/9 | 一致 |
| ANT 180 日 | 2027-05-17 | 11/18(値決め)+180 日=2027-05-17 | 一致 |
| CBRS 上場+180 日 | 11/10 前後 | 2026-11-10 | 一致 |
| price_data.md の日次騰落率(約 60 件) | 各値 | 小数第 1 位まで全件一致 | 一致 |

## 4. 解消できた未確認事項

1. **中間選挙の結果**: NPR(11/4)と NBC(11/4 更新)で民主党の上下両院獲得を確認。テキサス州知事選で Hinojosa 氏が Abbott 氏を破ったことも KSAT で確認。
2. **DC 規制懸念が 11/4〜5 の下落を主導した根拠**: CNBC、StockTitan(CNBC と Reuters を引用)、TIKR の 3 本で確認。別の説明として CNBC は「過大な利益予想への疑問」(MRB)、「ハイテク安が市場全体に波及」「ポジションの偏り」(Truist)も挙げる。金利は原因として挙げられていない(むしろ 12/9 の利上げ確率は 82.7%→70.1% に低下)。
3. **指数の第 2 データ源**: Yahoo chart API を独立に再取得。11/5、11/13、11/20、11/23、12/4 の ^GSPC・^NDX・^SOX の終値と騰落率はメモと全て一致。S&P500・Nasdaq総合・Dow は CNBC の記事記載値とも一致。11/23 の Nasdaq-100 は 26,746.10(+6.86%)。
4. **FF 金利と政策の方向**: Fed の 9/16 声明(利上げ)、10/28 声明(据え置き、3-3/4〜4%)、FOMC カレンダー(12/8〜9)で確認。10 年債は Yahoo ^TNX で 11/13 5.15%、11/20 4.91%、12/4 5.02%。
5. **輸出規制**: 官報で 2 件とも確認(91 FR 74970、91 FR 76148)。
6. **Reuters の SEC 報道**: 転載(The Print)で原文を確認。
7. **Reuters の信用スプレッド記事**: AOL 掲載分で数値を確認。
8. **TrendForce**: 11/19(NAND)と 11/27(DRAM)の原文を確認。
9. **Nvidia Q3 決算**: 8-K EX-99.1 で売上と見通しを一次確認。

## 5. なお不明な点

- **WSJ の OpenAI 報道(12/3〜4)の原文**: 検索 3 回で見つからず(4 月の別報道が出るだけ)。Benzinga は HTTP 403。CNBC と Korea Times の間接引用のみ。
- **BIS が 11/16 に規則を発表したこと**: Akin Gump の解説は HTTP 403、federalregister.gov の HTML ページは自動アクセスを拒否(API と全文テキストは取得可)。官報の公開閲覧日は取得できず。
- **Hinojosa 氏の「認可停止」公約の一次情報**: TIKR のみ。KSAT の記事では裏づけられない。
- **11/30 の DRAMeXchange 契約価格の原データ**、**DRAM の +10〜15%/+3〜8% の TrendForce 原表**。
- **M2 の個別材料**(Oppenheimer、Google Cloud、CoreWeave 受注残 $132.5B)、**M4 の BNP・SK hynix・Cerebras 関連**、**M5 の Microsoft・Alphabet・Amazon の設備投資**、**関税**、**司法省の召喚状**: 今回は開いていない。
- **NVDA +31.48% の歴代順位**、**NVDA の週間連続下落の回数**(6 週・7 週): 週次データを取得しておらず未検証。
- **Fed 議長名(Warsh)**、**TSMC 月次売上と CPI の 12/10**、**Anthropic の 424B4**: 未確認。
- 指数は Yahoo の二次データ同士の照合であり、S&P Dow Jones Indices・Nasdaq の公式値とは今回も照合していない(メモの取得元と同じ API なので、独立性は限定的)。
