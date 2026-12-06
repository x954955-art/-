# 外部視点のベースレート集 — AI・半導体株 5〜10年シナリオ用(2026-12-06)

凡例: 【確認済】= 本セッションで出典本文を読んだ。【要約のみ】= 検索結果の要約で見たが本文未読。【未確認(出典未読)】= 記憶値。

## 1. 超大型企業の売上成長の持続性
- 確認できた数値【確認済】: 世界時価総額上位1,000社、1950-2015、インフレ調整後。"as firm size increases the mean and median growth rates decline, as does the standard deviation"。
  - 全標本: 3年CAGR 平均8.1%/中央値5.4%、5年 6.9%/5.2%、10年 5.8%/4.9%。5年で>20%は8.5%、10年で>20%は4.5%。
  - 基準売上>$50B(2015年ドル): 5年 平均1.0%/中央値1.5%/SD8.3%、10年 平均0.8%/中央値1.1%。5年で>20%は17/1,810=0.9%、>15%は3.2%、>10%は10.2%、マイナス39.0%。10年で>20%は0/1,099、>15%は0.9%、>10%は3.9%。3年で>20%は2.7%。
  - 基準売上>$25B: 5年で>20%は92/4,472=2.1%。3年で>45%は14/5,197=0.3%。
- 出典: Mauboussin, Callahan, Majd "The Base Rate Book" (Credit Suisse, 2016-09-26) https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf (第三者サイトの複製)
- 適用: NVIDIA(FY2026売上$215.9B)、Alphabet、Amazon、TSMC、Broadcom の2031/2036売上。NVIDIA が5年20%なら$537B、10年20%なら$1.34T で、後者は標本に前例がない。
- 限界: 実質成長率なので名目では2〜3pt上乗せが要る。標本は2015年までで、NVIDIA の FY2023→FY2026(年率100.1%)のような事例を含まない。つまり足元がすでに分布の外であり、ベースレートは「あり得ない」ではなく「まれ」を示すにとどまる。>$100B 単独の表はない。Counterpoint Global の更新版は未取得。

## 2. 利益成長の持続性とアナリスト長期予想
- 確認できた数値【確認済】: "there is essentially no persistence or predictability in growth of earnings"。毎年中央値超を5年連続: 売上6.3%、営業利益3.6%、特別項目前利益3.0%(偶然3.1%)。10年連続: 売上0.9%、利益0.2%(偶然0.1%)。テクノロジー株でも利益5年連続は4.1%(331社中14社、偶然10社)。"only about 10 percent of firms grow at a rate in excess of 18 percent per year over 10 years"。IBES長期予想の最上位五分位: 予想22.4%に対し実現5年成長9.5%、最下位は6.0%に対し2%。最上位では5年目までに約38%が脱落。
- Base Rate Book の純利益(実質): 5年 中央値5.9%/SD20.2%、10年 中央値5.2%。10年で20-30%成長は5.1%、30-40%は1.5%。
- 出典: Chan, Karceski, Lakonishok, Journal of Finance 58(2), 2003 https://www.lsvasset.com/pdf/research-papers/Level+Persistence_of_Growth_Rates_FINAL.pdf
- 適用: 全銘柄のEPS成長外挿と、コンセンサス長期成長率(20%超)の利用。
- 限界: 標本は1998年まで。勝者総取り型の事業が増えた2010年代以降は持続性が高い可能性があるが、それを示す数値は今回確認していない。

## 3. マージン・資本利益率の平均回帰
- 確認できた数値【確認済】: 営業利益率の5年相関は Information Technology 0.62(Consumer Staples 0.89)、IT の営業利益率は中央値13%・平均15%(1950-2015、Base Rate Book)。
- 企業別(SEC XBRL 年次):
  - Micron: FY2018→FY2020 売上-29.5%、粗利率58.9%→30.6%。FY2022→FY2023 売上-49.5%、粗利率45.2%→-9.1%、営業利益率31.5%→-37.0%。FY2026 は売上$133.19B、粗利率80.7%、営業利益率74.6%。
  - NVIDIA: FY2008→FY2010 売上-18.8%、粗利率45.6%→34.3%、営業利益率20.4%→-3.0%。FY2022→FY2023 売上横ばい、粗利率64.9%→56.9%、営業利益率37.3%→15.7%。FY2026 は71.1%/60.4%。
  - Applied Materials: FY2007→FY2009 売上-48.5%、粗利率46.1%→28.5%、営業利益率24.4%→-7.9%。FY2018→FY2019 売上-12.5%。
  - Lam Research: FY2011→FY2013 営業利益率24.8%→3.3%。FY2023→FY2024 売上-14.5%でも営業利益率28.6%。
  - Intel: FY2021→FY2024 売上-32.8%、粗利率55.4%→32.7%、営業利益率24.6%→-22.0%(循環ではなく競争敗退型)。
- 出典: https://data.sec.gov/api/xbrl/companyfacts/CIK0000723125.json ほか(NVIDIA CIK0001045810、AMAT CIK0000006951、Lam CIK0000707549、Intel CIK0000050863)、2026-12-06取得
- 適用: SK hynix(Micron を類推)、NVIDIA・Broadcom・Cerebras、ASML・Camtek・ACM Research・Aehr、TSMC の終期マージン。
- 限界: 年次値なので四半期の谷はより深い。装置は2010年代以降の寡占化で谷が浅くなった。SK hynix・TSMC・ASML 自身の数値は今回取得していない。

## 4. 半導体サイクル
- 確認できた数値【確認済、WSTS月次データから計算】: 年間売上 2000年$204.4B→2001年$139.0B(-32.0%)、2009年-9.0%、2019年-12.0%、2023年-8.2%、2024年+19.7%、2025年$795.6B(+26.2%)。1987-2025の39年で平均10.3%/中央値8.1%/SD16.1%、マイナス9回(23.1%)。四半期ベースのピーク→トラフ: 2000Q3→2001Q4 -44.8%(新高値まで16四半期)、2008Q3→2009Q1 -36.6%(6)、2018Q3→2019Q1 -21.6%(11)、2021Q4→2023Q1 -21.7%(11)。7回の中央値は-21.7%、新高値まで11四半期。ローリング5年CAGRは中央値7.4%・最大23.4%、10年は中央値6.5%・最大17.5%・最小3.2%。30%超成長した年の翌年は +8.4%、+41.7%、-8.6%、-32.0%、+0.4%。
- 2026年1-9月は$1,241.2B、前年同期比+122.9%。過去最大の年成長(1995年+41.7%)を大きく超える。
- 装置【要約のみ】: SEMI 2009年$15.92B(-46%)、2023年$106.3B(-1.3%)。メモリ: 業界系列は未確認、Micron の実績は3を参照。DRAM 2018年約$100B→2019年約$62B は【未確認(出典未読)】。
- 出典: https://www.wsts.org/esraCMS/extension/media/f/WST/7849/WSTS-Historical-Billings-Report-Sep_2026.xlsx (Sep 2026)
- 適用: 全半導体銘柄の市場前提と bear の深さ・長さ。
- 限界: 過去のサイクルはPC・スマホ・在庫が主因で、今回は少数顧客の設備投資が主因。振幅の類推には5の capex の方が近い可能性がある。

## 5. 設備投資ブームと調整
- 通信【確認済だが当事者発言】: 北米キャリア capex は2000年約$90B→2002年約$30B(-66.7%)、"four to five more years of flat revenues"(Light Reading 2002-08-22 https://www.lightreading.com/network-technology/kalkhoven-it-s-the-end-user-stupid- )。Cisco の株価が2000年3月高値$80.06を終値で超えたのは2025年12月【要約のみ】。
- サプライヤー売上【未確認(出典未読)】: Cisco FY2001 約$22.3B→FY2002 約$18.9B、Nortel 2000年約$30B→2002年約$10.6B、JDSU FY2001 約$3.2B→FY2003 約$0.7B、Corning 2000年約$7.1B→2002年約$3.2B。
- クラウド【確認済、SEC XBRL】: Microsoft+Alphabet+Amazon+Meta の capex は2018年$64.1B(+60%)→2019年$69.4B(+8%、Alphabet -6%)、2022年$150.2B→2023年$140.1B(-7%、Amazon -17%、Meta -13%)、2025年$357.5B(2023年比2.55倍)。
- 適用: NVIDIA、Broadcom、TSMC、SK hynix、Vertiv、Eaton、AAOI、POET、Cerebras の需要前提。
- 限界: 通信バブルは負債で賄う新興キャリアが多く、今回は現金創出力の高い企業が中心という違いがある。一方で2025年以降は Oracle(FY2026 $55.66B)など外部資金依存の投資も増えている。Amazon の capex は物流を含む。Microsoft は6月期。

## 6. バリュエーション・マルチプル
- 確認できた数値【確認済、Shillerデータのミラーから計算】: S&P 500 実績P/E は1950年以降 中央値17.7(p25 12.7、p75 22.4、p90 27.9)、1990年以降 中央値22.5(p10 16.1、p75 27.1、p90 31.6)。2026年9月は26.0。CAPE は2026年11月39.4で、1950年以降のp90(32.8)を上回る。
- 【要約のみ】Nifty Fifty の1972年平均P/E 41.9倍対S&P 500 18.9倍、その後25年の年率12.4%対12.9%(Siegel)。Cisco は2000年ピークP/E 200倍前後。
- 出典: https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv
- 適用: 全銘柄の2031/2036終期マルチプル。
- 限界: 半導体セクターの長期P/E分布と Microsoft・Intel の推移は確認できなかった。循環株はピーク利益で低P/E、谷で高P/Eになるため、単年P/Eでなく正常化利益に掛けること。

## 7. 時価総額上位企業のその後
- 確認できた数値【確認済】: Dimensional(1927-2025): トップ10入り後の年率超過リターンは3年+0.3%、5年-1.7%、10年-1.6%。入り前3年は+27.2%。"Five years after joining the Top 10, these stocks were, on average, underperforming the market"。Arnott(2010): セクター首位は翌年-3.5%、10年で年-3.3%。
- 出典: https://www.dimensional.com/chmedia/188658/source/download/think-twice-about-chasing-the-biggest-stocks.pdf (2026)、https://www.investmentnews.com/industry-news/rob-arnott-when-stocks-become-too-big-to-succeed/29619 (2010-06-25)
- 適用: NVIDIA、Alphabet、Amazon、Broadcom、TSMC の株価シナリオ。
- 限界: 平均値で、標本は50〜58社と小さい。2015年以降の米大型テックは例外的に勝ち続けた。Arnott は対セクター平均(等加重)で、指数対比ではない。

## 8. IPO
- 確認できた数値【確認済、Ritter 2026-12-02版】: 1980-2024の9,253件で3年BHR+19.1%、市場調整後-20.5%("an annualized market-adjusted return of -5.5% per year")。売上$1B以上は-2.1%。テック・売上>$100M(バブル期除く)は+13.7%、同・赤字は+11.1%。初値ベースPSR 20-40は-16.3%、40超(46件)は-58.5%。2020年組-78.6%、2021年組-68.6%。売上≥$100Mの3年BHRは25.9%が-50%未満、中央値+2.6%。
- ロックアップ【要約のみ】: Field and Hanka (2001) 解除前後3日で-1.5%、出来高+40%、VC出資企業で大きい。Brav and Gompers (2003) は未確認。
- 出典: https://site.warrington.ufl.edu/ritter/files/IPOs-long-run-returns-on-IPOs.pdf
- 適用: Anthropic(2026-11-19上場)、Cerebras。
- 限界: 約$120Bを調達する規模のIPOは標本にほぼなく、類推は弱い。リターンは初値終値起点で、公開価格で買えた投資家とは異なる。

## 9. 小型・赤字のテクノロジー株
- 確認できた数値【確認済】: Bessembinder: "58 percent of the stocks failed to beat Treasury bill returns over their lives"、4.3%(1,092社)が純富創出の全額、CRSP掲載期間の中央値7.5年。世界版(1991-2020)は米国株の55.2%がT-bill未満。Ritter: 売上<$100Mかつ赤字のIPOは3年市場調整後-40.9%。全IPOの5年BHRは42.6%が-50%未満、中央値-32.0%、平均+37.8%。
- 出典: https://news.wpcarey.asu.edu/20180917-do-stocks-outperform-treasury-bills (2018-09-17)、Ritter 同上
- 適用: Cerebras、Camtek、ACM Research、Aehr、AAOI、POET、SOPHiA の確率ウェイト。
- 限界: 生涯リターンの統計で5〜10年の区間統計ではない。Camtek・ACM Research は黒字で、赤字小型株の参照クラスには当たらない。希薄化率と上場廃止率の数値は確認できなかった。

## 10. アナリスト予想誤差とAI capex予測
- 確認できた数値: 【確認済】Coatue(2025-11-04): 2026年 capex コンセンサス約$518Bは "65% above what analysts had expected" (年初比)。【要約のみ】2024年は年初予想約$200Bに対し実績$250B超。Bloomberg(2022-10-11): 半導体の利益予想は4か月で16%引き下げ、2008年以来の速さ。
- 適用: NVIDIA、Broadcom、Vertiv、Eaton、SK hynix のシナリオ幅。
- 限界: 2023-2026年は予測が過小だった局面のみで、下降局面の誤差を示す定量研究は見つからなかった。Coatue は利害関係のある投資家の論考。

## シナリオ仮定への実務的な目安
1. 売上$50B超の企業の5年売上CAGR: base は実質0〜5%(名目で+2〜3pt)、bull の上限は15〜20%とし、20%超は発生率約1%と明記する(1)。
2. 同じく10年CAGR: bull でも実質15%以下。15%超は約1%、20%超は前例なし(1)。NVIDIA の2036年売上$1T超は分布外の仮定になる。
3. EPS成長: 過去5年の高成長を次の5年に外挿しない。コンセンサス長期成長率が20%超なら、base は半分以下に置く(22.4%予想に対し実現9.5%)(2)。
4. 営業利益率: 5年相関0.62を使い、現在値と長期平均の差の約4割が5年で消えると置くのを出発点にする。NVIDIA の60%台、メモリの70%台を終期に据え置くのは bull のみ(3)。
5. bear のマージン: メモリは粗利率-25〜-55pt・営業赤字年を1回、GPU・ロジック首位は粗利率-8〜-11pt・営業利益率-20pt強、装置は営業利益率-3〜-6pt(2009年型なら-30pt)(3)。
6. 半導体市場: 39年で縮小年9回なので、5年に1回以上・10年に2回程度の縮小年を全シナリオに入れる。bear の四半期ピーク→トラフは-20〜-45%、新高値まで約3年(最長4年)(4)。
7. 市場全体の長期成長: 5年CAGRは中央値7.4%・最大23.4%、10年は中央値6.5%・最大17.5%。2026年の+123%を起点にした高成長の継続は bull に限る(4)。
8. 顧客 capex: base は期間中に横ばい〜-10%のポーズを1回(2019年・2023年型)、bear は-30〜-65%(通信2000-2002年型)で回復に4〜5年(5)。
9. 終期マルチプル: 正常化利益に対し15〜22倍を中心とし、25倍超は bull のみ(1990年以降のp75が27.1倍、1950年以降の中央値17.7倍)(6)。
10. 時価総額トップ10銘柄の株価: base の対市場超過リターンは年0〜-2%とし、プラスの超過は bull に限る(7)。
11. IPO: 大型テックIPOの3年市場超過リターンは base で0前後。初値ベースPSRが20倍超なら-16%、40倍超なら-58%を base 側に寄せる。4分の1が3年で半値以下になる分布を bear の確率に反映する(8)。
12. 小型7銘柄: 過半がT-bill未満・少数が大勝ちという分布を前提に、赤字銘柄(POET、SOPHiA、Aehr、AAOI)は bear に40〜55%の確率を置き、平均ではなく中央値で base を書く(9)。

確認できなかった項目は notFound を参照。特に DRAM・WFE の業界系列、通信サプライヤーの売上、半導体セクターP/E、小型株の希薄化率は未確認のままなので、目安5・8・12の該当部分は企業別実績と当事者発言に依拠している。

## 付表: 参照クラス別の一覧(出典を本セッションで読んだかどうかの別つき)

| 参照クラス | 確認できた数値 | 出典URL | 出典の日付 | 本文を読んだか | 適用先 |
|---|---|---|---|---|---|
| 1. 超大型企業の売上成長の持続性(基準売上>$50B) | 世界時価総額上位1,000社・1950-2015・実質。基準売上>$50B: 5年CAGR 平均1.0%/中央値1.5%/SD8.3%。5年で>20%は17/1,810=0.9%、>15%は3.2%、>10%は10.2%、マイナスは39.0%。10年で>20%は0/1,099、>15%は10/1,099=0.9%。3年で>20%は59/2,152=2.7%。 | https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf | 2016-09-26 (Credit Suisse, Mauboussin/Callahan/Majd, Exhibit 4 と付録; 第三者サイト上の複製PDF) | はい | NVIDIA, Alphabet, Amazon, TSMC, Broadcom, (売上規模次第で SK hynix, ASML, Eaton) の2031/2036売上CAGR。bullでも5年実質20%超は発生率約1%、10年15%超は約1%と明記させる |
| 1. 売上成長の全体分布(全サイズ) | 全標本の売上CAGR: 3年 平均8.1%/中央値5.4%/SD18.7%、5年 6.9%/5.2%/12.3%、10年 5.8%/4.9%/8.0%。5年で>20%は計8.5%、10年で>20%は計4.5%、>45%は5年1.3%・10年0.3%。規模が大きいほど平均・中央値・SDが低下。 | https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf | 2016-09-26 (Exhibit 2) | はい | Vertiv, Camtek, ACM Research, Cerebras, AAOI, Aehr, POET, SOPHiA の成長率上限。10年で年20%超は全体でも約4.5% |
| 2. 利益成長の持続性 (Chan, Karceski, Lakonishok 2003) | 毎年中央値超の成長を5年連続: 売上6.3%、営業利益3.6%、特別項目前利益3.0%(偶然3.1%)。10年連続: 売上0.9%、利益0.2%(偶然0.1%)。テクノロジー株でも利益5年連続は4.1%。10年で年18%超の成長は約10%の企業のみ。10年利益成長の中央値は約10%(名目)。 | https://www.lsvasset.com/pdf/research-papers/Level+Persistence_of_Growth_Rates_FINAL.pdf | Journal of Finance 58(2), 2003, pp.643-684 (Table II, III) | はい | 全銘柄のEPS成長の持続仮定。過去5年の高成長を次の5年に外挿する根拠はほぼない(売上はやや持続、利益は持続しない) |
| 2. アナリスト長期成長予想の楽観 (IBES) | IBES長期成長予想の最上位五分位: 予想中央値22.4%に対し実現5年利益成長の中央値9.5%。最下位五分位は予想6.0%に対し実現2%。最上位五分位では1年目から5年目の間に約38%の企業が標本から脱落(実現値は過大評価気味)。 | https://www.lsvasset.com/pdf/research-papers/Level+Persistence_of_Growth_Rates_FINAL.pdf | 2003 (Table IX) | はい | コンセンサス長期EPS成長率(20%超)をそのままbaseに使わない。NVIDIA, Broadcom, Vertiv, 小型株のコンセンサス利用時の割引 |
| 2. 純利益成長の分布 (Base Rate Book) | 全標本・実質の純利益CAGR: 5年 平均7.3%/中央値5.9%/SD20.2%、10年 平均5.8%/中央値5.2%/SD11.0%。5年で20-30%は8.8%、30-40%は3.4%。10年で20-30%は5.1%、30-40%は1.5%、0-10%が47.8%。 | https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf | 2016-09-26 (Earnings Growth, Exhibit 2) | はい | 全銘柄の2031/2036利益CAGR。10年で年20%超の利益成長は1割未満 |
| 3. 営業利益率の平均回帰(セクター別) | 営業利益率の5年相関係数: Information Technology 0.62(Consumer Staples 0.89、Energy 0.62)。ITセクターの営業利益率 中央値13%・平均15%(1950-2015)。相関が低いほど平均への回帰が速い。 | https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf | 2016-09-26 (Operating Profit Margin, Exhibit 4-5) | はい | NVIDIA(営業利益率60%台)、Micron類似のSK hynix、Broadcom、TSMC、ASMLの終期マージン。現在値の5年後持続を前提にしない |
| 3. メモリのマージン・売上のピーク→トラフ (Micron, SEC XBRL) | Micron: FY2018→FY2020 売上$30.39B→$21.43B(-29.5%)、粗利率58.9%→30.6%。FY2022→FY2023 売上$30.76B→$15.54B(-49.5%)、粗利率45.2%→-9.1%、営業利益率31.5%→-37.0%。FY2026は売上$133.19B、粗利率80.7%、営業利益率74.6%。 | https://data.sec.gov/api/xbrl/companyfacts/CIK0000723125.json | SEC companyfacts、2026-12-06取得(10-K年次値) | はい | SK hynix のbear(売上-30〜-50%、営業赤字年を含む)。現在のメモリ利益率は過去ピークを20pt超上回る |
| 3. GPU・装置・ロジックのマージン変動 (NVIDIA, AMAT, Lam, Intel; SEC XBRL) | NVIDIA FY2008→FY2010: 売上-18.8%、粗利率45.6%→34.3%、営業利益率20.4%→-3.0%。FY2022→FY2023: 粗利率64.9%→56.9%、営業利益率37.3%→15.7%。AMAT FY2007→FY2009: 売上-48.5%、営業利益率24.4%→-7.9%。Lam FY2023→FY2024 売上-14.5%(営業利益率は28.6%維持)。Intel FY2021→FY2024 粗利率55.4%→32.7%。 | https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json | SEC companyfacts、2026-12-06取得(他社は CIK0000006951, CIK0000707549, CIK0000050863) | はい | NVIDIA, Broadcom, Cerebras のbearの粗利率-8〜-11pt・営業利益率-20pt超。ASML, Camtek, ACM Research, Aehr の装置サイクル。TSMC・NVIDIAの競争敗退シナリオ(Intel型) |
| 4. 世界半導体売上のサイクル (WSTS) | 1987-2025の39年: 年成長 平均10.3%/中央値8.1%/SD16.1%、マイナス9回(23.1%)。2001 -32.0%、2009 -9.0%、2019 -12.0%、2023 -8.2%。四半期ピーク→トラフ7回の中央値-21.7%(-10.5%〜-44.8%)、新高値まで中央値11四半期。5年CAGR 中央値7.4%(最大23.4%)、10年 中央値6.5%(最大17.5%)。2026年1-9月$1,241.2B(前年同期比+122.9%)。 | https://www.wsts.org/esraCMS/extension/media/f/WST/7849/WSTS-Historical-Billings-Report-Sep_2026.xlsx | WSTS Historical Billings Report, Sep 2026(集計は本セッションでPython計算) | はい | 全半導体銘柄の市場前提。5年に1回以上・10年に2回程度の縮小年、bearで四半期ベース-20〜-45%。2026年の成長率は過去最大(1995年+41.7%)の圏外 |
| 4. 半導体製造装置の支出サイクル (SEMI) | SEMI: 2009年の世界半導体製造装置販売は$15.92B、前年比-46%(1991年の統計開始以来最大の減少)。2023年は$106.3B、-1.3%(2022年$107.6B)。2001年・2019年の年次値は未確認。 | https://www.semi.org/en/news-media-press-releases/semi-press-releases/global-semiconductor-equipment-billings-slip-to-$106.3-billion-in-2023-semi-reports | SEMI 2024年4月(2023年値)、2010年3月(2009年値)。検索結果の要約で確認、本文未読 | いいえ(要約・記憶) | ASML, Camtek, ACM Research, Aehr のbear。装置は半導体売上より振幅が大きい(2009年: 半導体-9.0%に対し装置-46%) |
| 5. 通信・光ファイバーの設備投資バブル (2000-2002) | JDS Uniphase 元CEO Kalkhoven 氏の発言として: 北米キャリアの設備投資は2000年約$90B→2002年約$30B(-66.7%)、光ネットワーク市場は今後4-5年横ばい。Cisco は2025年12月に2000年3月の高値$80.06を終値で更新(検索要約)。サプライヤーの売上推移は一次未確認。 | https://www.lightreading.com/network-technology/kalkhoven-it-s-the-end-user-stupid- | 2002-08-22 (Light Reading; 当事者発言で統計ではない) | はい | NVIDIA, Broadcom, Vertiv, Eaton, AAOI, POET, Cerebras のbear(顧客capexの-30〜-65%調整)と回復年数。Anthropic などAI需要側の資金繰りにも関係 |
| 5. クラウドcapexのポーズ 2018-19 と 2022-23 (SEC XBRL) | Microsoft(6月期)+Alphabet+Amazon+Meta の設備投資合計: 2018 $64.1B(+60%)→2019 $69.4B(+8%、Alphabet -6%)。2022 $150.2B(+20%)→2023 $140.1B(-7%、Amazon -17%、Meta -13%)。2025 $357.5B(2023比2.55倍、年率59.7%)。Microsoft FY2026 $115.95B、Oracle FY2026 $55.66B。 | https://data.sec.gov/api/xbrl/companyfacts/CIK0001652044.json | SEC companyfacts、2026-12-06取得(他社は CIK0000789019, CIK0001018724, CIK0001326801, CIK0001341439) | はい | NVIDIA, Broadcom, TSMC, SK hynix, Vertiv, Eaton, AAOI のbase(期間中に横ばい〜-10%のポーズ1回)。Alphabet, Amazon のFCF前提 |
| 6. S&P 500 のP/E長期分布 (Shillerデータ) | 実績P/E(月次): 1871年以降 中央値15.1(p10 9.2、p90 23.7)、1950年以降 中央値17.7(p25 12.7、p75 22.4、p90 27.9)、1990年以降 中央値22.5(p10 16.1、p75 27.1、p90 31.6)。2026年9月26.0。CAPEは2026年11月39.4(1950年以降p90 32.8)。 | https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv | Shillerデータのミラー、2026-11まで(百分位は本セッションでPython計算) | はい | 全銘柄の終期マルチプル。成熟後は市場並み15-22倍を中心、25倍超はbull限定 |
| 6. 成長鈍化後のマルチプル (Nifty Fifty, Cisco) | Siegel: Nifty Fifty の1972年平均P/E 41.9倍、S&P 500は18.9倍。1972年12月-1997年6月の年率リターン12.4%対12.9%。Cisco は2000年ピークでP/E 200倍前後、その後売上は約5倍・EPSは約8倍になったが、株価が2000年高値を終値で超えたのは2025年12月。 | https://www.aaii.com/journal/article/valuing-growth-stocks-revisiting-the-nifty-fifty | AAII(Siegel 1998年頃)、Cisco は 2025-12 の報道。いずれも検索結果の要約のみ | いいえ(要約・記憶) | NVIDIA, Broadcom, Vertiv, Anthropic の終期マルチプル。事業が成長してもマルチプル圧縮で株価が長期横ばいになり得る |
| 7. 時価総額トップ10入り後のリターン (Dimensional) | 米国株1927-2025: トップ10入り後の年率超過リターン(対S&P 500)は3年+0.3%、5年-1.7%、10年-1.6%(銘柄数58/56/50)。入り前は3年+27.2%、5年+20.3%、10年+12.0%。 | https://www.dimensional.com/chmedia/188658/source/download/think-twice-about-chasing-the-biggest-stocks.pdf | 2026 (Dimensional Quick Take) | はい | NVIDIA, Alphabet, Amazon, Broadcom, TSMC の株価シナリオ。baseの対市場超過リターンは0〜-2%/年 |
| 7. セクター首位銘柄 "top dogs" (Research Affiliates, Arnott) | セクター時価総額首位は翌年にセクター平均を3.5%、次の10年は年3.3%下回る。12セクター首位は10年で相対28%下落。過半が同業に勝ったのは49開始年中6回のみ。2012年版(Arnott & Wu)は米国年3.2%・勝率33%、世界9か国で年4.3%(検索要約のみ)。 | https://www.investmentnews.com/industry-news/rob-arnott-when-stocks-become-too-big-to-succeed/29619 | 2010-06-25 (Research Affiliates ニュースレターの抜粋; 原論文は未読) | はい | NVIDIA, TSMC, ASML, Alphabet, Amazon, Eaton などセクター首位の10年株価前提 |
| 8. IPOの長期リターン (Ritter) | 1980-2024の9,253件: 初日+18.9%、3年BHR+19.1%、市場調整後-20.5%(年率-5.5%)。売上$1B以上866件は-2.1%。テック・売上>$100M(バブル期除く)963件は+13.7%。2020年組-78.6%、2021年組-68.6%。売上≥$100MのIPOの25.9%が3年で-50%未満、中央値+2.6%。 | https://site.warrington.ufl.edu/ritter/files/IPOs-long-run-returns-on-IPOs.pdf | 2026-12-02 (Table 16, 16a, 16d, 16e, 19; 各表は2025-04〜2026-03更新) | はい | Anthropic, Cerebras の最初の3年。大型・テックなら平均は市場並み〜やや上だが、分布は広く4分の1が半値以下 |
| 8. 高PSRのIPO (Ritter Table 18d) | 売上>$100MのIPO 4,110件を初値終値ベースのPSRで分類: PSR<5 は3年市場調整後-1.3%、10-20 は-7.7%、20-40(87件)は-16.3%、40超(46件)は3年BHR-44.8%・市場調整後-58.5%。公開価格ベースPSR>40の14件中12件が初値から3年で市場に劣後。 | https://site.warrington.ufl.edu/ritter/files/IPOs-long-run-returns-on-IPOs.pdf | 2026-12-02 (Table 18d, 2026-04-07) | はい | Anthropic, Cerebras のbase/bear。上場時PSRが20倍・40倍を超えるかで参照クラスを分ける |
| 8. ロックアップ解除時の株価 (Field and Hanka 2001) | ロックアップ解除前後3日の異常リターン-1.5%、出来高は恒久的に約40%増。VC出資企業で効果が大きい。標本は1988-1997年の1,948社。 | https://ideas.repec.org/a/bla/jfinan/v56y2001i2p471-500.html | Journal of Finance 56(2), 2001(要旨を検索結果の要約で確認、本文未読) | いいえ(要約・記憶) | Anthropic(2026-11-19上場)と Cerebras のロックアップ明け。効果は平均-1〜-2%で、長期シナリオへの影響は小さい |
| 9. 個別株リターンの歪度 (Bessembinder) | 1926年以降の米国株約26,000銘柄: 58%は生涯リターンがT-billに届かず、38%は小幅に上回り、4.3%(1,092社)が純富創出$35 trillionの全額を説明。CRSP掲載期間の中央値7.5年。世界64,000銘柄(1991-2020)では米国株の55.2%・米国外57.4%がT-bill未満、上位2.4%が全純富創出。 | https://news.wpcarey.asu.edu/20180917-do-stocks-outperform-treasury-bills | 2018-09-17 (ASU W. P. Carey 記事; 世界版は https://wpcarey.asu.edu/department-finance/faculty-research/do-stocks-outperform-treasury-bills ; 原論文JFE 2018は要旨のみ) | はい | 小型7銘柄(Cerebras, Camtek, ACM Research, Aehr, AAOI, POET, SOPHiA)の確率ウェイト。過半が長期でT-bill未満、少数が大勝ち |
| 9. 小型・赤字企業の上場後3-5年 (Ritter) | 売上<$100Mかつ赤字のIPO 2,880件: 3年BHR-10.3%、市場調整後-40.9%。売上$0-10M 1,739件: -16.2%、-52.3%。全IPO 9,195件(1975-2021)の5年BHR: 42.6%が-50%未満、中央値-32.0%、平均+37.8%、+500%超は約3%。 | https://site.warrington.ufl.edu/ritter/files/IPOs-long-run-returns-on-IPOs.pdf | 2026-12-02 (Table 16, 16b, 16e) | はい | POET, SOPHiA, Aehr, AAOI など赤字・小売上銘柄のbear確率。平均がプラスでも中央値は大幅マイナス |
| 10. AI・データセンターcapex予測と実績 | Coatue(2025-11-04): 2026年のハイパースケーラーcapexコンセンサスは約$518B(前年比+29%)で、年初予想を65%上回る。io-fund(検索要約のみ): 2024年は年初予想約$200B(+30%)に対し実績$250B超(+62%)。上昇局面では予測が過小だった。 | https://www.coatue.com/c/takes/underestimating-the-ai-capex-cycle | 2025-11-04 (投資会社の論考; 対象企業の範囲は不明示) | はい | NVIDIA, Broadcom, Vertiv, Eaton, SK hynix のシナリオ幅。予測誤差は両方向で、1年先でも数十% |
| 10. 半導体サイクルのピーク付近のアナリスト予想 | Bloomberg(2022-10-11): 米半導体企業の利益予想は2022年6月以降16%引き下げられ、2008年以来の速さ。株価は業績悪化の約6か月前から下げ始めるとの論考あり。ピーク時の予想誤差を定量化した研究は見つからず。 | https://www.bloomberg.com/news/articles/2022-10-11/chipmaker-earnings-estimates-fall-at-fastest-pace-since-2008 | 2022-10-11 (検索結果の要約のみ、本文未読) | いいえ(要約・記憶) | SK hynix, NVIDIA, 装置株の1-2年先コンセンサスの扱い。ピーク近辺ではコンセンサスをbaseに置かない |

## 確認できなかった項目

- Morgan Stanley Counterpoint Global による Base Rate Book の後続更新(2016年以降のサイズ別売上成長分布): 未取得
- 基準売上>$100B 単独の成長率分布表: Base Rate Book は図(Exhibit 5)のみで表は>$50Bまで。「$100B以上で10年間ミッドティーンズ成長した企業はない」は検索要約のみで未確認
- DRAM業界売上の年次系列(2018年ピーク、2019年、2023年の下落率): 一次資料を確認できず。Yole の2023年約$52B(2016年以来の低水準)は検索要約のみ。Micron の実績で代用
- 半導体製造装置(WFE)の2001年・2019年の年次下落率: 未確認。2009年-46%と2023年-1.3%(SEMI)は検索要約のみ
- 通信バブル期のサプライヤー(Cisco, Nortel, Lucent, JDSU, Corning)の売上・株価のピーク→トラフ: 一次資料未確認(SEC XBRL は2007年以前を含まない)。ノート内の数値は記憶値で 未確認(出典未読) と表示
- 通信キャリア設備投資の統計的な年次系列と回復年数: 当事者発言($90B→$30B)のみ
- 半導体セクター(SOX等)のP/E長期分布: 信頼できる系列を確認できず
- Microsoft・Intel の2000年以降のマルチプル推移: 確認できず
- Brav and Gompers (2003) のロックアップ研究: 確認できず
- 赤字小型株の希薄化率(年間株式数増加率)と上場廃止率の学術的数値: 確認できず(Applied Finance の Financing Yield 約-10% は検索要約のみで定義未確認)
- 半導体サイクルのピーク付近のアナリスト予想誤差を定量化した研究: 見つからず。McKinsey『Equity analysts: Still too bullish』は HTTP 503 で開けず
- Bessembinder (2018) 原論文の細目(生涯リターンの最頻値-100%、42.6%など): 原論文未読のため不記載
- アクセス不可だった情報源: semiconductors.org (HTTP 403)、multpl.com (プロキシ切断)。迂回はしていない

