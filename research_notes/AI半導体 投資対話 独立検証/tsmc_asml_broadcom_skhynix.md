# TSMC・ASML・Broadcom・SK hynix に関する主張の独立検証(最終版)

調査日: 2026-12-06(日)。主張の基準日は 2026-11-13(金)終値、直近の米国市場終値は 2026-12-04(金)。2026-11-14 に着手された暫定版を引き継ぎ、全行を再確認して書き直した。

- 株価の終値はすべて「Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md」。price_data.md に無い 2330.TW(台湾上場の TSMC 普通株)と為替(USD/TWD、EUR/USD、USD/KRW)だけ、同じ API から 2026-12-06 に追加取得した(二次データ)。
- 出典の後ろの記号: 【開】= ページを開いて確認、【検】= 検索結果の要約・見出しのみ(本文未確認、確度は一段低い)、【旧】= 2026-11-14 の暫定版に記録された値(当時のページは再現できない)。
- コンセンサス予想 EPS は stockanalysis.com の forecast ページ(データ元 S&P Global Market Intelligence、non-GAAP ベース)を **2026-12-06 に取得**した値。11/13 時点の予想値そのものは取得できないため、11/13 の倍率は「11/13 終値 ÷ 12/6 取得の予想 EPS」で再計算している(この間の予想修正は反映されない)。
- stockanalysis.com の statistics ページの「Forward PE」は定義がページ上に明記されていない。逆算すると 4 銘柄とも「今期予想と来期予想の間〜来期寄り」の EPS に相当し、今後 12 か月(NTM)型の予想 EPS を使っているとみられる(推定)。

## 検証サマリー表

| ID | PDFの主張 | 判定(11/13時点) | 確認できた事実 | その後の変化(〜12/6) | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|---|
| T1 | TSMC 2026年7–9月期: 売上 +50.9% YoY、粗利率 66.4% | 正確(NT$建て) | 3Q26 売上 NT$1,494.24bn / US$46.72bn。YoY +50.9%(NT$)、+41.2%(US$)。QoQ +17.6%(NT$)。粗利率 66.4%、営業利益率 58.7%、純利益率 51.1%、EPS NT$29.43(ADR US$4.60)。HPC 68%、北米 79%。4Q26 ガイダンス: 売上 US$52.3–54.3bn、粗利率 65–67%、営業利益率 56.5–58.5%(1US$=NT$31.8)。通期 2026 は US$建て約 +44% | ガイダンス変更なし。10月売上 NT$586.89bn(+59.7% YoY、+14.7% MoM)で 4Q ガイダンス(NT$換算 1,663–1,727bn)の 34–35% を 1 か月で計上。11月売上は 12/10 公表予定で未公表 | https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm 【開】 | 2026-10-15 | 一次(Form 6-K) |
| T2 | 2026年 capex $60–64bn / 海外工場で 2027年以降 粗利率を 3–4pt 希薄化 / trailing FCF 倍率 約41倍 | 概ね正確(capex は正確。希薄化の時期「2027年から」は経営陣の表現より断定的。FCF 41倍は台湾株ベースなら一致、ADR 価格ベースでは約46倍) | capex: CFO が「USD60–64bn」を再確認(1月時点は $52–56bn)。3Q capex US$13.84bn、1–9月 US$40.64bn。希薄化: 2026年通期は「2%に近い」、「今後数年で 3–4% に拡大」「5年間の後半に 3–4pt」。「2027年から」はアナリストの質問中の表現で、CFO は年を特定していない。FCF: 直近4四半期 NT$1,480.73bn(368.60+348.21+287.36+476.56)。11/13 時価総額は台湾株 NT$2,350×25,932百万株=NT$60.94兆(US$1.85兆)→ 41.2倍。ADR $398.73×5,186百万ADR=US$2.07兆 → 46.0倍(ADR は台湾株に 11.8% のプレミアム) | 12/4: 台湾株ベース 39.6倍(NT$2,260)、ADR ベース 41.3倍($358.41、プレミアム 4.4%)。11/10 取締役会が US$40.93bn の資本支出枠を承認。12/4 にアリゾナ第5工場の起工、米国投資総額は $265bn のままと TSMC が説明【検】 | https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf 【開】; https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf 【開】 | 2026-10-15 | 一次(決算説明会トランスクリプト、Management Report) |
| T3 | TSM(ADR)2026-11-13 終値 $398.73、予想PER 19.0倍 | 概ね正確(株価は正確。予想PER は定義次第で 17.5〜23.7倍) | 終値 $398.73(price_data.md)。ADR ベース: 実績 PER 26.7倍(直近4四半期 EPS NT$98.26)、今期(FY2026)予想 23.7倍(EPS NT$110.63)、来期(FY2027)予想 17.5倍(EPS NT$149.95)。stockanalysis の表示は trailing 26.91 / forward 19.04【旧】で、19.0倍は NTM 型 EPS(約 $20.9/ADR)に相当。台湾株ベースなら実績 23.9倍、今期 21.2倍、来期 15.7倍 | 12/4 終値 $358.41(−10.1%)。stockanalysis 表示は trailing 24.31 / forward 17.26。自前計算: 実績 24.0倍、今期 21.3倍、来期 15.7倍(ADR ベース) | https://stockanalysis.com/stocks/tsm/statistics/ 【開】; https://stockanalysis.com/stocks/tsm/forecast/ 【開】 | 2026-12-06 取得(データ更新日 2026-12-05) | 二次(データ集計) |
| A1 | ASML 2026年7–9月期: 売上 €11.7bn、粗利率 57.5%、インストールベース売上 約€3.3bn(約28%) | 正確 | 売上 €11,662.0m、粗利率 57.5%、純利益 €4,960.4m、EPS €12.95。Net system sales €8,373.2m、サービス・フィールドオプション(IBM)€3,288.8m=28.2%。受注額(net bookings、EUV 受注)は **2026年から四半期開示を廃止**しており 3Q26 は非開示。中国向けは装置売上の 23%(2Q 14%、前年同期 42%)、通期は総売上の約 20%【二次】。4Q26 ガイダンス €14.2–15.2bn・粗利率約 57%、通期 2026 €44–45bn・粗利率約 56%。2027年の数値ガイダンスは無し(「2027・2028年は供給が需要に届かない」、2027年に能力 30% 増、次回の長期見通しは 2027-06-10 の Capital Markets Day) | 新しい決算・ガイダンスなし。米国の MATCH Act(液浸 DUV の対中販売・保守の制限案)が 11 月下旬に材料化、12 月中旬に採決見込みとの報道【検】。JPMorgan は成立時に 2028年売上が約 10% 下振れと試算【検】 | https://www.sec.gov/Archives/edgar/data/0000937966/000162828026065813/pressreleasefinancialresul.htm 【開】; https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/financial_statementsxusx.htm 【開】 | 2026-10-14 | 一次(Form 6-K) |
| A2 | ASML(Nasdaq)2026-11-13 終値 $1,495.16、予想PER 23.4倍 | 概ね正確(株価は正確。23.4倍は実質的に 2027年予想 EPS ベース) | 終値 $1,495.16(€1,353.09、EUR/USD 1.1050)。実績 PER 38.6倍(直近4四半期 EPS 約 €35.0)、今期(FY2026)予想 32.7倍(EPS €41.37)、来期(FY2027)予想 23.7倍(EPS €56.98)。stockanalysis 表示は trailing 38.79 / forward 23.44【旧】。時価総額 $564.94bn【旧】 | 12/4 終値 $1,323.35(−11.5%)。stockanalysis 表示は trailing 34.95 / forward 21.62、時価総額 $511.88bn、発行済 383.10百万株。自前計算: 今期 29.6倍、来期 21.5倍 | https://stockanalysis.com/stocks/asml/statistics/ 【開】; https://stockanalysis.com/stocks/asml/forecast/ 【開】 | 2026-12-06 取得 | 二次(データ集計) |
| B1 | Broadcom AI 半導体売上 $16.7bn(+221% YoY)、総売上 +86% YoY、FCF $13.7bn。期間表記は「5–7月」と「6–8月」が混在 | 概ね正確(数値はすべて正確。期間は 2026-05-04〜08-02 で「5–7月」がほぼ正しく、「6–8月」は誤り) | FY2026 3Q は 2026-08-02 締め。売上 $29,591m(+86%)、AI 半導体 $16.7bn(+221% YoY、+54% QoQ)、半導体 $20,839m、ソフトウェア $8,752m。GAAP EPS $2.68、non-GAAP EPS $3.32。営業 CF $14.2bn、FCF $13,665m(売上比 46%)。4Q ガイダンス: 売上 約 $34.8bn(+93%)、AI 半導体 $21.7bn(+236%)。残存履行義務 $179.2bn(約 25% を 12 か月内に計上)。XPU 顧客は 6 社(名前が出たのは Google、Anthropic、OpenAI、Meta)【二次】。顧客集中: 販売代理店 1 社が売上の 50%、上位 5 エンド顧客が約 55%【二次、10-Q 本文は未確認】 | FY2026 4Q 決算は 2026-12-09(水)引け後。事前発表(pre-announcement)は無し(11/14 以降の 8-K 提出なし、最新は 10/27 の Item 2.03)。12/4 に −7.8%(WSJ の OpenAI 収益未達報道)【検】 | https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000076/avgo-08022026x8kxex99.htm 【開】; https://www.sec.gov/Archives/edgar/data/1730168/000173016826000080/avgo-20260802.htm 【開、前半のみ】 | 2026-09-02(8-K); 2026-09-10(10-Q) | 一次(Form 8-K Ex.99、Form 10-Q) |
| B2 | AVGO 2026-11-13 終値 $347.01、予想PER 19.9倍 | 概ね正確(株価は正確。19.9倍は NTM 型の non-GAAP EPS 約 $17.4 ベース) | 終値 $347.01。時価総額 $1.66兆(4,773.6百万株)。実績 PER: GAAP 44.3倍(EPS $7.83)、non-GAAP 35.6倍(EPS $9.76)。今期(FY2026、11/1 締めで終了済み)予想 29.8倍(EPS $11.65)、来期(FY2027)予想 18.0倍(EPS $19.27)。stockanalysis 表示は trailing 44.29 / forward 19.94【旧】。P/FCF 42.0倍(FCF $39.4bn) | 12/4 終値 $317.18(−8.6%)。stockanalysis 表示は trailing 40.49 / forward 18.29、時価総額 $1.51兆。自前計算: non-GAAP 実績 32.5倍、今期 27.2倍、来期 16.5倍 | https://stockanalysis.com/stocks/avgo/statistics/ 【開】; https://stockanalysis.com/stocks/avgo/forecast/ 【開】 | 2026-12-06 取得 | 二次(データ集計) |
| S1 | SK hynix 2026年7–9月期: 売上 ₩104.6兆、営業利益 ₩83.3兆 | 正確 | 売上 ₩104.6155兆(+32% QoQ、+328% YoY)、営業利益 ₩83.3338兆(+38% QoQ、+632% YoY)、営業利益率 80%(計算値 79.7%)。純利益は ₩39.7756兆(純利益率 38%、−58% QoQ)と営業利益の半分以下: 営業外で ₩32.63兆の純損失(為替 ₩11.63兆、投資資産評価損 ₩22.92兆)【二次】。HBM4 が 4Q に主力化、14 社と長期契約(2027–28年の能力の 50% 超)。HBM シェアは 2Q26 で 50%(前年 64%)【二次】。2026年株主還元 約 ₩100兆 | 新しい決算なし(次回は 2027-01-28 頃)。11/25 に −11.05%(₩1,030,000)、11/27 に 1 日あたり自社株買いを 35 万株→70 万株に倍増と公告、11/30 に +11.4%【検】 | https://news.skhynix.com/en/q3-2026-business-results/ 【開】 | 2026-10-28 | 一次(会社 IR リリース、監査前の速報値) |
| S2 | SK hynix 2026-11-13 終値 ₩1,216,000、予想PER 2.4倍 | 概ね正確(株価は正確。2.4倍は NTM 型 EPS 約 ₩498,000 ベースで、計算上は成立) | 終値 ₩1,216,000。時価総額 ₩886.30兆【旧】(現行の発行済 711.12百万株で計算すると ₩864.7兆、約 US$650–665bn)。実績 PER 4.66倍(EPS ₩261,162)【旧】、今期(FY2026)予想 3.39倍(EPS ₩358,807)、来期(FY2027)予想 2.26倍(EPS ₩537,800)。forward 2.44【旧】 | 12/4 終値 ₩1,253,000(+3.0%)。stockanalysis 表示は trailing 4.73 / forward 2.51、時価総額 ₩891.03兆。自前計算: 今期 3.49倍、来期 2.33倍 | https://stockanalysis.com/quote/krx/000660/statistics/ 【開】; https://stockanalysis.com/quote/krx/000660/forecast/ 【開】 | 2026-12-06 取得 | 二次(データ集計) |
| X1 | trailing PER ÷ forward PER から「予想 EPS 成長率」: Broadcom +122%、ASML +65%、TSMC +41% | 一部誤り(割り算は合っているが、Broadcom は GAAP 実績と non-GAAP 予想を混ぜており成長率を過大に見せる) | 算術: 44.29/19.94=2.221、38.79/23.44=1.655、26.91/19.04=1.413 で主張どおり。基準を揃えると Broadcom は non-GAAP 実績 $9.76 → NTM $17.40 で **+78%**(FY26E→FY27E は +65%)。ASML は 実績 €35.0 → FY27E €56.98 で +63%(FY26E→FY27E は +38%)。TSMC は 実績 NT$98.26 → NTM NT$138 で +40%(FY26E→FY27E は +36%)。いずれも「今期→来期」の成長率ではなく「直近 12 か月→今後 12 か月」 | 12/4 時点の比率: AVGO 40.49/18.29=+121%、ASML 34.95/21.62=+62%、TSM 24.31/17.26=+41%、SK hynix 4.73/2.51=+88% | 上記 statistics・forecast ページ【開】; https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000051/avgo-05032026x8kxex99.htm 【開】 | 2026-12-06 取得 | 二次(計算は一次資料の EPS と照合) |
| X2 | 2026年の株式分割・ADR 比率変更の有無 | 分析材料 | 4 銘柄とも 2026年の株式分割なし(最終分割: TSM 2009-07-15、ASML 2012-11-29、AVGO 2024-07-15 の 10:1、SK hynix 2003-03-31)。TSM の ADR 比率は 1 ADR=5 株のまま(3Q26 の EPS NT$29.43 と ADR US$4.60 が 5 株・NT$31.98 で整合)。**SK hynix は 2026-07-10 に Nasdaq へ ADR を新規上場**(SKHY、10 ADR=普通株 1 株、$149、177.9百万 ADR、約 $26.5bn)【検】 | 変化なし。SK hynix の発行済株式数は 11/14 時点の約 729百万株(逆算)から 12/6 時点 711.12百万株に減少(自社株消却とみられるが未確認) | https://stockanalysis.com/quote/krx/000660/statistics/ 【開】; https://www.nst.com.my/amp/business/corporate/2026/07/1484990/sk-hynix-raises-us265-billion-us-offering-after-pricing-adrs 【検】 | 2026-12-06 取得; 2026-07 | 二次 |
| X3 | 2026-11-14〜12-06 の動き | 分析材料 | TSMC: 10月売上 NT$586.89bn(11/10 公表)、11/10 取締役会で 3Q 配当 NT$9.0(2Q は NT$7.0)、Anthropic(IPO 価格で)と OpenAI に各最大 $500m 出資を承認。Broadcom: 12/9 決算。ASML: MATCH Act。SK hynix: 11/25 急落と 11/30 急騰。4 銘柄の 11/20 急落・11/23 急騰は Nvidia 起因の市場全体の動き(market_timeline.md の M3) | (この ID 自体が 11/14 以降の出来事) | https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000796/tsm-revenue20261110.htm 【開】; https://www.sec.gov/Archives/edgar/data/1046179/000104617926000797/tsm-boardx202611xx.htm 【開】 | 2026-11-10 | 一次(Form 6-K) |

## T1: TSMC 2026年7–9月期の業績

### Takeaway
主張は NT$建てで正確。US$建ての増収率は +41.2% で、+50.9% は台湾ドル安(平均 31.98、前年同期 29.91)の影響を含む数字である。

### Cited Findings
- 3Q26 売上 NT$1,494.24bn / US$46.72bn、YoY +50.9%(NT$)・+41.2%(US$)、QoQ +17.6%(NT$)・+16.2%(US$)。粗利率 66.4%(2Q 67.7%、前年同期 59.5%)、営業利益率 58.7%、純利益率 51.1%、EPS NT$29.43(ADR US$4.60)、純利益 NT$763.06bn — [TSMC Form 6-K 2026-10-15](https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm)【開】
- ノード別(ウエハー売上比): 3nm 33%、5nm 28%、7nm 10%、2nm 8%、7nm 以下合計 79%。プラットフォーム別: HPC 68%、スマートフォン 21%。地域別: 北米 79%、中国 5% — [3Q26 Management Report](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf)【開】
- 4Q26 ガイダンス: 売上 US$52.3–54.3bn、粗利率 65–67%、営業利益率 56.5–58.5%、前提為替 31.8。通期 2026年は US$建てで約 +44%(前回は「40% 超」) — [同 6-K](https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm)【開】; [3Q26 Transcript](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf)【開】
- 粗利率が前期比 1.3pt 低下した主因は 2nm 立ち上げの希薄化。CEO は「2027年に向けた事業計画は慎重(prudent)」「消費者向け・価格に敏感な分野は部品価格上昇で厳しい」と発言 — [3Q26 Transcript](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf)【開】
- 2026年10月売上 NT$586.89bn(+14.7% MoM、+59.7% YoY)、1–10月累計 NT$4,485.62bn(+43.3%) — [TSMC Form 6-K 2026-11-10](https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000796/tsm-revenue20261110.htm)【開】

### Inferences
- 10月の 1 か月で 4Q ガイダンス(NT$1,663–1,727bn、31.8 換算)の 34–35% を計上しており、ガイダンス達成に向けて順調。ただし実勢の為替は 32.9 前後で、US$建てでは目減りする。

### Gaps
- 11月売上は 2026-12-10 公表予定([Financial Calendar](https://investor.tsmc.com/english/financial-calendar)【検】)で、12/6 時点では未公表。

## T2: TSMC の capex・海外工場の希薄化・FCF 倍率

### Takeaway
capex $60–64bn は経営陣の発言どおり。海外工場の希薄化 3–4pt は「今後数年」「5年間の後半」という表現で、2026年は約 2%。「2027年から」と年を切ったのは質問したアナリストで、会社は年を明言していない。FCF 倍率 41倍は台湾上場株の時価総額で計算した値で、ADR の株価で買う投資家にとっては約 46倍だった。

### Cited Findings
- CFO「we reiterate our full year 2026 capital budget to be between USD60 billion and USD64 billion」「CapEx … from 2026 to 2028 … even more significantly higher than the past three years」。2027年以降の金額は「too early」 — [3Q26 Transcript](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf)【開】
- 2026年1月時点の capex 予算は US$52–56bn(その後引き上げ) — [検索結果: TSMC 4Q25 関連](https://pr.tsmc.com/english/news/3281)【検】
- CFO「we now expect the gross margin dilution from the ramp-up of our overseas fabs to be closer to 2% for the full year 2026」「we expect the dilution from our overseas fabs to widen to 3% to 4% in the next few years」。質疑では「the latter part of the five-year period … 3 to 4 percentage points, and that still remains the case」。「3% to 4% starting from 2027」は UBS アナリストの質問中の言い回し — [3Q26 Transcript](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf)【開】
- 四半期 FCF(NT$bn): 4Q25 368.60、1Q26 348.21、2Q26 287.36、3Q26 476.56(合計 1,480.73)。3Q26 営業 CF 919.77、capex 443.21(US$13.84bn)、1–9月 capex US$40.64bn。希薄化後加重平均株式数 25,932百万株 — [3Q26 Management Report](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf)【開】
- 2330.TW 終値: 11/13 NT$2,350、12/4 NT$2,260。USD/TWD: 11/13 32.939、12/4 32.918 — Yahoo Finance chart API(2026-12-06 追加取得、price_data.md と同じ取得元)
- stockanalysis の表示: 時価総額 $1.85兆・P/FCF 41.13(11/14 取得)【旧】、$1.77兆・P/FCF 39.58・FCF $44.80bn(12/6 取得) — [stockanalysis TSM statistics](https://stockanalysis.com/stocks/tsm/statistics/)【開】
- 11/10 の取締役会: 資本支出枠 約 US$40,926.70m、3Q26 配当 NT$9.0/株(除権 2027-03-11)、投資会社設立 最大 $500m、Anthropic(IPO 価格で)・OpenAI 優先株に各最大 $500m — [TSMC Form 6-K 取締役会決議](https://www.sec.gov/Archives/edgar/data/1046179/000104617926000797/tsm-boardx202611xx.htm)【開】

### Inferences
- 自前計算(時価総額 ÷ 直近4四半期 FCF NT$1,480.73bn):

| 基準日 | 台湾株ベース時価総額 | 倍率 | ADR ベース時価総額 | 倍率 | ADR プレミアム |
|---|---:|---:|---:|---:|---:|
| 2026-11-13 | NT$60.94兆(US$1.85兆) | 41.2倍 | US$2.07兆(NT$68.12兆) | 46.0倍 | 11.8% |
| 2026-12-04 | NT$58.61兆(US$1.78兆) | 39.6倍 | US$1.86兆(NT$61.19兆) | 41.3倍 | 4.4% |

- stockanalysis の時価総額は台湾株価ベース(11/13 で $1.85兆、自前計算と一致)。PDF の「約41倍」はこの値に一致する。ADR($398.73)を買う前提の対話であれば、実質的な負担は 46倍だった。
- FCF は 3Q26 に米国の投資税額控除の入金(その他投資収入 NT$198.74bn、FCF には含まれない)があった一方、capex が 2Q の NT$496bn から NT$443bn に減っており、四半期の振れが大きい。

### Gaps
- 12/4 のアリゾナ第5工場起工と「$100bn 追加か、総額 $265bn のままか」の食い違いは検索結果のみ([Taipei Times 2026-12-06](https://www.taipeitimes.com/News/front/archives/2026/12/06/2003868958)【検】、[The Star 2026-12-05](https://www.thestar.com.my/tech/tech-news/2026/12/05/tsmc-says-it-has-not-increased-investment-in-arizona-factory-)【検】)。本文は未確認。

## T3: TSM(ADR)の株価と PER

### Takeaway
株価は正確。「予想PER 19.0倍」は stockanalysis の表示(19.04)と一致するが、今期(FY2026)予想なら 23.7倍、来期(FY2027)予想なら 17.5倍で、19.0倍はその中間の NTM 型である。

### Cited Findings
- 終値: 11/13 $398.73、12/4 $358.41(−10.1%) — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- 四半期 EPS(NT$): 4Q25 19.50、1Q26 22.08、2Q26 27.25、3Q26 29.43(合計 98.26) — [TSMC 4Q25](https://pr.tsmc.com/english/news/3281)【検】; [TSMC 1Q26](https://pr.tsmc.com/english/news/3297)【検】; [3Q26 Management Report](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf)【開】
- コンセンサス EPS(NT$、non-GAAP、アナリスト 40 人): FY2026E 110.63(+67.0%)、FY2027E 149.95(+35.6%) — [stockanalysis TSM forecast](https://stockanalysis.com/stocks/tsm/forecast/)【開】(2026-12-06 取得)
- stockanalysis 表示: 11/14 取得 trailing 26.91(EPS $14.82)/ forward 19.04【旧】。12/6 取得 trailing 24.31(EPS $14.74)/ forward 17.26、発行済 25.93bn 株 — [stockanalysis TSM statistics](https://stockanalysis.com/stocks/tsm/statistics/)【開】

### Inferences
- 自前計算(ADR 価格を NT$/株に換算: 11/13 NT$2,626.8、12/4 NT$2,359.6):

| 基準日 | 実績(EPS NT$98.26) | 今期 FY2026E(110.63) | 来期 FY2027E(149.95) | stockanalysis forward |
|---|---:|---:|---:|---:|
| 2026-11-13 ADR | 26.7倍 | 23.7倍 | 17.5倍 | 19.04【旧】 |
| 2026-11-13 台湾株 | 23.9倍 | 21.2倍 | 15.7倍 | — |
| 2026-12-04 ADR | 24.0倍 | 21.3倍 | 15.7倍 | 17.26 |
| 2026-12-04 台湾株 | 23.0倍 | 20.4倍 | 15.1倍 | — |

- forward 19.04 から逆算した EPS は $20.94/ADR(NT$138/株)。12/4 の 17.26 から逆算すると $20.77 でほぼ同じなので、11/13 の 19.0倍という表示は 12/6 に開いたページとも整合する。

### Gaps
- 11/13 時点のコンセンサス EPS そのものは取得できない(12/6 取得値で代用)。

## A1: ASML 2026年7–9月期の業績

### Takeaway
売上・粗利率・インストールベース売上の 3 点とも一次資料と一致。受注額は 2026年から四半期開示をやめており、3Q26 の net bookings と EUV 受注は「非開示」が正しい答えである。

### Cited Findings
- 3Q26: 総売上 €11,662.0m、粗利益 €6,699.8m(57.5%)、純利益 €4,960.4m、EPS €12.95(希薄化後 €12.93)。Net system sales €8,373.2m、Net service and field option sales €3,288.8m。リソグラフィ装置 121 台(新品 113、中古 8)。営業 CF €11,797.6m — [ASML Form 6-K プレスリリース](https://www.sec.gov/Archives/edgar/data/0000937966/000162828026065813/pressreleasefinancialresul.htm)【開】; [同 財務諸表](https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/financial_statementsxusx.htm)【開】
- 2Q26: 総売上 €9,326.5m、粗利率 54.0%、純利益 €2,917.6m、EPS €7.59。1–9月: 売上 €29,755.4m、純利益 €10,634.7m、EPS €27.67 — [同 財務諸表](https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/financial_statementsxusx.htm)【開】
- ガイダンス: 4Q26 売上 €14.2–15.2bn、粗利率約 57%、IBM 売上 約 €3.7bn、R&D 約 €1.2bn、SG&A 約 €0.4bn。通期 2026 売上 €44–45bn、粗利率約 56% — [ASML Form 6-K プレスリリース](https://www.sec.gov/Archives/edgar/data/0000937966/000162828026065813/pressreleasefinancialresul.htm)【開】; [同 プレゼン資料](https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/a2026_10x14xpresentation.htm)【開】
- 2027年以降: 「our supply as currently planned for both 2027 and 2028 will not fully meet the demand of our customers」。2027年に低 NA EUV と液浸 DUV の能力を 30% 増、2028年はそれ以上を検討。一部顧客は 2029–2030年分の発注に関心。長期見通しの更新は 2027-06-10 の Capital Markets Day — 同上【開】
- 3Q の自社株買い 約 €4.1bn(2026–2028 プログラム)、中間配当 €1.88/株(11/4 支払) — 同上【開】
- 受注開示: CFO が 2025年1月に「受注は 2025年まで四半期開示、2026年からは受注残を年 1 回開示」と表明。4Q25 の €13.2bn が最後の四半期受注 — [The Star 2025-01-30](https://www.thestar.com.my/tech/tech-news/2025/01/30/asml-to-stop-publishing-most-closely-watched-metric---bookings)【検】; [Bloomberg 2026-04-14](https://www.bloomberg.com/news/articles/2026-04-14/asml-shares-get-harder-to-value-as-firm-stops-disclosing-orders)【検】
- 中国向け: 3Q26 は装置売上の 23%(2Q26 14%、3Q25 42%)。台湾 32%、韓国 31%、米国 13%。通期 2026年は総売上の約 20% の見通し(CFO Dassen) — [XenoSpectrum 2026-10-14](https://xenospectrum.com/en/asml-china-sales-q3-2026/)【開】(ASML のプレゼン資料を引用する二次記事)

### Inferences
- IBM 売上比率は 3,288.8 ÷ 11,662.0 = 28.2%。
- 3Q の純利益は粗利益の伸び以上に増えている。粗利益 €6.70bn から R&D・SG&A(ガイダンス水準で約 €1.6bn)と税 17% を引くと約 €4.2–4.3bn で、報告値 €4.96bn との差 約 €0.7bn はプレスリリースに説明がない(営業外の利益の可能性。未確認)。

### Gaps
- 3Q26 の net bookings、EUV 受注額: 会社が非開示。確認不能。
- EUV 売上高、ロジック/メモリ比率: SEC 提出のプレゼン資料はスライド画像で本文が読めず未確認(検索結果では EUV 装置売上 €4.1bn、High-NA 1 台との記載があるが二次情報で未確認)。
- 中国比率の一次確認: ASML プレゼン資料のグラフ値は読めず、二次記事 1 本(複数記事で 23% は一致)に依拠。

## A2: ASML の株価と PER

### Takeaway
株価は正確。「予想PER 23.4倍」は実質的に 2027年予想 EPS で割った値で、2026年予想なら 32.7倍である。

### Cited Findings
- 終値: 11/13 $1,495.16、12/4 $1,323.35(−11.5%) — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md。EUR/USD は 11/13 1.1050、12/4 1.0813(同 API、追加取得)
- コンセンサス EPS(€、non-GAAP、アナリスト 36 人): FY2026E 41.37(+67.4%)、FY2027E 56.98(+37.7%)。FY2025 実績 24.71 — [stockanalysis ASML forecast](https://stockanalysis.com/stocks/asml/forecast/)【開】(2026-12-06 取得)
- stockanalysis 表示: 11/14 取得 trailing 38.79(EPS $38.55)/ forward 23.44 / 時価総額 $564.94bn【旧】。12/6 取得 trailing 34.95(EPS $37.86)/ forward 21.62 / 時価総額 $511.88bn / 発行済 383.10百万株 / P/FCF 22.34 — [stockanalysis ASML statistics](https://stockanalysis.com/stocks/asml/statistics/)【開】

### Inferences
- 直近4四半期 EPS は約 €35.0(1–9月 €27.67 + 4Q25 約 €7.3。4Q25 は stockanalysis の TTM 値からの逆算)。
- 自前計算: 11/13(€1,353.09)実績 38.6倍、FY2026E 32.7倍、FY2027E 23.7倍。12/4(€1,223.85)実績 34.9倍、FY2026E 29.6倍、FY2027E 21.5倍。
- forward 23.44 の逆算 EPS は €57.7 で FY2027E(€56.98)とほぼ同じ。11月中旬時点の「今後 12 か月」はほぼ 2027年に重なるため。

### Gaps
- 4Q25 の EPS は一次資料を開いていない(逆算値)。

## B1: Broadcom FY2026 第3四半期

### Takeaway
数値はすべて 8-K と一致。会計四半期は 2026-05-04〜2026-08-02 の 13 週なので「5–7月期」が実態に近く、「6–8月期」は誤り。AI 受注残の金額は 3Q の説明会では確認できなかった。

### Cited Findings
- FY2026 3Q(2026-08-02 締め): 売上 $29,591m(+86%)、AI 半導体売上 $16.7bn(+221% YoY、+54% QoQ)、半導体ソリューション $20,839m(70%、+127%)、インフラソフトウェア $8,752m(30%、+29%)、GAAP 純利益 $13,088m・EPS $2.68、non-GAAP 純利益 $16,372m・EPS $3.32、営業 CF $14.2bn、FCF $13.7bn(売上比 46%)。配当 $0.65/株 — [Broadcom Form 8-K Ex.99.1](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000076/avgo-08022026x8kxex99.htm)【開】
- 4Q ガイダンス: 売上 約 $34.8bn(+93%)、AI 半導体 $21.7bn(+236%、CEO コメント)、non-GAAP 営業利益率 約 66% — 同上【開】。粗利率 約 73%(前年 78%)、non-GAAP 税率 約 16%、希薄化後株式数 約 4.94bn — [Webull 掲載の説明会書き起こし](https://www.webull.com/news/15511095937917952)【開】(自動書き起こし、誤記あり)
- 残存履行義務 $179.2bn(2026-08-02 時点、約 25% を今後 12 か月で計上)。発行済 4,773,629,865 株(2026-08-28)。負債元本 $61,079m — [Broadcom Form 10-Q](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000080/avgo-20260802.htm)【開、Note 7 まで】
- セグメント営業利益(3Q): 半導体 $12,770m、ソフトウェア $7,325m。株式報酬 $2,019m、無形資産償却 $2,006m — [10-Q セグメント情報 R52](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000080/R52.htm)【開】
- XPU 顧客: CEO「Our six XPU customers」「four of them are just simply going to be huge」。名前が出たのは Google、Anthropic、OpenAI、Meta。「Anthropic is on track to become our largest XPU customer in 2027」。OpenAI 向け Jalapeño は 3Q に出荷開始、2027年 1.3GW、2028年 5GW 超の見通し。AI 売上見通し: FY2026 $58bn、FY2027 約 $115bn(供給確保済み)、FY2028 約 $230bn(line of sight) — [Webull 掲載の説明会書き起こし](https://www.webull.com/news/15511095937917952)【開】; [Nasdaq 要約](https://www.nasdaq.com/articles/broadcom-q3-earnings-call-highlights)【検】
- 顧客集中(3Q): 販売代理店 1 社への直接販売が売上の 50%、上位 5 エンド顧客が約 55%(2Q は 42%/約 45%、1Q は 42%/約 50%) — [autobound.ai の 10-Q 要約](https://www.autobound.ai/companies/broadcom/10-q)【開】(二次の集計サイト)
- Anthropic は 2027年から Broadcom 経由で約 3.5GW の TPU ベース計算資源を利用(2026-04-06 付 8-K) — [Broadcom Form 8-K](https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm)【検】
- 4Q・通期決算は 2026-12-09(水)引け後、説明会は太平洋時間 14:00。告知は 2026-11-09 — [Broadcom IR](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026)【検】; [stockanalysis AVGO statistics](https://stockanalysis.com/stocks/avgo/statistics/)【開】

### Inferences
- 前年同期の締め日は 2025-08-03 なので、FY2026 3Q は 2026-05-04 から 08-02 まで。対話内の「5–7月期」はほぼ正しく、「6–8月期」は 1 か月ずれている。
- 上位 5 顧客 約 55%・XPU 顧客 6 社という構成は、少数の AI 顧客への依存度が四半期ごとに高まっていることを示す(1Q 約 50% → 3Q 約 55%、二次情報ベース)。

### Gaps
- 顧客集中の数値は 10-Q 本文(MD&A)で未確認。WebFetch では 10-Q の前半(Note 7 まで)しか読めず、XBRL の R ページにも該当表が無かった。一次確認が必要。
- AI 受注残(backlog)の金額: 3Q の説明会書き起こしに記載なし。確認不能。
- XPU 顧客 6 社のうち残り 2 社の社名: 確認不能。

## B2: AVGO の株価と PER

### Takeaway
株価は正確。「予想PER 19.9倍」は stockanalysis の表示(19.94)と一致し、non-GAAP の NTM 型 EPS 約 $17.4 が分母。実績 PER 44倍は GAAP ベースで、non-GAAP なら 35.6倍である。

### Cited Findings
- 終値: 11/13 $347.01、12/4 $317.18(−8.6%) — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- 四半期 EPS(GAAP / non-GAAP): FY25 4Q $1.74 / $1.95、FY26 1Q $1.50 / $2.05、2Q $1.91 / $2.44、3Q $2.68 / $3.32。FCF: $7,466m、$8,010m、$10,262m、$13,665m — [FY25 4Q](https://www.sec.gov/Archives/edgar/data/1730168/000173016825000116/avgo-11022025x8kxex99.htm)【検】; [FY26 1Q 8-K](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000011/avgo-02012026x8kxex99.htm)【開】; [FY26 2Q 8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000051/avgo-05032026x8kxex99.htm)【開】; [FY26 3Q 8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000076/avgo-08022026x8kxex99.htm)【開】
- コンセンサス EPS(non-GAAP、アナリスト 44 人): FY2026E $11.65(+70.9%)、FY2027E $19.27(+65.4%)。売上 FY2026E $105.96bn、FY2027E $174.35bn — [stockanalysis AVGO forecast](https://stockanalysis.com/stocks/avgo/forecast/)【開】(2026-12-06 取得)
- stockanalysis 表示: 11/14 取得 trailing 44.29(GAAP EPS $7.83)/ forward 19.94 / 時価総額 $1.66兆【旧】。12/6 取得 trailing 40.49 / forward 18.29 / 時価総額 $1.51兆 / 発行済 4.77bn 株 / P/FCF 38.43 / FCF $39.40bn — [stockanalysis AVGO statistics](https://stockanalysis.com/stocks/avgo/statistics/)【開】

### Inferences
- 直近4四半期 EPS: GAAP $7.83、non-GAAP $9.76。直近4四半期 FCF $39,403m。
- 自前計算: 11/13 GAAP 実績 44.3倍、non-GAAP 実績 35.6倍、FY2026E 29.8倍、FY2027E 18.0倍、時価総額 $1,656.5bn(4,773.6百万株)、P/FCF 42.0倍。12/4 は順に 40.5倍、32.5倍、27.2倍、16.5倍、$1,514bn、38.4倍。
- FY2026 は 2026-11-01 に終了済みで、12/9 の決算で FY2026E は実績に置き換わる。以後の「予想 PER」は FY2027E(現在 $19.27)が基準になる。

### Gaps
- 11/13 時点のコンセンサス EPS そのものは取得できない(12/6 取得値で代用)。

## S1: SK hynix 2026年7–9月期の業績

### Takeaway
売上・営業利益とも会社発表と一致。ただし純利益は営業利益の半分以下(₩39.8兆)で、為替と投資資産の評価損 計 ₩32.6兆が営業外で発生している点は主張に含まれていない。

### Cited Findings
- 3Q26(K-IFRS 連結、監査前の速報値): 売上 ₩104.6155兆(+32% QoQ、+328% YoY)、営業利益 ₩83.3338兆(+38% QoQ、+632% YoY)、営業利益率 80%、純利益 ₩39.7756兆(純利益率 38%)。2Q26 は売上 ₩79.3187兆、営業利益 ₩60.5426兆、純利益 ₩93.9226兆 — [SK hynix Newsroom 2026-10-28](https://news.skhynix.com/en/q3-2026-business-results/)【開】; [PR Newswire 転載](https://www.webull.com/news/15822865136734208)【開】
- 営業外: 純損失 ₩32.63兆(為替関連 ₩11.63兆、投資資産 ₩22.92兆)、法人税 ₩10.93兆、基本 EPS ₩54,773。粗利率 86%、EBITDA ₩87.68兆。製品別: DRAM 75%、NAND 24%。DRAM は出荷 +約 10%・ASP +20% 台後半、NAND は出荷微減・ASP +20% 台半ば。4Q 見通し: DRAM 出荷 +20% 台半ば、NAND +1 桁半ば — [Investing.com の決算スライド要約 2026-10-27](https://www.investing.com/news/company-news/sk-hynix-q3-2026-slides-revenue-tops-100t-80-margin-on-ai-boom-93CH-4977357)【開】
- HBM: HBM4 の出荷が本格化、4Q に出荷量・売上とも HBM3E を上回り主力に。M15X を年末までに最大能力へ。主要 14 社と長期契約(通常 5 年)、2027–2028年の生産能力の 50% 超をカバー、価格は合意レンジ内で市況を反映。「需要が供給を上回る構造は 2030年まで続く」 — [SK hynix Newsroom](https://news.skhynix.com/en/q3-2026-business-results/)【開】
- HBM シェア(売上ベース、Counterpoint): 2Q26 SK hynix 50%(2Q25 は 64%)、Samsung 33%、Micron 18% — [Counterpoint 2026-09-02](https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share)【開】。3Q26 の DRAM 全体は Samsung 38%、SK hynix 29%、Micron 21%、CXMT 9% — [EE Times Japan 2026-11-10](https://eetimes.itmedia.co.jp/ee/articles/2611/10/news019.html)【検】
- 設備投資: 龍仁(Yongin)第1期は 2027年に本格稼働、投資は「大幅に増加」。2027年の capex は 2026年比で大幅増 — [SK hynix Newsroom](https://news.skhynix.com/en/q3-2026-business-results/)【開】; [Webull 掲載の説明会要約 2026-10-28](https://www.webull.com/news/15824788372456448)【開】。2026年の投資額は「40兆ウォン台後半」(7月の 2Q 説明会) — [検索結果](https://en.edaily.co.kr/news/eda202607295226/)【検】。直近 12 か月の capex は ₩42.87兆 — [stockanalysis](https://stockanalysis.com/quote/krx/000660/statistics/)【開】
- 株主還元: 2026年 約 ₩100兆(現金配当 ₩30兆以上、自社株買い・消却 ₩60兆以上)。3Q 配当 ₩20,000/株(計 ₩14兆、うち ₩10,000 は Kioxia 投資益に伴う特別配当)、3Q の自社株買い ₩20兆(₩10兆は消却、約 ₩10兆は従業員報酬用)。現金 ₩114.5兆、借入 ₩15.8兆、純現金 ₩98.7兆。Solidigm の IPO 検討は中止 — [SK hynix Newsroom](https://news.skhynix.com/en/q3-2026-business-results/)【開】

### Inferences
- 営業利益率は 83.3338 ÷ 104.6155 = 79.7%。
- 2Q は投資資産評価益 ₩63.3兆(検索結果ベース)で純利益が膨らみ、3Q は逆に評価損。純利益と EPS は営業実態より振れが大きい。

### Gaps
- 3Q26 の HBM シェア: 該当四半期の数値は見つからず(Counterpoint は 2Q26 まで)。Counterpoint は「2027年に Samsung が HBM 首位」と予想しているとの記述あり【検】。
- 投資資産評価損 ₩22.92兆の対象資産: 会社は明示していない。確認不能。
- 2026年・2027年の capex の具体額: 3Q 説明会では非開示。

## S2: SK hynix の株価と PER

### Takeaway
株価は正確。「予想PER 2.4倍」は stockanalysis の表示(2.44)と一致し、コンセンサスどおりなら計算上は成立する。ただし前提は「2027年の 1 株利益が直近 12 か月の約 2 倍(₩537,800)」という予想で、株価は 6月高値(終値 ₩2,919,000)から 11/13 時点で約 58% 下げており、市場がこの予想をそのまま信じていないことを示す。

### Cited Findings
- 終値: 11/13 ₩1,216,000、12/4 ₩1,253,000(+3.0%)。年初来 +92.5%、終値ベースの高値は ₩2,919,000(2026-06-22) — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- コンセンサス(non-GAAP、アナリスト 40 人): EPS FY2026E ₩358,807(+494%)、FY2027E ₩537,800(+49.9%)。売上 FY2026E ₩364.57兆、FY2027E ₩584.03兆。営業利益 FY2026E ₩285.38兆 — [stockanalysis SK hynix forecast](https://stockanalysis.com/quote/krx/000660/forecast/)【開】(2026-12-06 取得)
- stockanalysis 表示: 11/14 取得 時価総額 ₩886.30兆 / trailing 4.66(EPS ₩261,162)/ forward 2.44【旧】。12/6 取得 時価総額 ₩891.03兆 / 発行済 711.12百万株 / trailing 4.73 / forward 2.51 / P/FCF 7.21 / 純現金 ₩96.34兆 — [stockanalysis SK hynix statistics](https://stockanalysis.com/quote/krx/000660/statistics/)【開】

### Inferences
- 自前計算: 11/13 FY2026E 3.39倍、FY2027E 2.26倍、forward 2.44 の逆算 EPS は約 ₩498,000。12/4 は FY2026E 3.49倍、FY2027E 2.33倍。
- 時価総額(11/13): 当時の表示 ₩886.3兆(逆算で約 729百万株)、現行の 711.12百万株で計算すると ₩864.7兆。USD/KRW 1,333.78 で約 US$650–665bn。
- 2.4倍が「計算上もっともらしい」根拠: 3Q の営業利益 ₩83.3兆を年率にすると ₩333兆、税 22% 控除後で約 ₩260兆、711百万株で割ると約 ₩365,000/株 → 現在の利益水準が続くだけで PER は約 3.3倍。2.4倍(EPS 約 ₩498,000)はそこからさらに約 36% の増益を織り込んだ値。
- 割安に見える理由の整理: メモリは市況産業で、DRAM 契約価格の上昇率は鈍化し NAND は下落に転じている(market_timeline.md の M5)。低 PER は「利益がピークに近い」という市場の見方の裏返しで、割安の証拠とは限らない。

### Gaps
- 発行済株式数が 11/14 の約 729百万株から 711百万株に減った理由(₩40兆の自社株買い分の消却とみられる)は一次資料で未確認。

## X1: trailing PER ÷ forward PER による「予想 EPS 成長率」

### Takeaway
割り算自体は合っているが、「来期の増益率」ではない。分子が過去 12 か月の実績、分母が今後 12 か月の予想で、Broadcom は GAAP の実績と non-GAAP の予想を混ぜているため +122% は過大。基準を揃えると約 +78% である。

### Cited Findings
- 11/14 取得の表示値: AVGO 44.29 / 19.94、ASML 38.79 / 23.44、TSM 26.91 / 19.04、SK hynix 4.66 / 2.44【旧】。12/6 取得: AVGO 40.49 / 18.29、ASML 34.95 / 21.62、TSM 24.31 / 17.26、SK hynix 4.73 / 2.51 — [stockanalysis 各 statistics ページ](https://stockanalysis.com/stocks/avgo/statistics/)【開】
- forecast ページの注記「EPS and Forward PE are based on non-GAAP adjusted numbers」 — [stockanalysis AVGO forecast](https://stockanalysis.com/stocks/avgo/forecast/)【開】
- Broadcom の GAAP と non-GAAP の差の主因: 3Q だけで株式報酬 $2,019m、無形資産償却 $2,006m、リストラ費用 $115m — [10-Q セグメント情報 R52](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000080/R52.htm)【開】
- TSMC の一時要因: 2Q26 の営業外に Vanguard International Semiconductor(VIS)株の売却益・評価益(その他損益 NT$67.43bn、3Q は NT$1.42bn) — [3Q26 Management Report](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf)【開】
- SK hynix の一時要因: 3Q26 に為替損 ₩11.63兆・投資資産評価損 ₩22.92兆 — [Investing.com 2026-10-27](https://www.investing.com/news/company-news/sk-hynix-q3-2026-slides-revenue-tops-100t-80-margin-on-ai-boom-93CH-4977357)【開】。2Q26 に投資資産評価益 ₩63.3兆 — [検索結果](https://456xresearch.substack.com/p/sk-hynix-q3-2026-deep-dive-80-operating)【検】

### Inferences
| 銘柄 | PDF の値 | 再計算(表示値の割り算) | 基準を揃えた成長率 | 今期→来期のコンセンサス | 歪みの要因 |
|---|---:|---:|---:|---:|---|
| Broadcom | +122% | +122%(44.29/19.94) | non-GAAP 実績 $9.76 → NTM $17.40: +78% | FY26E $11.65 → FY27E $19.27: +65% | 分子は GAAP(VMware 買収の無形資産償却、株式報酬を控除)、分母は non-GAAP |
| ASML | +65% | +65%(38.79/23.44) | 実績 €35.0 → FY27E €56.98: +63% | FY26E €41.37 → FY27E €56.98: +38% | 会計基準の不一致は小さい。3Q の純利益に説明のない上振れ 約 €0.7bn |
| TSMC | +41% | +41%(26.91/19.04) | 実績 NT$98.26 → NTM NT$138: +40% | FY26E NT$110.63 → FY27E NT$149.95: +36% | 2Q26 の VIS 株売却益・評価益(約 NT$67bn)が実績 EPS を押し上げ。台湾ドル安 |
| SK hynix(参考) | — | +91%(4.66/2.44) | — | FY26E → FY27E: +50% | 2Q の評価益、3Q の評価損・為替損 |

- 3 社とも数値は「直近 12 か月 → 今後 12 か月」の変化で、実績側には 1 年前の低い四半期が含まれる。「来期 EPS が +122% 増える」という読み方は誤り。

### Gaps
- stockanalysis の Forward PE の正確な定義(NTM か、どの時点の予想か)はページ上で確認できず、逆算からの推定。

## X2: 2026年の株式分割・ADR 比率変更

### Takeaway
4 銘柄とも 2026年に株式分割はなく、TSM の ADR 比率(1 ADR=5 株)も変わっていない。唯一の変化は SK hynix が 2026年7月に Nasdaq へ ADR を新規上場したこと(10 ADR=1 株)。

### Cited Findings
- 最終分割日: TSM 2009-07-15(1.00499:1)、ASML 2012-11-29(1:1.3 の併合)、AVGO 2024-07-15(10:1)、SK hynix 2003-03-31(併合) — [stockanalysis 各 statistics ページ](https://stockanalysis.com/stocks/tsm/statistics/)【開】
- 2025-11-28〜2026-12-04 に分割イベントの記録なし — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md(第5節)
- TSM: 3Q26 EPS NT$29.43、ADR あたり US$4.60、平均為替 31.98 — [3Q26 Management Report](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf)【開】
- SK hynix: 2026-03 に SEC へ非公開で登録届出 — [CNBC 2026-03-25](https://www.cnbc.com/2026/03/25/sk-hynix-confidential-us-listing-adr-ai-memory.html)【開】。ADR は $149 で値決め、177.9百万 ADR、10 ADR=普通株 1 株、調達額 約 $26.5bn、7/10 に条件付取引(SKHYV)、7/13 から SKHY で通常取引、主市場はソウルのまま — [NST 2026-07](https://www.nst.com.my/amp/business/corporate/2026/07/1484990/sk-hynix-raises-us265-billion-us-offering-after-pricing-adrs)【検】; [Seoul Economic Daily 2026-07-09](https://en.sedaily.com/finance/2026/07/09/sk-hynix-adr-offering-draws-7-fold-demand-in-strong-debut)【開】

### Inferences
- NT$29.43 × 5 ÷ 31.98 = US$4.60 で、TSM の ADR 比率は 3Q26 時点でも 5 株。
- 177.9百万 ADR は普通株 約 17.8百万株(発行済の約 2.5%)に相当。KRX の株価(₩1,216,000)はこの ADR 上場の影響を受けておらず、分割調整は不要。

### Gaps
- SK hynix の ADR の裏付けが新株か自己株式か: 未確認(記事は「調達資金を設備投資に充当」とするのみ)。
- ASML・Broadcom について「分割なし」を会社資料で直接確認はしていない(データサイトと価格 API による確認)。

## X3: 2026-11-14〜12-06 の動き

### Takeaway
4 社とも決算・ガイダンスの変更はない。株価の大きな動きの大半は Nvidia 起因の市場全体の変動で、個別材料は ASML の対中輸出規制法案、SK hynix の 11/25 急落と自社株買い倍増、Broadcom の 12/4 下落(OpenAI 報道)、TSMC のアリゾナ投資額をめぐる混乱である。次の節目は 12/9(Broadcom 決算)と 12/10(TSMC 11月売上)。

### Cited Findings
- 株価(11/13 → 12/4): TSM $398.73 → $358.41(−10.1%)、ASML $1,495.16 → $1,323.35(−11.5%)、AVGO $347.01 → $317.18(−8.6%)、SK hynix ₩1,216,000 → ₩1,253,000(+3.0%)。11/20: TSM −9.5%、AVGO −12.2%。11/23: TSM +14.1%、ASML +9.3% — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- TSMC: 10月売上 NT$586.89bn(11/10 公表) — [Form 6-K](https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000796/tsm-revenue20261110.htm)【開】。11/10 取締役会の決議(配当 NT$9.0、資本支出枠 US$40.93bn、Anthropic・OpenAI への出資枠) — [Form 6-K](https://www.sec.gov/Archives/edgar/data/1046179/000104617926000797/tsm-boardx202611xx.htm)【開】。11月売上は 12/10 公表予定 — [Financial Calendar](https://investor.tsmc.com/english/financial-calendar)【検】。2Q26 配当 NT$7.00 の権利落ちは 12/10 — [3Q26 Management Report](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf)【開】
- TSMC: 12/4 のアリゾナ第5工場起工式で Wei 会長が「$100bn 追加」と発言、Trump 大統領が総額 $365bn と述べ、TSMC は「米国投資は $265bn のまま、$100bn は既に含まれる」と説明 — [Taipei Times 2026-12-06](https://www.taipeitimes.com/News/front/archives/2026/12/06/2003868958)【検】; [TechCrunch 2026-12-04](https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/)【検】
- Broadcom: 4Q 決算は 12/9 引け後 — [Broadcom IR](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026)【検】。12/4 は −7.82%($317.18)。WSJ が「OpenAI の年率売上が約 $50bn で頭打ち、社内目標を約 20% 下回る」と報道 — [JournalArta 2026-12-05](https://journalarta.com/en/2026/12/05/broadcom-drops-7-82-as-openai-sales-concerns-weigh-on-chip-stocks/)【検】
- ASML: 米国の MATCH Act(液浸 DUV の対中販売と既設機の保守を制限する案)。年次国防権限法への添付を協議、12 月中旬に採決見込み。オランダ外相は「輸出管理は自国で決める」と発言。JPMorgan は成立時に 2028年売上が予想比 約 10% 減と試算 — [Asia Times 2026-11](https://asiatimes.com/2026/11/us-match-act-may-idle-asmls-duv-machines-in-china/)【検】; [Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/asml-could-lose-10-projected-204346049.html)【検】; [TradingKey 2026-11-25](https://www.tradingkey.com/news/market-movers/262322354-market-movers-asml-20261125)【開】
- SK hynix: 11/25 に −11.05%(₩1,030,000)、KOSPI −6.16%。Micron の目標株価引き下げ、NAND 見通し悪化、Goldman Sachs の目標株価引き下げ(₩200万、11/22 付)が材料 — [GuruFocus](https://www.gurufocus.com/news/9220384/sk-hynix-stocks-sink-1105-despite-80-operating-margin)【検】。11/27 に 1 日の自社株買いを 35 万株→70 万株へ倍増と公告(₩20兆の枠、2027-01-28 まで)、MSCI 新興国指数の比率 4.49%→4.61%、11/30 に +11.44%(₩1,237,000) — [Aju Press 2026-11-28](https://www.ajupress.com/view/20261128150240841)【検】; [Longbridge](https://longbridge.com/en/news/307140788)【検】
- 11/20 の急落と 11/23 の急騰は Nvidia の会計調査報道と CEO 復帰による市場全体の動き — market_timeline.md(M3、同じ調査フォルダ内)

### Inferences
- 11/13 以降の下落率は TSM・ASML・AVGO とも 9〜12% で SOX 指数(−7.7%、market_timeline.md M5)より大きい。SK hynix だけがプラスなのは自社株買いの倍増と指数要因による。
- ASML は 3 社の中で唯一、業績と無関係の政策リスク(MATCH Act)が新たに加わった。中国は 2026年売上の約 20% で、保守まで制限されると継続収入(インストールベース売上)に影響する。

### Gaps
- ASML の 11/25 の下落率: 記事は「約 6%」「−7.01%」とするが、price_data.md の Nasdaq 終値は 11/24 −3.4%、11/25 −2.5%。記事は場中またはアムステルダム市場の値とみられ、終値とは一致しない。
- Broadcom の 11/20(−12.2%)に固有の材料は見つからず、市場全体の急落と判断(固有材料の有無は未確認)。
- 12/4 の TSMC・Broadcom 関連ニュースは検索結果のみで本文未確認。
- Broadcom の事前発表(pre-announcement)は無いと判断: SEC の 8-K 一覧([EDGAR](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001730168&type=8-K&dateb=&owner=include&count=10)【開】、2026-12-06 閲覧)で最新は 2026-10-27(Item 2.03、債務の発生)で、11/14〜12/6 の提出は無い。10/27 の債務の内容は未確認。
