# Cerebras (CBRS) / Applied Optoelectronics (AAOI) / POET Technologies (POET) 独立検証ノート

最終版: 2026-12-06(日)作成。直近の米国市場終値は 2026-12-04(金)。主張は 2026-11-14 付の ChatGPT 対話(2026-11-13 頃の事実を記述)。
2026-11-14 の暫定ノートを全面的に書き換えた。暫定ノートの各行は一次資料を開き直して再確認した(再確認できなかった項目はその旨を明記)。

凡例: 【開】= 今回そのページを開いて確認、【検】= 検索結果の要約・スニペットでのみ確認(ページは未開封)、【前】= 2026-11-14 の暫定ノートにのみ記載(今回は開き直していない)。
株価はすべて「Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md」(二次データ)。時価総額は「終値 × 提出書類の発行済株式数」で当方が計算した。
注意: SEC の HTML は取得ツールが長い文書を途中で切るため、10-Q・424B4・10-K は読めた範囲だけを根拠にしている(読めなかった箇所は各節の Gaps に記載)。

## 判定一覧

| ID | PDFの主張 | 判定(11/13時点) | 確認できた事実 | その後の変化(〜12/6) | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|---|
| C1 | Cerebras は 2026年5月に NASDAQ へ上場、ティッカー CBRS | 正確 | 目論見書日 2026-05-13、公開価格 $185.00、取引開始 2026-05-14(Nasdaq、CBRS)、クローズ 2026-05-15。Class A 34,500,000 株(追加 4,500,000 株の全量行使を含む)、総額 約 $6.38B(当方計算)、費用控除後の純手取金 約 $6.2B。株式は Class A(1議決権)/ Class B(20議決権)/ Class N(無議決権)の3種 | 変化なし。ロックアップは 2026-11-09 に全面解除済み(主張日より前)。12/4 終値 $105.36 は公開価格を 43% 下回る | https://www.sec.gov/Archives/edgar/data/2021728/000162828026035214/cerebras-424b4.htm 【開】 ; https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm 【開】 | 2026-05-13(424B4)/ 2026-11-12(10-Q) | 一次 |
| C2 | 2026-11-12 に Q3 決算: 売上 $211M(+55%)、RPO $26.1B、GAAP 営業損失は大きい、2026年売上見通し $940–960M | 概ね正確 | 発表日 2026-11-12。GAAP 売上 $210.8M(+55%)、RPO $26.1B、GAAP 営業損失 $224.1M(営業利益率 −106.3%)は一致。ただし $940–960M は GAAP 売上ではなく **Core 売上(非GAAP)** の通期見通し。GAAP 粗利率 20.0%、Core 粗利率 41.0%、GAAP 純損失 $161.2M、現金・制限付現金・投資 計 $7.8B。Q4 見通しは Core 売上 $310–330M | 新しい決算・見通しの変更なし(次回は Q4 決算)。11/12 以降 8-K の提出なし(EDGAR 一覧、12/6 確認) | https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073366/cbrsannouncesfinancialresu.htm 【開】 | 2026-11-12 | 一次 |
| C3 | Cerebras は OpenAI と 750MW の推論計算能力の供給契約を持つ | 正確 | 2025年12月締結の Master Relationship Agreement。確約 750MW、追加オプション 1.25GW(2030年末まで、合計最大 2.0GW)、期間 3〜4 年(最長 5 年)。金額は創業者書簡で「$20 billion 超」。OpenAI から約 $1.0B の運転資金ローン(年 6%)と、OpenAI へのワラント 33,445,026 株(行使価格 $0.00001、売上から控除して償却)。Q3 売上の内訳は MBZUAI 38% / OpenAI 34% / G42 7% | Q3 決算説明会(11/12)で CEO が「初期トランシェが予定より遅れている」と発言、2027年下期に計画へ復帰の見通し。12/4 に「OpenAI の収益が社内目標に未達」との報道で CBRS −17.7% | 10-Q(同上)【開】 ; 424B4(同上)【開】 ; https://www.fool.com/earnings/call-transcripts/2026/11/13/cerebras-cbrs-q3-2026-earnings-call-transcript/ 【開】 | 2026-11-12 / 2026-05-13 / 2026-11-13 | 一次(説明会の書き起こしは二次) |
| C4 | 2026-11-13 の時価総額は約 $26B、2026年予想売上の約 27 倍 | 概ね正確 | 発行済 243,003,364 株(2026-11-05、A+B+N)× $108.72 = $26.42B。通期 Core 売上見通しの中央値 $950M に対し 27.8 倍(コンセンサス $952.5M なら 27.7 倍)。完全希薄化(+72.3M 株、単純合算)では $34.3B・36.1 倍。分母は GAAP 売上ではなく Core 売上 | 12/4 終値 $105.36 → $25.60B(27.0 倍)、完全希薄化 $33.2B(35.0 倍)。11/13 比 −3.1% だが、その間に $82.67(11/20)〜$128.03(12/3)を往復 | 10-Q 表紙(同上)【開】 ; https://stockanalysis.com/stocks/cbrs/statistics/ 【開】 ; https://stockanalysis.com/stocks/cbrs/forecast/ 【開】 | 2026-11-12 / 2026-12-05 更新 / 2026-12-02 更新 | 一次(株数)+二次(株価・予想) |
| AA1 | AAOI は時価総額 約 $4.5B、光通信(800G/1.6T)の成長企業で希薄化リスクあり | 正確 | 発行済 90,770,732 株(2026-11-02)× $49.89 = $4.53B。Q3 売上 $269.9M(前年比 +128%)、GAAP 粗利率 28.2%、Q4 見通し $385–420M。800G 売上 $47.5M、1.6T は最初の製品が顧客認定済み。上位 3 顧客で 92%、上位 10 社で 99%。2026年 1〜9 月に公募で 13.08M 株・純額 $1,590.6M を調達 | 11/17 引け後に 4 本目の ATM(上限 $550M)を届出 → 11/18 −9.8%。12/4 終値 $39.25 で $3.56B(11/13 比 −21.3%)。11/6 にヒューストンの建物 3 棟を $102.25M で取得 | https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm 【開】 ; https://www.sec.gov/Archives/edgar/data/1158114/000168316826008351/aaoi_ex9901.htm 【開】 ; https://www.sec.gov/Archives/edgar/data/1158114/000110465926129055/tm2629531d2_8k.htm 【開】 | 2026-11-05 / 2026-11-05 / 2026-11-17 | 一次 |
| P1 | POET: TTM 売上 約 $1.71M、時価総額 約 $900M、6/30 の現金+短期投資 $796M、次回決算 2026-11-16 | 正確 | 4 項目とも一致。TTM 売上(2025Q3〜2026Q2)= $1,712,950。発行済 174,215,937 株 × $5.13 = $893.7M(旧株数 173.04M なら $887.7M)。6/30 の現金+短期投資は $796.3 **million**(桁は「百万」で正しい)。Q3 決算は 11/16 寄り付き前に公表 | Q3: 売上 $1,026,087(+244%)、純損失 $7.56M、現金+短期投資 $774.3M、営業 CF −$12.7M。TTM 売上は $2.44M に。12/4 終値 $4.30 で時価総額 $749M と手元資金 $774M を下回る。次回決算は 2027-03-01。CFO 交代(11/2) | https://www.sec.gov/Archives/edgar/data/1437424/000117184326007469/exh_991.htm 【開】 ; https://www.sec.gov/Archives/edgar/data/1437424/000149315226051994/ex99-1.htm 【開】 | 2026-11-16 | 一次 |
| X1 | (分析材料)Cerebras の技術差別化・TSMC 依存・資本集約度、AAOI/POET の競合と CPO の影響 | 分析材料 | Cerebras: 1〜9 月の設備投資 $1,046M は同期間の GAAP 売上 $584M の 1.8 倍。未開始のデータセンター賃借 $8.5B(二次)。GPU に前段処理を任せる「分離型推論」へ移行。AAOI: 10-K が競合に Coherent・Eoptolink・InnoLight・Lumentum 等を列挙。DSP 不足で 1.6T 受注 約 $415M のうち Q4 に出荷できるのは $50–70M。POET: 2026年出荷目標 30,000 個が 2027年Q2 までに後ずれ | 12/1 Nvidia–Cerebras 協業、11/17 AMD GPU との分離型推論の本番稼働 | 各節参照 | 各節参照 | 一次+二次 |
| X2 | (その後)11/14〜12/6 の動きと大幅な株価変動の理由 | 分析材料 | CBRS: 12/1 +17.3% は Nvidia との複数年協業の発表(金額の開示なし)、12/4 −17.7% は OpenAI の収益未達報道と半導体株全面安(SOX −6.40%)。AAOI: 11/18 −9.8% は $550M の ATM 届出。11/20 と 11/23 は 3 銘柄とも市場全体(Nvidia 経営問題)に連動 | 同左 | https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference 【開】 ; https://finance.yahoo.com/markets/stocks/articles/nvidia-bump-mostly-gone-cerebras-133705357.html 【開】 | 2026-12-01 / 2026-12-05 | 一次+二次 |

---

## C1: Cerebras の上場(時期・市場・ティッカー、公開価格、調達額、株式の種類)

### Takeaway
主張は正確。Cerebras は 2026-05-13 に $185.00 で値決めし、2026-05-14 に Nasdaq で「CBRS」として取引を開始した。調達は Class A 34.5M 株・純額 約 $6.2B で、株式は議決権の異なる 3 種類に分かれる。

### Cited Findings
- 目論見書(424B4)の日付は 2026-05-13。Class A 30,000,000 株+追加オプション 4,500,000 株、公開価格 $185.00、引受手数料 1 株 $4.3475(計 $130,425,000)、費用控除前の会社手取り 1 株 $180.6525(計 $5,419,575,000、オプション行使前)。表紙の引受会社は Morgan Stanley、Citigroup、Barclays、UBS、Mizuho、TD Cowen ほか — [424B4](https://www.sec.gov/Archives/edgar/data/2021728/000162828026035214/cerebras-424b4.htm)【開】(EDGAR 一覧上の提出日は 2026-05-14)
- IPO のクローズは 2026-05-15。売出しは Class A 34,500,000 株(引受人オプション 4,500,000 株の全量行使を含む)、純手取金 約 $6.2B。償還可能転換優先株はすべて Class B 124,652,775 株に 1 対 1 で転換 — [10-Q(2026-09-30 期)](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm)【開】
- 議決権: Class A は 1 株 1 議決権、Class B は 1 株 20 議決権(Class A に転換可)、Class N は無議決権(Class A に転換可)。上場直後の発行済は Class A 34,500,000 / Class B 185,110,345 / Class N なし、計 219,610,345 株(オプション行使後)— [424B4](https://www.sec.gov/Archives/edgar/data/2021728/000162828026035214/cerebras-424b4.htm)【開】
- 2026-11-05 時点の発行済: Class A 160,084,168 / Class B 69,203,688 / Class N 13,715,508(計 243,003,364 株)— [10-Q 表紙](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm)【開】
- 上場初日(5/14)の終値は $311.07(上場来の終値ベース高値)、12/4 終値は $105.36 — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md。場中高値 $386.34、12/4 終値は公開価格比 −43%・高値比 −73% — [24/7 Wall St.(Yahoo Finance 掲載)2026-12-05](https://finance.yahoo.com/markets/stocks/articles/nvidia-bump-mostly-gone-cerebras-133705357.html)【開】
- 仮条件 $150–160 を上回る値決め、上場市場は Nasdaq Global Select Market — [Cerebras プレスリリース](https://cerebras.ai/press-release/cerebras-systems-announces-pricing-of-initial-public-offering)【前】(今回は開き直していない)
- EDGAR には 8-A12B(2026-05-11)、Nasdaq の上場承認 CERT(2026-05-13)、EFFECT(2026-05-13)、424B4(2026-05-14)が並ぶ — [EDGAR 提出一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0002021728&type=&dateb=&owner=exclude&count=40)【開】

### Inferences
- 総調達額は 34,500,000 × $185.00 = $6,382.5M、引受手数料控除後は 34,500,000 × $180.6525 = $6,232.5M(当方計算)。10-Q の「純額 約 $6.2B」と整合する。
- Class B は上場時 185.1M 株から 11/5 に 69.2M 株へ減り、Class A は 34.5M 株から 160.1M 株へ増えた。ロックアップ解除に合わせて既存株主が Class B を Class A に転換した(=売却可能にした)動きと読める。

### Gaps
- 仮条件と上場区分(Global Select)は暫定ノートの記載のみで、今回は会社リリースを開いていない。

---

## C2: 2026年Q3 決算(2026-11-12 発表)の各数値

### Takeaway
売上 $211M(+55%)、RPO $26.1B、大きな GAAP 営業損失はいずれも一次資料と一致する。ただし「2026年売上見通し $940–960M」は GAAP 売上ではなく非GAAP の「Core 売上」の見通しで、この点だけ不正確。

### Cited Findings
- 発表日 2026-11-12。GAAP 売上 $210.8M(前年比 +55%)、Core 売上 $230.9M(+70%)。GAAP 粗利率 20.0%、Core 粗利率 41.0%。GAAP 営業損失 $224.1M(営業利益率 −106.3%)、GAAP 純損失 $161.2M。Core 営業損失 $33.1M(−14.3%)、Core 調整後 EBITDA −$3.3M — [8-K EX-99.1](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073366/cbrsannouncesfinancialresu.htm)【開】
- Core 売上の定義: GAAP 売上からデータセンターのパススルー売上を除き、顧客ワラント資産の非現金償却(売上の控除項目)を足し戻したもの — 同上【開】
- RPO は 2026-09-30 時点で $26.1B。現金・制限付現金・短期投資の合計は $7.8B(現金 $3.07B、制限付現金 $0.44B、投資 $4.29B)— 同上【開】
- 見通しはすべて Core(非GAAP)。Q4 2026: 「Core revenue of approximately $310 to $330 million」、Core 粗利率 47–49%、Core 営業利益率 −1%〜+1%。通期 2026: 「Core revenue of $940 to $960 million」、Core 粗利率 42–44%、Core 営業利益率 −10%〜−8%。GAAP 売上の見通しは出していない — 同上【開】
- 「2027年末までに引き渡される総量 700MW のデータセンター容量を確保」— 同上【開】
- 売上の内訳(Q3 2026 / Q3 2025): ハードウェア $68.9M / $96.8M(−29%)、クラウドその他サービス $141.9M / $38.9M(+265%)。1〜9 月の GAAP 売上は $584.3M(前年同期 $338.5M)— [10-Q](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm)【開】
- RPO $26.1B のうち約 33% を 2028-09-30 までの 24 か月、約 44% を 25〜48 か月目に認識する見込み。顧客要請などで時期は変わりうる — 同上【開】
- 1〜9 月の有形固定資産取得は $1,046.1M(前年同期 $301.1M)— 8-K EX-99.1・10-Q【開】
- GAAP 粗利率は前年同期 40.6% から 20.0% に低下、1 株損失 $0.67、前年同期の純損失は $22.2M — [24/7 Wall St. 2026-12-05](https://finance.yahoo.com/markets/stocks/articles/nvidia-bump-mostly-gone-cerebras-133705357.html)【開】(二次)
- 株式報酬 $155.1M、売上から控除した顧客ワラント償却 $36.4M(Q3)、1〜9 月の営業 CF −$388.9M、$850M のリボルバーは未使用、RPO は 2025年末 $24.6B から増加 — [sec-api.io の 10-Q 分析 2026-11-13](https://sec-api.io/insights/cerebras-systems-cbrs-q3-2026-earnings-cloud-revenue-up-265-26-1bn-rpo-and-openai-at-34-of-revenue-sec-filing-analysis)【開】(二次。顧客ワラント償却 $36.4M は 10-Q でも確認)
- 説明会での会社コメント: 2027年は「revenue tripling in 2027 with expanding gross margins」を引き続き見込む、長期目標は Core 粗利率 60% 方向 — [Motley Fool 書き起こし 2026-11-13](https://www.fool.com/earnings/call-transcripts/2026/11/13/cerebras-cbrs-q3-2026-earnings-call-transcript/)【開】(二次)。Core 売上 $231M は見通し中央値 $215M を上回った — 検索結果の要約【検】

### Inferences
- GAAP と Core の差(Q3 で約 $20M)は、OpenAI・G42・AWS に渡したワラントの償却を売上から引くかどうかと、パススルー売上の扱いによる。通期 GAAP 売上は Core の $940–960M と同じではなく、1〜9 月の GAAP 実績 $584.3M に Q4 分を足した水準になる(会社は GAAP 見通しを出していない)。
- GAAP 営業損失 $224.1M に対し Core 営業損失は $33.1M。差の大半は株式報酬($155.1M)と顧客ワラント償却で、「巨額の GAAP 営業損失」という記述は事実だが、現金流出の大きさは設備投資(1〜9 月 $1.05B)の方がはるかに大きい。

### Gaps
- Q3 単独の設備投資額と営業 CF は一次資料で読めた範囲に記載がなかった(1〜9 月累計のみ)。
- 稼働中の MW 数は開示なし(説明会でも非開示)。

---

## C3: OpenAI との 750MW 契約と顧客集中

### Takeaway
750MW の確約は一次資料どおりで主張は正確。契約額は「$20B 超」とされ RPO $26.1B の大半を占めるが、引き渡しは予定より遅れており、売上は MBZUAI・OpenAI・G42 の 3 者で 79% を占める。

### Cited Findings
- Master Relationship Agreement(MRA)は 2025年12月締結。OpenAI は AI 推論計算 750MW を購入する契約上の義務を負う。追加で 1.25GW を 2030年末までにトランシェ単位で購入できるオプションがあり、合計は最大 2.0GW。期間は 3 年または 4 年で、OpenAI が最長 5 年まで延長可 — [10-Q](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm)【開】
- 契約総額は 10-Q に金額の記載なし(RPO $26.1B の「相当部分」が MRA 由来とのみ)。IPO 目論見書の創業者書簡は OpenAI との複数年契約を「valued at more than $20 billion dollars」と記載 — [424B4](https://www.sec.gov/Archives/edgar/data/2021728/000162828026035214/cerebras-424b4.htm)【開】
- 運転資金ローン: 約 $1.0B の担保付約束手形、2026年1月に OpenAI が実行、年利 6%、満期は遅くとも 2032-12-31。2026-09-30 の残高は流動 $706.5M+非流動 $122.6M=$829.1M、請求額との相殺が $175.5M — 10-Q・424B4【開】
- ワラント: OpenAI に Class N 33,445,026 株(行使価格 $0.00001)。別に AWS へ最大 2,696,678 株(行使価格 $100.00、初回リースを大きく超える購入量に連動して権利確定)— [424B4](https://www.sec.gov/Archives/edgar/data/2021728/000162828026035214/cerebras-424b4.htm)【開】
- 会計処理: 顧客ワラント資産は売上の控除として償却。OpenAI 分は Q3 $3.2M・1〜9 月 $6.5M、顧客ワラント全体では Q3 $36.4M・1〜9 月 $82.7M。MRA からの売上(償却控除後)は Q3 $72.4M・1〜9 月 $146.8M。パススルー費用は取引価格に含め総額表示 — 10-Q【開】
- 顧客集中(総売上比、Q3 2026 / Q3 2025 / 1〜9 月 2026 / 1〜9 月 2025): Customer A 38% / 70% / 45% / 56%、Customer B 34% / 10%未満 / 25% / 10%未満、Customer C 10%未満 / 14% / 10%未満 / 30%。A と C は互いに関連当事者。売掛金は Customer B が 64%、Customer C が 16%(2026-09-30)— 10-Q【開】
- 顧客名: Q3 2026 は MBZUAI 38%(前年同期 70%)、OpenAI 34%($72.4M)、G42 7%(前年同期 14%)— [sec-api.io 2026-11-13](https://sec-api.io/insights/cerebras-systems-cbrs-q3-2026-earnings-cloud-revenue-up-265-26-1bn-rpo-and-openai-at-34-of-revenue-sec-filing-analysis)【開】、[24/7 Wall St. 2026-12-05](https://finance.yahoo.com/markets/stocks/articles/nvidia-bump-mostly-gone-cerebras-133705357.html)【開】(いずれも二次。10-Q 本文で社名を読めた範囲は OpenAI のみ)
- 通期の顧客集中: G42 は 2025年 24.0%・2024年 85.0%、MBZUAI は 2025年 62.0%。売掛金は 2025年末に MBZUAI が 77.9%、2024年末に G42 が 91.0% — [424B4](https://www.sec.gov/Archives/edgar/data/2021728/000162828026035214/cerebras-424b4.htm)【開】
- 説明会(11/12)での発言: 「we find ourselves running behind schedule on initial tranches」、遅延の原因は「exclusively land, power, shell」(土地・電力・建屋)、「we now project we will be back on schedule by the second half of 2027」。遅延クレジットは将来の確約購入に充当でき、RPO に対して「relatively small」。今年取り消されうるのは「less than 5% of the total committed megawatts」、取り消しはまだ無い。OpenAI には契約上、ハードウェア購入に切り替える権利がある — [Motley Fool 書き起こし 2026-11-13](https://www.fool.com/earnings/call-transcripts/2026/11/13/cerebras-cbrs-q3-2026-earnings-call-transcript/)【開】(二次)
- 他のハイパースケーラー: Microsoft、AWS、Oracle。Microsoft の詳細は「来年」、Oracle は 2027年夏にサービス開始見込みで RPO には未計上 — 同上【開】(二次)
- AWS とは 2026年6月にハードウェアのリース契約を結んだが、2026-06-30 時点でリース開始条件は未充足で売上計上なし — [検索結果(10-Q 2026-06-30 期の要約)](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026056357/cbrs-20260630.htm)【検】

### Inferences
- Customer B の比率(34%・25%)は MRA 売上 $72.4M・$146.8M を総売上で割った値と一致するので、Customer B=OpenAI。Customer A=MBZUAI、Customer C=G42 という二次資料の対応づけは、424B4 の「MBZUAI 62%・G42 24%(2025年)」および「A と C は関連当事者」(ともにアブダビ系)と矛盾しない。
- 3 顧客合計は 38+34+7=79%。2025年は MBZUAI+G42 で 86%、2024年は G42 だけで 85% だった。集中先が UAE から OpenAI に移りつつあるだけで、集中そのものは解消していない。
- OpenAI は顧客であると同時に貸し手($829M)でありワラント保有者(33.4M 株、11/5 の発行済の約 14% 相当)。RPO の質は OpenAI の資金繰りと需要に直結する。12/4 の急落(X2)はこの構造を市場が意識した動き。

### Gaps
- 契約総額の正確な数字、1MW あたり価格、トランシェごとの期日、遅延クレジットの金額は開示なし(説明会でも規模の開示を拒否)。
- 10-Q 本文で MBZUAI・G42 の社名を直接確認できなかった(取得ツールが文書を切るため)。検索結果は「10-Q が MBZUAI 38%・70% と記載」と要約している。
- OpenAI ワラントの権利確定条件と確定済み株数は読めた範囲に記載なし。

---

## C4: 時価総額と売上倍率(11/13 と 12/4)、ロックアップ

### Takeaway
基本株式数ベースの時価総額は 11/13 で $26.4B、2026年 Core 売上見通しの約 28 倍で、主張(約 $26B・約 27 倍)とほぼ一致する。完全希薄化では $34.3B・約 36 倍になり、ロックアップは 11/9 に全面解除されている。

### Cited Findings
- 発行済株式(2026-11-05): Class A 160,084,168 + Class B 69,203,688 + Class N 13,715,508 = 243,003,364 株 — [10-Q 表紙](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm)【開】
- 終値: 2026-11-13 $108.72、2026-12-04 $105.36 — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- 1 株損失の計算から除外された潜在株式(2026-09-30、千株): 条件付発行ワラント 26,108、ストックオプション 19,503、未確定 RSU 17,139、条件付 PRSU 9,000、早期行使の買戻し対象株 481、ESPP 95、計 72,326 — 10-Q【開】
- stockanalysis.com(12/4 終値ベース、最終更新 2026-12-05、データ元 S&P Global Market Intelligence): 時価総額 $25.60B、EV $19.69B、発行済 243.00M 株、浮動株 152.60M 株、予想 PER 99.43、PS(実績)33.88、予想 PS 12.00、空売り残 24.58M 株(発行済の 10.12%)、TTM 売上 $755.77M、TTM フリー CF −$1.39B — [stockanalysis.com 統計](https://stockanalysis.com/stocks/cbrs/statistics/)【開】
- コンセンサス(S&P Global、最終更新 2026-12-02): 2026年売上 $952.53M(高 $960.5M / 低 $947.6M、アナリスト 9 名)、2027年売上 $3.00B、非GAAP EPS は 2026年 $0.29・2027年 $1.86。目標株価は平均 $210.18(低 $155 / 高 $280、11 名)— [stockanalysis.com 予想](https://stockanalysis.com/stocks/cbrs/forecast/)【開】
- 目標株価の変更: Citi $320→$250(11/16)、Craig-Hallum $325→$250(11/13)、Barclays $280 維持(11/13)、Rosenblatt $170 維持(11/23)、Morgan Stanley $178 再確認(12/2)— 同上【開】
- ロックアップ: 解除は「2026-09-30 期の決算発表後 2 取引日目の午前 6 時(東部時間)」と「目論見書日から 180 日後」の早い方。期間中に最大 約 171.1M 株(うち取締役・役員分 約 15.0M 株)が段階的に解除される見込み — [SEC 提出書類(S-1・S-1/A)の検索結果要約](https://www.sec.gov/Archives/edgar/data/2021728/000162828026029503/cerebras-sx1amay2026.htm)【検】
- 段階解除の日程: 上場 1〜2 日目に従業員分 各 約 2.5M 株、Q1 決算後 2 取引日目(6/23 発表)に 約 27.7M 株、Q2 決算後(8/12 発表)に 約 36.4M 株、8/19・9/2・9/16 に各 約 14.6M 株、9/30・10/14・10/28 に各 約 19.4M 株、残りは「Q3 決算後 2 取引日目」と「11/9(目論見書日から 180 日)」の早い方 — [Motley Fool 2026-09-21](https://www.fool.com/investing/2026/09/21/cerebras-shares-are-coming-out-of-lockup-in-waves-here-s-the-date-that-matters-most/)【開】(二次)
- 内部者は上場から 2026-10-27 までに $415M 相当を売却、市場での買いは無し — [sec-api.io 2026-11-13](https://sec-api.io/insights/cerebras-systems-cbrs-q3-2026-earnings-cloud-revenue-up-265-26-1bn-rpo-and-openai-at-34-of-revenue-sec-filing-analysis)【開】(二次)

### Inferences
- 当方計算(基本株式数 243,003,364 株):

| 基準日 | 終値 | 時価総額(基本) | ÷ 2026年 Core 売上見通し中央値 $950M | ÷ コンセンサス $952.5M | ÷ 2027年コンセンサス $3.00B |
|---|---:|---:|---:|---:|---:|
| 2026-11-13 | $108.72 | $26.42B | 27.8 倍 | 27.7 倍 | 8.8 倍 |
| 2026-12-04 | $105.36 | $25.60B | 27.0 倍 | 26.9 倍 | 8.5 倍 |

- 完全希薄化(基本 243.00M + 潜在 72.33M = 315.33M 株。自己株式法を使わない単純合算、潜在株は 9/30 時点・基本株は 11/5 時点で基準日がずれる): 11/13 は $34.28B(Core 売上 $950M の 36.1 倍)、12/4 は $33.22B(35.0 倍)。OpenAI ワラントの行使価格はほぼゼロなので、条件が満たされれば実質そのまま希薄化する。
- 予想 PER(非GAAP EPS、S&P コンセンサス 2026-12-02 時点): 2026年 EPS $0.29 に対し 11/13 は 375 倍・12/4 は 363 倍、2027年 EPS $1.86 に対し 11/13 は 58.5 倍・12/4 は 56.6 倍。11/13 時点のコンセンサス値そのものは取得できていないため、12/2 時点の予想を当てはめた参考値。
- ロックアップの全面解除日は 2026-11-09。目論見書日 5/13 の 180 日後が 11/9 で、Q3 決算(11/12 引け後)の 2 取引日後は 11/16 なので、早い方は 11/9。したがって主張日(11/14)の時点で売却制限は残っていない。
- EV/売上は 12/4 時点で $19.69B ÷ $952.5M = 20.7 倍(stockanalysis の EV を使用)。手元資金 $7.8B が時価総額の 3 割を占めるため、時価総額倍率より低く見える。

### Gaps
- ロックアップ条項の原文(424B4 の「Shares Eligible for Future Sale」)は取得ツールの文字数制限で読めず、検索結果の要約と二次記事で確認した。11/9 に実際に何株が解除されたかの会社開示は見つからない(Motley Fool の数字から逆算すると残りは約 67M 株だが、同記事の試算)。
- 11/13 時点のコンセンサス売上・EPS は未取得(データサイトは最新値のみ表示)。

---

## AA1: Applied Optoelectronics の時価総額・業績・顧客集中・希薄化

### Takeaway
時価総額 約 $4.5B(11/13)、800G/1.6T で伸びる光トランシーバー企業、希薄化リスクありという主張はすべて一次資料と一致する。主張の 3 日後に 4 本目の ATM(上限 $550M)が出て、株価は 12/4 までに 21% 下げた。

### Cited Findings
**時価総額・株数**
- 発行済 90,770,732 株(2026-11-02)— [10-Q 表紙](https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm)【開】。90,771,506 株(2026-11-16)— [424B5 2026-11-17](https://www.sec.gov/Archives/edgar/data/1158114/000110465926129051/tm2629531-1_424b5.htm)【開】
- 終値: 2026-11-13 $49.89、2026-12-04 $39.25、期間高値 $223.10(2026-05-13)— Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- stockanalysis.com(12/4 終値ベース): 時価総額 $3.56B、EV $3.31B、予想 PER 14.01、PS 4.77、予想 PS 1.74、空売り残 19.30M 株(発行済の 21.26%)、TTM 売上 $747.22M、TTM 設備投資 −$1.19B、TTM フリー CF −$1.30B — [stockanalysis.com 統計](https://stockanalysis.com/stocks/aaoi/statistics/)【開】
- コンセンサス(S&P Global、最終更新 2026-11-06): 2026年売上 $1.01B・非GAAP EPS $0.70、2027年売上 $2.38B・EPS $3.36。目標株価 平均 $109(低 $45 / 高 $165、6 名)。11/6 に Rosenblatt $220→$115、B. Riley $92→$45、Raymond James $178→$165 — [stockanalysis.com 予想](https://stockanalysis.com/stocks/aaoi/forecast/)【開】

**Q3 2026 決算(2026-11-05 発表)**
- 売上 $269.9M(Q3 2025 $118.6M、Q2 2026 $191.9M)。GAAP 粗利率 28.2%、非GAAP 28.7%(Q2 29.8%、前年同期 31.0%)。GAAP 純利益 $6.3M(1 株 $0.07)、非GAAP 純利益 $14.8M(希薄化後 $0.17)— [8-K EX-99.1](https://www.sec.gov/Archives/edgar/data/1158114/000168316826008351/aaoi_ex9901.htm)【開】
- Q4 見通し: 売上 $385–420M、非GAAP 粗利率 29.5–31%、非GAAP EPS $0.48–0.63(約 96M 株前提)— 同上【開】
- 2026-09-30 の現金・制限付現金 $621.5M(2025年末 $216.0M)、転換社債(非流動)$128.8M — 同上【開】
- 市場別売上(Q3 2026 / Q3 2025): データセンター $155.6M(57.7%)/ $43.9M、CATV $110.9M(41.1%)/ $70.6M、テレコム $2.7M / $3.7M。1〜9 月の売上は $612.9M — [10-Q](https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm)【開】
- 1〜9 月の有形固定資産取得 $702.1M、設備等の前払い $406.9M — 同上【開】

**800G・1.6T の状況(説明会、二次)**
- 800G 売上 $47.5M(前期比ほぼ 4 倍)、400G 売上 $93.4M。長期供給契約(LTA)の顧客向けに最初の 1.6T 製品が認定済み。1.6T の受注は約 $415M あるが、DSP 不足で Q4 に出荷できるのは $50–70M。DSP の制約は 2027年Q1 に大きく改善する見込み — [GuruFocus 説明会要旨 2026-11-07](https://www.gurufocus.com/news/9183963/applied-optoelectronics-inc-aaoi-q3-2026-earnings-call-highlights-record-revenue-return-to-gaap-profitability-and-a-15-billion-hyperscale-lta)【開】
- LTA: Tier 1 ハイパースケール顧客と 1.6T トランシーバーで 2026年6月〜2029年5月、想定売上 $1B–$1.5B、顧客の 1.6T 需要の 10% 以上を供給する約束。代償(trade-offs)は価格譲歩と、市場価格が上がった場合の価格据え置き。2 件目の LTA は最終段階で「1 件目の約 5 倍」になりうると CEO — 同上【開】
- 生産能力: 月 約 33 万個(Q2 末 約 20 万個)。800G+1.6T で 2026年末に月 50 万個超(従来の 65 万個から引き下げ、米国の電力・建設の遅れ)、2027年末に月 100 万個超。Q3 設備投資 $501M(うち前払い $142.8M)、Q4 はさらに増加 — 同上【開】、会社リリース【開】
- 800G の最初の量産出荷は 2026年Q1 に大手ハイパースケール顧客向けに完了 — [検索結果(説明会報道の要約)](https://finance.yahoo.com/markets/stocks/articles/applied-optoelectronics-aaoi-said-q3-001430222.html)【検】

**顧客集中**
- Q3 2026: 上位 3 顧客が売上の 41%・28%・23%、上位 10 社で 99%。1〜9 月は 42%・26%・17%。2026-09-30 の売掛金 $413.8M のうち Digicomm International が $234.5M — [10-Q](https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm)【開】
- 説明会: 10% 超の顧客は CATV 1 社(41%)とデータセンター 2 社(28%・23%)— [GuruFocus 2026-11-07](https://www.gurufocus.com/news/9183963/applied-optoelectronics-inc-aaoi-q3-2026-earnings-call-highlights-record-revenue-return-to-gaap-profitability-and-a-15-billion-hyperscale-lta)【開】
- 通期(10-K): Digicomm 53.1%(2025)/ 34.1%(2024)/ 11.3%(2023)、Microsoft 28.8% / 43.7% / 46.6%、Oracle 12.4%(2024)、ATX Networks 15.6%(2023)。2025年売上 $455.7M(2024年 $249.4M、2023年 $217.6M)、2025年の市場別は CATV 53.8%・データセンター 42.9% — [10-K(2025年度、2026-02-26 提出)](https://www.sec.gov/Archives/edgar/data/1158114/000143774926005875/aaoi20251231_10k.htm)【開】

**ATM(随時売出し)と株数の推移**
- 2026年の公募による普通株発行: Q3 に 5,309 千株・純額 $562.4M、1〜9 月に 13,084 千株・純額 $1,590.6M — [10-Q](https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm)【開】
- 2026年の ATM プログラム:

| # | 契約日 | 上限 | 実績 | 出典 |
|---|---|---|---|---|
| 1 | 2026年2〜3月 | $250M → 3/12 に $500M へ増額 | 3/12 までに 2,476,307 株・約 $249,999,983。$500M 分は 4 月に完了(二次) | [8-K 2026-03-12](https://www.sec.gov/Archives/edgar/data/1158114/000110465926027101/tm268500d1_8k.htm)【検】、[TradingKey](https://www.tradingkey.com/analysis/stocks/us-stocks/262127665-aaoi-pre-market-drop-applied-optoelectronics-tradingkey)【検】 |
| 2 | 2026-05-14 | $600M | 個別の実績は未確認(1〜9 月合計から逆算すると純額 約 $0.59B) | [8-K 2026-05-14](https://www.sec.gov/Archives/edgar/data/1158114/000110465926061168/tm2614157d2_8k.htm)【開】 |
| 3 | 2026-08-21 | $600M | 5,694,845 株、平均 $105.36、手数料控除後 $587,999,985.89。10/5 に完了発表。うち 718,324 株・約 $75.9M は 9/30 より後 | [会社リリース 2026-10-05(finviz 転載)](https://finviz.com/news/398520/applied-optoelectronics-announces-completion-of-previously-announced-at-the-market-offering)【開】、[424B5 2026-11-17](https://www.sec.gov/Archives/edgar/data/1158114/000110465926129051/tm2629531-1_424b5.htm)【開】 |
| 4 | 2026-11-17 | $550M | 販売実績の開示なし。代理人 Raymond James・Needham、手数料 2%。想定価格 $45.16 で 12,178,920 株相当 | [8-K 2026-11-17](https://www.sec.gov/Archives/edgar/data/1158114/000110465926129055/tm2629531d2_8k.htm)【開】、424B5【開】 |

- 2025年も 4 本の ATM 契約(2025-02-28、05-28、08-27、11-07 付)があった。金額・株数は読めた範囲に記載なし — [10-K(2025年度)](https://www.sec.gov/Archives/edgar/data/1158114/000143774926005875/aaoi20251231_10k.htm)【開】
- 発行済株式数(年末、百万株): 2021年 27.32、2022年 28.62、2023年 38.15、2024年 49.39、2025年 75.00、2026-09-30 89.89 — [stockanalysis.com 貸借対照表(S&P Global)](https://stockanalysis.com/stocks/aaoi/financials/balance-sheet/)【開】(二次)。75,198,817 株(2026-02-24)— 10-K 表紙【開】
- 加重平均株式数: Q3 2025 63,329 千株 → Q3 2026 85,397 千株(基本)、87,835 千株(希薄化後)— 8-K EX-99.1【開】

**転換社債・借入・Amazon ワラント**
- 2030年満期 2.75% 転換社債: 2024年12月、2026年満期 5.25% 債 約 $76.7M との交換などで元本 $125.0M を発行。利払いは 1/15・7/15、満期 2030-01-15、転換率は元本 $1,000 あたり 23.0884 株(転換価格 約 $43.31)— [8-K 2024-12(交換・契約書)](https://www.sec.gov/Archives/edgar/data/1158114/000110465924131385/tm2431223d10_8k.htm)【検】
- 2026-09-30 の転換社債の帳簿価額 $128.8M、公正価値 $305.7M。転換社債に係る逆希薄化株式 2,884 千株 — [10-Q](https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm)【開】
- 新クレジット契約(2026-10-30、East West Bank が管理代理人): リボルバー $30M+当初タームローン枠 $170M(追加 $50M まで増額可)、満期 2030-10-30、金利は Term SOFR+0.10%+2.50〜3.25%、ほぼ全資産が担保。BOK Financial との旧契約(2025-07-31 付)は 10/29 に解約 — [8-K 2026-11-04](https://www.sec.gov/Archives/edgar/data/1158114/000168316826008310/aaoi_8k.htm)【開】
- Amazon ワラント(2025-03-13 発行): 最大 7,945,399 株、行使価格 $23.6956、期間 10 年。発行時に 1,324,233 株が行使可能、残り 6,621,166 株は累計 $4B の購入に応じて権利確定。2026年1〜9 月に約 $4.1M を売上から控除 — [10-Q](https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm)【開】

**11/14 以降**
- 2026-11-06: ヒューストンの Hightower Business Park の建物 3 棟(約 736,216 平方フィート)を $102,250,000 で取得、同日付で 3 件の賃貸借を解約 — [8-K(11/12 提出)](https://www.sec.gov/Archives/edgar/data/1158114/000168316826008616/aaoi_8k.htm)【開】
- 2026-11-17 引け後に $550M の ATM を届出。翌 11/18 の報道は下落率 8〜10% — [Investing.com](https://www.investing.com/news/stock-market-news/applied-optoelectronics-falls-8-on-550-million-stock-offering-plan-5034098)【検】、[Benzinga](https://www.benzinga.com/trading-ideas/movers/26/11/63383084/applied-optoelectronics-stock-slides-on-dollar550m-atm-weeks-after-dollar600m-raise)【検】

### Inferences
- 当方計算: 11/13 は 90,770,732 株 × $49.89 = $4.53B、12/4 は 90,771,506 株 × $39.25 = $3.56B(11/17 以降の ATM 売却分は未開示のため含まない)。主張の「約 $4.5B」と一致。
- 倍率(S&P コンセンサス 2026-11-06 時点): 2026年売上 $1.01B に対し 11/13 は 4.5 倍・12/4 は 3.5 倍。2026年 EPS $0.70 に対し PER は 11/13 で 71 倍・12/4 で 56 倍、2027年 EPS $3.36 に対し 14.8 倍・11.7 倍。2027年予想は売上が 2.4 倍になる前提で、達成は DSP 供給と米国工場の立ち上げ次第。
- 株数は 2023年末 38.15M → 2026-11-16 90.77M で 2.38 倍(+138%)、2025年末比でも +21%。2026年の ATM は 4 本・上限合計 $2.25B、うち純額 約 $1.67B を 11/16 までに調達済み(1〜9 月 $1,590.6M + 10 月の約 $75.9M から手数料 2% を引いた額)。
- 潜在株を単純合算すると約 103.1M 株(RSU 0.92M、PSU 0.59M、Amazon ワラント 7.95M、転換社債 2.88M)。これに 4 本目の ATM を全額 $45.16 で消化した場合の 12.18M 株を足すと約 115M 株で、現状比 +27%。
- 転換社債の元本残高は約 $124.9M と推定(逆希薄化株式 2,884 千株 ÷ 転換率 23.0884)。株価 $39.25 は転換価格 $43.31 を下回る。
- 顧客 41% は CATV の Digicomm(売掛金の 57% を占める)とみてよい。データセンターの 28%・23% の 2 社の社名は 10-Q に書かれていない(Microsoft と Amazon の可能性が高いが未確認)。
- 9/30 時点の現金 $621.5M は、四半期設備投資(Q3 約 $0.5B、Q4 はさらに増加)の 1〜2 四半期分にしか相当しない。11/17 の ATM はその帰結。経営陣は 11/5 の説明会で「株式より借入に傾いている」と述べた(GuruFocus)が、12 日後に株式での調達枠を設定した。

### Gaps
- GuruFocus の説明会要旨は「前週に $1.2B の借入枠に署名」と記すが、一次資料(8-K 2026-11-04)で確認できる新規枠は $200M(+増額 $50M)だけで、食い違う。$1.2B の出所は確認不能。
- Simply Wall St(2026-12-03)は「Tier 1 ハイパースケール顧客と 800G トランシーバー・レーザーダイオードの複数年供給契約、2030年まで数十億ドルの購入確約」と書くが、発表日も出典も示しておらず、EDGAR には 11/17 より後の 8-K が無い(12/6 確認)。新しい契約なのか既存 LTA の言い換えなのか確認不能 — [Simply Wall St](https://simplywall.st/stocks/us/tech/nasdaq-aaoi/applied-optoelectronics/news/applied-optoelectronics-aaoi-what-is-behind-the-fresh-attent-1)【開】
- 2023年・2024年の ATM の本数・金額・株数、2025年の 4 本の金額は未確認(10-K の該当箇所が取得範囲外)。会社 IR サイトのリリース一覧は HTTP 404 で開けなかった。
- 4 本目の ATM の 11/17 以降の販売実績は未開示(次の 10-K か完了リリースまで不明)。
- Q4 見通し $385–420M がコンセンサス $427M を下回ったという指摘は検索結果の要約のみ【検】。

---

## P1: POET Technologies の売上・時価総額・現金・決算日

### Takeaway
4 つの数値はすべて正確で、現金+短期投資 $796M も桁の誤りではない(2026-06-30 に $796.3 million)。11/16 の Q3 決算で売上は四半期 $1.03M に増えたが、時価総額は 12/4 に手元資金を下回った。

### Cited Findings
**主張の 4 項目**
- 四半期売上: Q3 2025 $298,434、Q4 2025 $341,202、Q1 2026 $503,389、Q2 2026 $569,925、Q3 2026 $1,026,087 — [6-K EX-99.1(Q3 決算リリース)](https://www.sec.gov/Archives/edgar/data/1437424/000117184326007469/exh_991.htm)【開】
- 「Cash and short-term investments were $774.3 million at quarter-end」(2026-09-30)、2026-06-30 は $796.3 million — 同上【開】。Q2 リリースも $796.3 million — [6-K 2026-08-13](https://www.sec.gov/Archives/edgar/data/0001437424/000117184326005485/exh_991.htm)【前】
- 貸借対照表(2026-09-30 / 2025-12-31): 現金同等物 $276,018,170 / $39,959,201、短期投資(1 年以内満期の GIC)$498,354,602 / $273,439,102、デリバティブ・ワラント負債 $15,605,786 / $135,631,585 — [6-K 中間財務諸表](https://www.sec.gov/Archives/edgar/data/1437424/000149315226051994/ex99-1.htm)【開】
- 発行済普通株式: 174,215,937 株(2026-09-30 および 2026-11-16)— 中間財務諸表・[MD&A](https://www.sec.gov/Archives/edgar/data/1437424/000149315226051994/ex99-2.htm)【開】
- Q3 決算の公表日は 2026-11-16(6-K 2 本を同日提出、リリース題名「POET Technologies Reports Record Q3 2026 Revenue of $1.03M, Up 244%」)— [EDGAR 提出一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001437424&type=&dateb=&owner=exclude&count=40)【開】。stockanalysis は「11/16 寄り付き前」と表示 — [stockanalysis.com 統計](https://stockanalysis.com/stocks/poet/statistics/)【開】
- 終値: 2026-11-13 $5.13、2026-12-04 $4.30、期間高値 $20.57(2026-05-14)、期間安値 $3.42(2026-11-20)— Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md

**Q3 2026 決算(2026-11-16)**
- 純損失 $7,560,556(1 株 $0.04、非現金のワラント再評価益 $6.4M を含む)。ワラント再評価を除く非 IFRS 純損失は $13,938,791。研究開発費 $5,377,160、株式報酬 $5,720,035 — 決算リリース【開】
- 営業 CF は Q3 −$12.7M、Q2 −$12.2M。1〜9 月の営業 CF −$33,669,803、売上 $2,099,401、純損失 $31,242,702 — 決算リリース・中間財務諸表【開】
- 事業の状況: 顧客 9 社・16 プロジェクト、うち 7 社が 2027年に POET のエンジンで量産入りの見込み。$1M 超の発注をした顧客は 4 社。既存顧客から $2.4M の発注。Tier 1 レーザー企業(社名非開示)と外部光源エンジンの開発契約。マレーシアのファウンドリーでウエハー能力を約 10 倍確保、ペナンの組立ラインに $45M 超を投資(2027年半ばに稼働目標)。従業員 164 名 — 決算リリース【開】
- 見通し: 現在の受注残(当初 2026年に出荷予定だった 30,000 個を含む)は 2027年Q2 までに出荷。Q4 の出荷数は 1〜9 月の合計を上回る見込み。1.6T エンジンは 2027年に量産立ち上げ、Blazar ハイブリッドレーザーは 2027年上期サンプル・2028年初め量産目標。時期は顧客側のモジュール認定に左右される。次回決算と初の四半期説明会は 2027-03-01 — 決算リリース【開】
- 経営: Giovanni Pacelli が 2026-11-02 付で CFO に就任(Thomas Mika の後任)。Bardia Pezeshki 氏と Jean F. Rankin 氏が取締役に — 決算リリース【開】

**顧客・提携先(光インターポーザーの商業化)**
- Lumilens: 2026-05-14 に供給契約を発表、初回発注 $50M、5 年で累計 $500M 超に拡大しうる。製品は組立開発中で年内に検証予定 — [MD&A](https://www.sec.gov/Archives/edgar/data/1437424/000149315226051994/ex99-2.htm)・決算リリース【開】
- 供給契約の顧客に対するワラント 22,921,408 個(行使価格 $8.25、満期 2035-05-13、権利確定済みは 2,292,140 個)— 中間財務諸表【開】。相手が Lumilens であることは報道ベース — [Sherwood News](https://sherwood.news/markets/poet-technologies-surges-after-50-million-purchase-order-to-launch-partnership-for-new-ai-infrastructure/)【検】
- LITEON(2026-03-16、光モジュールの共同開発)、Lessengers(2026-03-17、1.6T 2×DR4 モジュールの共同開発)、Globetronics(マレーシアの組立・試験、年 100 万個の能力)、NationGate(光源の生産設備を設置中)。Sanan IC との合弁は解消 — MD&A【開】
- Marvell(Celestial AI を買収)は 2026-04-23 付の書面で Celestial AI からの発注をすべて取り消し、POET が守秘義務に反して発注・出荷情報を開示したと指摘 — [6-K 2026-04-27 の検索結果要約](https://www.sec.gov/Archives/edgar/data/0001437424/000117184326002726/exh_991.htm)【検】
- 800G 受信エンジンは認定済みで 2024〜2025年に複数顧客のモジュールに採用。出荷個数・受注残の金額は MD&A に記載なし — MD&A【開】
- 期中に「係属中の訴訟の被告」とされ対応を検討中(内容の記載なし)。ある会社に年利 6% で $30M を貸し付け、主要サプライヤーに $2,955,150 を出資 — 中間財務諸表・MD&A【開】

**資金調達と株数**
- 2026-01-23: 20,689,656 株 × $7.25 = $150,000,006(手数料 $7,657,002)。2026-05-18: 19,047,620 ユニット × $21.00 = $400,000,020(1 ユニット=1 株+行使価格 $26.25・満期 2029-05-18 のワラント 1 個)— 中間財務諸表【開】
- 調達額の推移: 2024年「$80M 超」、2025年 $55M、2025年Q4 $225M、2026年Q1 $150M、2026年Q2 $400M、2024年以降の累計「$840M 超」— MD&A【開】
- 2025年10月: 20,689,655 株 × $7.25 = $150M — [424B5 2026-01](https://www.sec.gov/Archives/edgar/data/1437424/000149315226003330/form424b5.htm)【前】
- 発行済株式数: 2023-12-31 42,488,045(20-F 表紙)【検】、2025-01-01 76,507,157、2025-12-31 132,021,526、2026-09-30 174,215,937 — [20-F(2023年度)](https://www.sec.gov/Archives/edgar/data/1437424/000149315224011806/form20-f.htm)【検】、中間財務諸表【開】。年末値 36.49M(2021)/ 37.84M(2022)/ 42.49M(2023)/ 76.51M(2024)— [stockanalysis.com 貸借対照表](https://stockanalysis.com/stocks/poet/financials/balance-sheet/)【開】(二次)
- 潜在株(2026-09-30): ワラント 78,729,968 個(加重平均行使価格 $9.28、$1.09〜$26.25)、ストックオプション 5,216,495 個(同 $2.12)、RSU 5,785,031 個 — 中間財務諸表【開】
- stockanalysis.com(12/4 終値ベース): 時価総額 $749.13M、EV −$16.98M、PS 306.94、PB 0.88、TTM 売上 $2.44M、TTM 純損失 $73.91M、TTM フリー CF −$61.22M、空売り残 22.28M 株(12.79%)、アナリスト予想の掲載なし — [stockanalysis.com 統計](https://stockanalysis.com/stocks/poet/statistics/)【開】

### Inferences
- TTM 売上(11/13 時点=2025Q3〜2026Q2)は $298,434+$341,202+$503,389+$569,925=$1,712,950 で主張の $1.71M と一致。Q3 公表後は $2,440,603。
- 時価総額: 11/13 は 174,215,937 株 × $5.13 = $893.7M(暫定ノートが使った旧株数 173.04M なら $887.7M)、12/4 は × $4.30 = $749.1M。売上倍率は 11/13 で約 522 倍、12/4 で約 307 倍。
- 12/4 の時価総額 $749M は 9/30 の現金+短期投資 $774.4M(1 株あたり $4.44)を下回る。市場は事業価値をゼロ以下と評価していることになる。ただし Q3 に現金+短期投資は $22.0M 減っており(営業 CF −$12.7M に設備投資・貸付等)、ペナンの新ライン $45M 超も控える。
- 株数は 2023年末 42.49M → 2026-09-30 174.22M で 4.1 倍(+310%)。潜在株を単純合算すると 263.9M 株。ただしワラントの多くは行使価格が株価を大きく上回る(5 月発行分は $26.25、供給契約の顧客向けは $8.25 で 9 割が未確定)。
- 2025年Q4 の調達 $225M は、10 月の $150M と、行使価格 CAD 9.78・満期 2030-10-07 のワラント 13,636,364 個を伴う別の案件(差額 $75M)の合計と推定。
- 2026年5月の調達は 1 ユニット $21.00 で、12/4 終値 $4.30 はその 20% の水準。高値圏で数年分の資金を確保した一方、5 月の買い手は約 80% の含み損。
- 現金は十分(営業 CF ベースで年 $50M 前後の流出に対し $774M)なので短期の追加増資の必要性は低い。リスクは資金ではなく商業化の遅れ(30,000 個の出荷が 2027年Q2 へ後ずれ、Marvell 向けの取り消し)。

### Gaps
- 2024年の個別の増資(日付・株数・価格)と 2025年1〜9 月の $55M の内訳は未確認。2024年12月に 5,555,556 株の登録直接募集があったことは検索結果のみ【検】。
- Lumilens へのワラント付与を明記した一次資料は開いていない(財務諸表は「供給契約の顧客」としか書かない)。
- 訴訟の内容、$30M の貸付先、$1M 超の発注をした 4 社の社名は非開示。
- 主張の「次回決算 11/16」が発表前にどこで告知されたかは、検索結果(会社が 11/16 に発表すると予告)でのみ確認【検】。

---

## X1: 競争優位の分析材料(Cerebras の技術・TSMC 依存・資本集約度/AAOI・POET の競合と CPO)

### Takeaway
Cerebras の強みは出力トークンの生成速度だが、最近は GPU に前段処理を任せる構成に移っており、事業は自前でデータセンターを抱える資本集約型で、遅延の原因も半導体ではなく土地・電力・建屋にある。AAOI と POET は中国・米国の大手に規模で劣り、当面の制約は需要ではなく DSP 供給と量産立ち上げである。

### Cited Findings
**Cerebras**
- 速度に関する会社発言: Kimi K3.1 を「up to 2,000 tokens per second」で提供。「around 250, 300 tokens per second, we are more economical」(この速度帯では自社の方が経済的との趣旨)— [Motley Fool 書き起こし 2026-11-13](https://www.fool.com/earnings/call-transcripts/2026/11/13/cerebras-cbrs-q3-2026-earnings-call-transcript/)【開】(二次)
- 製品計画: WSE-5 は 6/15 にテープアウト、CS-5 は 2027年初夏に量産、「The CS-5 will more than double the speed of CS-4」、CS-3 から CS-4 への切り替わりは 2027年Q1 — 同上【開】
- 分離型推論: 「Today, our cloud serves customers using AMD GPUs for prefill and Cerebras CS-3 systems for decode」— 同上【開】。2026-11-17 に本番稼働を発表、CS-3 単独比で 1MW あたりスループット 5 倍(GPT-OSS-120B の共有エンドポイントで 11/14 に社内計測、比較対象は自社の CS-3 単独構成)。早期利用先に AWS、Fireworks AI など。AMD との技術提携は 7/23 発表 — [HyperFRAME Research 2026-11-27 ほかの検索結果](https://hyperframeresearch.com/2026/11/27/is-amd-prefill-plus-cerebras-decode-a-smart-split-in-ai-inference/)【検】
- Nvidia との協業(2026-12-01): Nvidia GB300 NVL72 が前段処理(prefill)、Cerebras CS-3 がトークン生成(decode)、Nvidia Dynamo が両者を調整。2026年中に Cerebras Cloud で提供、顧客データセンターへの導入は開始済み、2027年は Vera Rubin NVL72 と CS-4/CS-5 に拡張。金額・出資・購入確約の開示なし、性能の数値なし、顧客名なし — [NVIDIA Newsroom 2026-12-01](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)【開】(一次)
- TSMC: 「we have sufficient wafer commitments from TSMC」「Our yields from TSMC, which are the fab yields, are high」— 書き起こし【開】(二次)。目論見書の図版に「5nm TSMC process」— [424B4](https://www.sec.gov/Archives/edgar/data/2021728/000162828026035214/cerebras-424b4.htm)【開】。1〜9 月の仕入れは 2 社が 12%・11% — [10-Q](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm)【開】
- 資本集約度: 1〜9 月の有形固定資産取得 $1,046.1M(GAAP 売上 $584.3M)。オペレーティング・リース負債 $621.1M、OpenAI からのローン残 $829.1M — 10-Q【開】。未開始のデータセンター賃借は割引前 $8.5B(2026〜2027年開始)、有形固定資産 $1.51B(米国 $1.30B、カナダ $210M)— [sec-api.io 2026-11-13](https://sec-api.io/insights/cerebras-systems-cbrs-q3-2026-earnings-cloud-revenue-up-265-26-1bn-rpo-and-openai-at-34-of-revenue-sec-filing-analysis)【開】(二次)
- 目論見書のリスク記載: データセンター確保には「significant upfront costs, prepayments, and/or financial guarantees」が必要 — 424B4【開】
- 遅延の原因は「exclusively land, power, shell」、計画復帰は 2027年下期 — 書き起こし【開】

**AAOI・POET の競合と CPO**
- AAOI が 10-K で挙げる競合: Coherent、Eoptolink、Foxconn Interconnect Technology、InnoLight、Intel、Lumentum、Mitsubishi、Molex、Source Photonics、Sumitomo Electric — [10-K(2025年度)](https://www.sec.gov/Archives/edgar/data/1158114/000143774926005875/aaoi20251231_10k.htm)【開】
- AAOI の説明会: レーザー製造の粗利率は 60% 超、NPO・CPO 向けレーザーで 4〜5 社と認定作業中(前払いから量産品の納入(volume delivery)まで 18〜24 か月)、InP(インジウムリン)の供給は 2027年まで足りるが CPO/NPO の立ち上がりでは要注意、DSP は 2 社を認定済みで 3 社目を進行中 — [GuruFocus 2026-11-07](https://www.gurufocus.com/news/9183963/applied-optoelectronics-inc-aaoi-q3-2026-earnings-call-highlights-record-revenue-return-to-gaap-profitability-and-a-15-billion-hyperscale-lta)【開】(二次)
- AAOI の非GAAP 粗利率 28.7% は見通し(29–30.5%)を下回った。低採算の 400G の比率上昇が理由 — 同上【開】
- CPO の動向(ブログ・集計サイト、裏付けなし): Broadcom Tomahawk 6「Davisson」は光接続の電力を挿抜型比で 70% 削減と主張、Nvidia は 2026年6月に Spectrum-X の CPO スイッチを出荷開始、800G 挿抜型は 16–17W に対し CPO エンジン+外部レーザーは 4–5W。2026〜2027年に挿抜型の需要を覆すことはないが、価値はシリコンフォトニクスとレーザーの層に集まるとの見方 — [Macroplane](https://macroplane.com/blog/photonics-stocks)【検】、[momoview](https://momoview.com/blog/en/posts/ai-optical-module-investment-landscape-2026-transceiver-demand-laser-scarcity-cpo-picks-and-shovels/)【検】
- シェアの推計(同上、出所・算出方法の記載なし): InnoLight が 800G の世界シェア約 35%、InnoLight+Eoptolink が Nvidia の 800G 増分の約 60%、Coherent がトランシーバー全体で約 22%。Nvidia は 2026年3月に Coherent と Lumentum に計 $4B を出資(InP 能力の拡大目的)— 同上【検】
- Lumentum は 10-K(2026年6月期)で、自社のコヒーレント挿抜型トランシーバーと、CPO 向けの先端パッケージを供給すると記載 — [Lumentum 10-K の検索結果](https://www.sec.gov/Archives/edgar/data/0001633978/000162828026057358/lite-20260627.htm)【検】
- Marvell は 12/1 に 2027年度 Q3 決算(売上 $3.16B、データセンター売上 $2.65B・前年比 +75%)を発表し 2028年度売上見通しを $22B 超に引き上げたが、目標株価の引き下げが相次いだ。Lumentum は Marvell による全株式交換での買収が係属中(2027年末までの完了見込み)と記載 — [24/7 Wall St. 2026-12-02](https://247wallst.com/investing/2026/12/02/applied-optoelectronics-falls-6-as-marvells-report-hits-optics-and-networking-stocks-coherent-drops-3-lumentum-slides-2/)【開】(二次)
- POET: 製品は 100G〜1.6T の光エンジンと外部光源(LightBar)。競合について MD&A は社名を挙げず「a number of companies that have developed or are developing integrated optical products」とのみ記載 — [MD&A](https://www.sec.gov/Archives/edgar/data/1437424/000149315226051994/ex99-2.htm)【開】

### Inferences
- Cerebras の差別化は「出力(decode)の速さ」に絞られてきた。前段処理を GPU に任せる構成は 1MW あたりの効率を上げるが、同時に (1) GPU の調達が必要になり、(2) Nvidia・AMD が自社の系に Cerebras を組み込む形になるため、「GPU の代替」ではなく「GPU の補完」という位置づけに変わる。12/1 の協業に金額の約束が無い点も、この読みと整合する。
- 資本集約度: 設備投資は売上の 1.8 倍、未開始リース $8.5B は年間売上見通しの約 9 倍。RPO $26.1B を売上に変えるには、同社が自分でデータセンター容量(700MW)を期日どおり立ち上げる必要があり、ここが実際に遅れている。ボトルネックは TSMC のウエハーではなく電力と建屋だと会社自身が述べている。
- TSMC については、会社は「十分な確約」と「高い歩留まり」を述べるだけで、単独依存を明記したリスク記載は今回読めた範囲に無かった。ただし現行品は TSMC 製で、代替ファウンドリーへの言及は見当たらない。
- AAOI は自社製レーザーを持つ垂直統合が強みだが、粗利率は 28〜29% でレーザー単体の 60% 超とは大きな差がある。売上の 4 割は CATV(Digicomm 1 社)で、データセンター向けは顧客 2 社に依存し、DSP は外部調達。規模では InnoLight・Eoptolink・Coherent に劣る(定量的なシェアは一次資料で未確認)。
- CPO は AAOI にとって挿抜型モジュールの数量を中期的に削る脅威であり、同時にレーザー供給の機会でもある(4〜5 社と認定中)。POET にとっては外部光源エンジンが機会になるが、売上は四半期 $1M で、実績の裏付けはまだ無い。
- POET の「競争優位」は現時点では技術の主張と手元資金 $774M であり、量産実績・大口顧客の継続発注では証明されていない(Marvell 向け取り消し、出荷の後ずれ)。

### Gaps
- InnoLight・Eoptolink・Coherent・Lumentum・Fabrinet・Broadcom・Marvell の市場シェアや 800G/1.6T 出荷量を一次資料(各社の決算資料、LightCounting などの調査会社)で確認していない。上記のシェアはブログ由来で信頼度が低い。
- Fabrinet(受託製造)と Broadcom(DSP・CPO スイッチ)の位置づけは今回調べていない。AAOI の DSP 調達先の社名も未確認。
- Cerebras と Nvidia GPU・ハイパースケーラー ASIC・Groq との第三者ベンチマーク比較は未取得。速度の数値は会社発言のみ。次世代品(WSE-5)の製造プロセスも確認できていない。
- 424B4 の TSMC に関するリスク記載、購入確約の金額は取得範囲外。
- Marvell による Lumentum 買収、Nvidia の Coherent・Lumentum への出資は二次情報のみで、一次資料は開いていない。

---

## X2: 2026-11-14〜12-06 の動きと株価変動の理由

### Takeaway
3 銘柄とも 11/20 の急落と 11/23 の急騰は Nvidia の経営問題に連動した市場全体の動きで、固有の材料は Cerebras の Nvidia 協業(12/1)と OpenAI 懸念(12/4)、AAOI の $550M ATM(11/17)、POET の Q3 決算(11/16)である。

### Cited Findings
**Cerebras(11/13 $108.72 → 12/4 $105.36、−3.1%)**
- 11/13 +11.2%: 前日引け後の Q3 決算を受けた上昇 — price_data.md、[8-K 2026-11-12](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073366/cbrsannouncesfinancialresu.htm)【開】
- 11/16 Citi が目標株価を $320→$250 に引き下げ(買い継続)— [stockanalysis.com 予想](https://stockanalysis.com/stocks/cbrs/forecast/)【開】
- 11/17 AMD GPU と組み合わせた分離型推論の本番稼働を自社ブログで発表 — [検索結果](https://hyperframeresearch.com/2026/11/27/is-amd-prefill-plus-cerebras-decode-a-smart-split-in-ai-inference/)【検】
- 11/20 −4.9%($82.67)、11/23 +19.2%($98.51): 11/20 は SOX −10.73%、11/23 は Nvidia の Huang 氏 CEO 復帰で SOX +14.03% — price_data.md、同フォルダの market_timeline.md(別担当の検証ノート)
- 12/1 +17.3%($116.77): GTC Washington, D.C. で Nvidia との複数年協業を発表 — [NVIDIA Newsroom 2026-12-01](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)【開】
- 12/2 Morgan Stanley が買い・目標 $178 を再確認 — stockanalysis.com 予想【開】
- 12/4 −17.7%($105.36、出来高 約 14.8M 株、時間外 $101.85): 「OpenAI の年換算売上は 11 月末に約 $50B で社内目標を 20% 近く下回る」との報道を受けた売り。同日 Nvidia −7.81%、SOX −6.40%。6/24 の −19.60% 以来、上場来 2 番目の下落率。協業発表前(11/30 $99.56)比ではなお +5.8% — [24/7 Wall St. 2026-12-05](https://finance.yahoo.com/markets/stocks/articles/nvidia-bump-mostly-gone-cerebras-133705357.html)【開】(二次)。6 営業日続伸後の利益確定との解説 — Benzinga 記事の検索結果要約【検】
- EDGAR 上、11/12 の 8-K・10-Q の後は Schedule 13G/A(11/16、4 件)のみで、新しい 8-K は無い — [EDGAR 提出一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0002021728&type=&dateb=&owner=exclude&count=40)【開】

**AAOI(11/13 $49.89 → 12/4 $39.25、−21.3%)**
- 11/16 −9.5%($45.16): 半導体・光関連が全面安(同日 CAMT −8.3%、AEHR −10.5%、POET −9.2%)— price_data.md
- 11/17 引け後に $550M の ATM を届出、11/18 −9.8%($40.79)。10 月初めに $600M の ATM を完了した直後だったことが嫌気された — [8-K 2026-11-17](https://www.sec.gov/Archives/edgar/data/1158114/000110465926129055/tm2629531d2_8k.htm)【開】、[Benzinga](https://www.benzinga.com/trading-ideas/movers/26/11/63383084/applied-optoelectronics-stock-slides-on-dollar550m-atm-weeks-after-dollar600m-raise)【検】
- 11/20 −16.5%($32.93)、11/23 +17.5%: 市場全体に連動 — price_data.md
- 12/2: Marvell 決算(12/1 引け後)後に光関連が売られ、午前に −6%($41.31)。終値は $43.00(−1.8%)— [24/7 Wall St. 2026-12-02](https://247wallst.com/investing/2026/12/02/applied-optoelectronics-falls-6-as-marvells-report-hits-optics-and-networking-stocks-coherent-drops-3-lumentum-slides-2/)【開】、price_data.md
- 12/4 −10.2%: ハイテク株全面安の中での下落 — [Seeking Alpha](https://seekingalpha.com/news/4679613-applied-optoelectronics-sinks-10-amid-broad-technology-pullback)【検】
- 12 月に入ってからの会社発表(リリース・8-K)は見つからない — [EDGAR 提出一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001158114&type=&dateb=&owner=exclude&count=40)【開】

**POET(11/13 $5.13 → 12/4 $4.30、−16.2%)**
- 11/16 −9.2%($4.66): Q3 決算の公表日。売上は過去最高だが、30,000 個の出荷が 2027年Q2 までに後ずれ — [6-K EX-99.1](https://www.sec.gov/Archives/edgar/data/1437424/000117184326007469/exh_991.htm)【開】、price_data.md
- 11/20 −16.0%($3.42、期間安値)、11/23 +15.2%: 市場全体に連動 — price_data.md
- 12/1 +12.1%、12/2 に $4.60 台: 売られすぎの買い戻しと空売りの買い戻しとの解説 — [Kalkine](https://kalkine.com.au/news/technology/shares-of-poet-technologies-nasdaqpoet-climb-14-on-record-third-quarter-revenue-and-a-tenfold-capacity-build-what-penny-stock-investors-should-know)【検】
- 11/24 時点で「手元資金(1 株 約 $4.44)を下回って取引」との指摘 — [24/7 Wall St. 2026-11-24](https://247wallst.com/investing/2026/11/24/wall-street-may-not-be-ready-for-whats-coming-next-for-this-little-known-ai-stock/)【検】
- 12 月の新規受注・増資の発表は見つからない。EDGAR 上、11/16 より後の 6-K は無い — [EDGAR 提出一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001437424&type=&dateb=&owner=exclude&count=40)【開】

### Inferences
- Cerebras の 12/1 の上昇は「Nvidia が競合を取り込んだ」という安心感による再評価で、売上や契約額の裏付けは無い。12/4 にその上昇分の約 8 割が消えたのは、同社の価値が Nvidia との関係よりも OpenAI の支払い能力(RPO の大半・売上の 34%)に依存していることを示す。
- 11/16 は AAOI −9.5%、POET −9.2%、CBRS −7.1%、ACMR −8.2%、AEHR −10.5% と小型の AI 関連が一斉に下げており、POET の下落を Q3 決算だけの反応と断定はできない。
- AAOI の −21.3% のうち、固有要因と言えるのは 11/18 の ATM(−9.8%)。残りは市場連動で、11/20 から 11/23 は往復した。株価が $223(5/13 高値)から $39 まで下がった結果、同じ金額を調達するのに必要な株数は高値時の約 5 倍になり、希薄化の負担が重くなっている。
- 3 銘柄とも 11/13 から 12/4 の間に 30〜40% 幅で往復しており、11/13 時点の時価総額や倍率は「その日の値」にすぎない。

### Gaps
- 12/4 の OpenAI 収益未達の元報道(market_timeline.md は WSJ と記載)は今回開いていない。24/7 Wall St. の記述を経由した確認にとどまる。
- 11/18(CBRS −9.6%)、11/24(CBRS −9.9%、POET −9.1%)の固有材料は見つからなかった。市場連動(11/24 はエンティティリスト追加とメモリ格下げ、market_timeline.md 参照)とみられるが、銘柄固有の記事は確認していない。
- Benzinga の Cerebras 記事(12 月)は HTTP 403 で開けなかった(回避はしていない)。AAOI の IR サイトのリリース一覧は HTTP 404。
- AMD との 11/17 の発表は Cerebras の自社ブログが一次資料だが、開いていない(二次記事の要約のみ)。
