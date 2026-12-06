# NVIDIA メモ(nvidia.md)の独立再検証

- 検証日: 2026-12-06(日)。直近の米国市場終値は 2026-12-04(金)。対象は nvidia.md の判定表 N1〜N9 と、最終レポートが引用しそうな本文の数値。
- 方法: メモが挙げた出典を本セッションで自分で開き、数値・日付・氏名を照合した。SEC 提出書類と会社資料は WebFetch、stockanalysis.com / Yahoo Finance / Nasdaq は curl(`research-client/1.0`)で取得。株価は price_data.md の終値をそのまま使用。
- 結論の要約: 判定表の中核(N1〜N7)は一次資料で確認できた。直すべき点は N8 に2件(供給コミットメントの年度別内訳、$518B の内訳)と N9 に1件(12/04 の下落と NT 10-Q の時間関係)。加えて、メモが「一次資料で確認できない」とした Q3 の顧客集中と地域別売上は、11/17 の 8-K の Exhibit 99.3 に載っていた。

## 1. 検証結果の表

| ID | メモの記載 | 出典で確認した内容(短い引用つき) | 判定 | 出典URLと日付 |
|---|---|---|---|---|
| N1 | Q2 FY27 売上 $96.2B(+106% YoY)、DC $89.0B(92.5%)。Q3 ガイダンス $108.0B ±2%、粗利率 74.0% ±50bp。Q3 実績 $115.8B、Q4 ガイダンス $130.0B ±3%(14週) | Q2 リリース: 売上 $96,221M、+18% QoQ、+106% YoY。DC $89.0B、+18% / +117%。見通し「$108.0 billion, plus or minus 2%」、粗利率 74.0% ±50bp、opex GAAP 約$9.2B / non-GAAP 約$9.0B、「not assuming any Data Center compute revenue from China」。Q2 10-Q: C&N $88,299M、Graphics $7,922M。Q3 リリース: 売上 $115,844M、+20% / +103%、DC $107.6B、+21% / +110%。Q4「$130.0 billion, plus or minus 3%」、追加の1週を含む | 確認 | https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027 (2026-08-26) / https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm (2026-11-17) |
| N2 | Q2 FY27 粗利率 GAAP 75.0% / non-GAAP 75.0%。6四半期推移。Q4 ガイダンス 71.0–72.0% | Q2 FY27 75.0 / 75.0、Q1 FY27 74.9 / 75.0、Q2 FY26 72.4 / 72.5(Q2 リリース)。Q4 FY26 75.0 / 75.1、Q1 FY26 60.5 / 60.8(Q1 リリース)。Q3 FY27 74.8 / 74.9、Q3 FY26 73.4 / 73.5、Q4 見通しは GAAP・non-GAAP とも 71.0%〜72.0%(Q3 リリース)。前四半期比の低下は「the initial Rubin ramp」、9か月累計 74.9 / 75.0(前年 69.3 / 69.4)(CFO commentary)。non-GAAP は「no longer exclude stock-based compensation expense」。電話会議の「What we provided here in Q4 is our bottom」「72 to 73 range in fiscal year '28」は第三者書き起こし(二次) | 確認 | 同上 / https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2027 (2026-05-20) / https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm (2026-11-17) |
| N3 | 11/11 に Huang 氏が辞任、Kress 氏が暫定 CEO。11/22 付で復職(8-K 11/23)。12/4 の NT 10-Q で重要な欠陥を開示 | 8-K(Date of Report「November 11, 2026」、受理 2026-11-12 08:52:41、Item 5.02 / 9.01): 取締役会が「accepted the resignation of Jen-Hsun Huang」、即時発効。Kress 氏 age 59 を「interim Chief Executive Officer, while the Board conducts a search for a new Chief Executive Officer」。Jones 氏 age 73 を Chair に。理由・意見相違・報酬の記載なし。Ex.99.1(November 12, 2026 付)も理由・調査への言及なし、決算は 11/17 約 1:20 p.m. PT。8-K(Date of Report「November 22, 2026」、受理 2026-11-23 08:57:54): 「reinstated」、即時発効、Kress 氏は EVP 兼 CFO を継続。8-K 本文に「全会一致」はなく、Ex.99.1 に「The Board of Directors voted unanimously to reinstate Mr. Huang」「poses no national security risk」「the committee's investigation will proceed to conclusion」「National Security and Export Control Committee」「NVIDIA will continue to cooperate with ongoing government investigations and inquiries」(機関名なし)。NT 10-Q(受理 2026-12-04 16:45:13): 下記「3つのガバナンス書類」を参照。11/8 の取締役会声明も開いて確認 | 確認(細部に修正あり。訂正 5〜7) | https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm (2026-11-12) / https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm (2026-11-23) / https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm (2026-12-04) |
| N4 | 決算は 11/17。Q3 売上 $115.8B、DC $107.6B、粗利率 74.8 / 74.9、EPS $2.70 / $2.68。Q4 $130.0B ±3%、71.0–72.0%、中国 DC compute ゼロ。FY28 成長 約75%(二次) | 11/12 リリース: 11/17(火)約 1:20 p.m. PT、電話会議 2 p.m. PT。8-K(Date of Report November 17, 2026)は Item 2.02 / 9.01、Ex.99.1〜99.3。Q3: 営業利益 GAAP $77,520M / non-GAAP $77,883M、純利益 $65,287M / $64,870M、EPS $2.70 / $2.68(前年 $1.30 / $1.27)、希薄化後株式数 24,186M。Q4: opex 約$11.0B / 約$10.7B、税率 16.0–18.0%、中国ゼロ前提。還元 $28.1B、買い戻し枠残 約$227.3B、配当 $0.25(12/23 支払、基準日 12/2)。Kress 氏は「interim CEO and executive vice president and chief financial officer」。FY28 成長 70% → 75% は CNBC と書き起こし(二次)で一致。市場予想(EPS $2.48、売上 $109.10B、DC $101.87B、粗利率 74%、Q4 $125.1B)は CNBC で確認 | 確認(FY28 見通しと電話会議の内容は二次のみ) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm (2026-11-17) / https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html (2026-11-18 更新) |
| N5 | 11/13 終値 $162.85、予想PER 13.5倍(stockanalysis 13.46倍、11/14 時点)。12/04: 実績PER 14.91倍、Forward PE 9.59倍、FY27E $9.66、FY28E $16.61、時価総額 $3.35T | 終値は price_data.md のとおり。stockanalysis(「Last updated: Dec 5, 2026」、S&P Global Market Intelligence): 時価総額 3.35T、EV 3.29T、株数 24.15B(-1.06%)、PE 14.91、Forward PE 9.59、EPS $9.31、インサイダー 3.69%、時間外 133.62(-3.74%、7:59 PM EST)。forecast(Dec 4, 2026 更新): FY2027 EPS 9.66(高 10.10 / 低 9.39、53名、+102.44%)、売上 423.80B、FY2028 EPS 16.61(+71.97%)、売上 727.02B、Forward PE 14.38、目標株価 $239.11(63名)、「EPS and Forward PE are based on non-GAAP adjusted numbers」。11/14 時点の画面(13.46倍、$3.93T、FY27E $9.32)は再取得できず。ただし 20.59倍と $3.93T は再計算で再現でき、Yahoo の EPS Trend「30 Days Ago」は FY27 9.31、FY28 15.91 | 確認(二次のみ) | https://stockanalysis.com/stocks/nvda/statistics/ / https://stockanalysis.com/stocks/nvda/forecast/ / https://finance.yahoo.com/quote/NVDA/analysis/ (いずれも 2026-12-06 取得) |
| N6 | NVLink Fusion は他社のカスタム AI チップを NVIDIA のインターコネクトとラック基盤に組み込める。2025-05-18 発表。AWS が Trainium4 で採用 | リリース(May 18, 2025、COMPUTEX)「NVIDIA Unveils NVLink Fusion for Industry to Build Semi-Custom AI Infrastructure With NVIDIA Partner Ecosystem」。パートナーは MediaTek、Marvell、Alchip、Astera Labs、Synopsys、Cadence、Fujitsu、Qualcomm。設計サービスは「available now」。AWS・Broadcom の記載なし。開発者ブログ(May 18, 2025、「Updated on Dec. 8 with customer adoption information」): 「Amazon Web Services (AWS) is adopting NVIDIA NVLink Fusion」(Trainium4、Graviton、EFA、Nitro、MGX)。Tom's Hardware(2026-04-02): Marvell へ $2B、「Every NVLink Fusion platform must include at least one Nvidia product, whether a CPU, GPU, or switch」、Broadcom は不参加 | 確認 | https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem (2025-05-18) / https://developer.nvidia.com/blog/integrating-semi-custom-compute-into-rack-scale-architecture-with-nvidia-nvlink-fusion |
| N7 | torch.compile は Triton 経由で NVIDIA・AMD 両 GPU 向けコードを生成 | Triton README: 「NVIDIA GPUs (Compute Capability 8.0+)」「AMD GPUs (ROCm 6.2+)」「Under development: CPUs」、対応プラットフォーム Linux。PyTorch ブログ(Last updated 2024-11-14): torch.compile は「underpinned by TorchInductor with support for AMD Instinct and Radeon GPUs through OpenAI Triton deep learning compiler」、「We have written a new backend which interfaces Triton's custom MLIR dialects with our ROCm compiler stack」、MI250 で「up to 1.54X on 44 out of the 45 models」(AMD 社内試験 3/10/2023)。AMD ROCm ブログ(July 11, 2024): 「For NVIDIA and AMD GPUs, it employs OpenAI Triton as a fundamental component」、MI210、ResNet-152 3.5倍超、ViT 2.3倍超、Llama 2 7B 最大 2.6倍、コンパイル約 821 秒 | 確認 | https://github.com/triton-lang/triton (2026-12-06 閲覧) / https://pytorch.org/blog/experience-power-pytorch-2.0/ / https://rocm.blogs.amd.com/artificial-intelligence/torch_compile/README.html (2024-07-11) |
| N8 | Hyperscale $60.1B / DC $107.6B。供給コミットメント $390B、将来コミットメント計 $518B(ネオクラウド契約 $32B を列挙)、保証 $118.0B。供給コミットメントの年度別は FY27 残り $92B、FY28 $87B、FY29 $88B(CNBC)。Q3 の顧客集中の一次出所は未特定 | CFO commentary: Hyperscale $60.1B(+23% / +71%)、AI Clouds, Industrial, & Enterprise $47.5B(+18% / +195%)。コミットメント表は Supply and capacity 390、Cloud service agreements 28、Data center leases not commenced 74、Equity investments 20、Capital expenditures 6、Total 518。年度別の Supply and capacity は 69 / 203 / 92 / 10 / 8 / 8。Neocloud agreements 32 は別表「Future additional commitments」で $518B の外、「Our commitments take effect only if the neoclouds secure financing…」。保証は 3.5 + 105.0 + 9.5 = $118.0B、支払い実績なし。Ex.99.3: 「three direct customers represented 14%, 11%, and 11% of total revenue」(Q3)、「four direct customers represented 13%, 12%, 12%, and 11%」(9か月)、売掛金「18% and 17%」 | 修正が必要(訂正 1・2・4・8・9) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm / https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/supplementalfinancialinfor.htm (2026-11-17) |
| N9 | 11/05 -9.3%(会社発表なし)、11/20 -14.0%(SEC 報道)、11/23 +31.5%(復職)、12/04 -7.8%(NT 10-Q: 提出遅延・重要な欠陥、公聴会、OpenAI 報道)。時間外 $133.62。延長期限は 12/9 前後 | 騰落率は price_data.md から再計算して一致。EDGAR: 8-K は 9/3 の次が 11/12。CNBC 11/20: SEC は「exploring potential accounting issues at Nvidia」、「tumbled 14%」、7週連続安は「the longest such stretch since 2008」、-46%、約 $2.6T 減、$3T で4位。NT 10-Q の受理は「2026-12-04 16:45:13」で通常取引の終了後。Stocks Down Under: 下落は期限未達の見通しの報道(Reuters が Semafor を引用)と OpenAI 報道が材料で、理由は「remained unknown」。12b-25 の延長は四半期報告で5暦日、当初期限 12/4 → 12/9(水) | 修正が必要(訂正 3) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/0001045810-26-000095-index.htm (2026-12-04) / https://www.cnbc.com/2026/11/20/nvidias-7-week-losing-streak-is-longest-since-2008-financial-crisis.html (2026-11-20) |

### 3つのガバナンス書類の文言(優先課題 1)

| 書類 | 理由の記載 | 独立委員会 | 重要な欠陥 | 過去の内部統制の結論 | 過去の財務諸表 |
|---|---|---|---|---|---|
| 8-K(Date of Report 2026-11-11、受理 11/12 08:52:41)と Ex.99.1 | なし。意見相違・報酬・顧問等の役割も記載なし | 言及なし | 言及なし | 言及なし | 言及なし |
| 8-K(Date of Report 2026-11-22、受理 11/23 08:57:54)と Ex.99.1 | 8-K 本文は復職の理由を記載せず。Ex.99.1 は Huang 氏の「candor and ability to lead NVIDIA」に納得、米政府高官の意見を得て「poses no national security risk」 | 「the committee's investigation will proceed to conclusion」。独立取締役のみの National Security and Export Control Committee を新設、Chief Compliance Officer を探索 | 言及なし | 言及なし | 言及なし |
| Form 12b-25(NT 10-Q、受理 12/04 16:45:13、署名 Colette M. Kress) | 調査は 2026-11-8 に開始、「ongoing」。対象は Huang 氏と Megaspeed International Pte. Ltd. 元幹部の関係、Huang 氏と従業員の関係、Ajay K. Puri 氏と Super Micro Computer, Inc. の元営業責任者の関係、輸出管理規則違反 | 独立取締役が外部弁護士の支援で調査 | 「NVIDIA identified material weaknesses」(件数の明記なし)。統制環境(「senior management failed to set an appropriate tone at the top」、関係の未報告)と情報伝達(Speak Up Hotline の「outcomes of prior reports … were not escalated」)。「the potential identification of additional control deficiencies or material weaknesses in the future」 | 2026-12-3 に、FY2026 10-K の ICFR 有効性に関する経営者の結論と PricewaterhouseCoopers LLP の報告、10-K Item 9A と Q1・Q2 10-Q Item 4 の開示統制の結論は「should no longer be relied upon」と判断 | 「did not result in a misstatement of NVIDIA's previously issued historical consolidated financial statements」。将来の重要な虚偽表示の可能性には注意喚起 |

NT 10-Q のその他の記載: 10-Q は「intends to file its Form 10-Q within the extension period」(日付の明記なし)。「re-evaluating certain shipments of controlled products in Taiwan」。「re-evaluating and reviewing its disclosures following recent hearings before U.S. Congressional committees」。Part IV は業績の大きな変化を見込むとし、数値は示さず 11/17 の 8-K の Ex.99.1〜99.3 を参照。SEC の調査、司法省、召喚状、BIS、Nasdaq 上場基準、10-K/A への言及はない。

## 2. 必要な訂正(根拠つき)

1. **供給コミットメントの年度別内訳(N8)**。メモは CNBC を引いて「FY27 残り $92B、FY28 $87B、FY29 $88B」とする。CNBC の記事には確かにそう書かれているが、一次資料(CFO commentary の表、2026-10-25 時点)は FY27 残り $69B、FY28 $203B、FY29 $92B、FY30 $10B、FY31 $8B、FY32 以降 $8B、計 $390B。行と列の合計がすべて合う(列計 82 / 222 / 103 / 22 / 16 / 73 = 518)。訂正文: 「供給コミットメント $390B の年度別は FY27 残り $69B、FY28 $203B、FY29 $92B(CFO commentary)。CNBC の $92B / $87B / $88B は一次資料と一致しない」。確度: 高(2回読み、合計検算済み)。
2. **$518B の内訳(N8)**。メモは「クラウド・リース $102B、ネオクラウド契約 $32B、株式投資 $20B、設備投資 $6B。将来コミットメント合計 $518B」と並べるが、$390B + $102B + $32B + $20B + $6B = $550B で合わない。一次資料ではネオクラウド契約 $32B は別表「Future additional commitments」(FY28 6、FY29 7、FY30 6、FY31 5、FY32 以降 8)で、ネオクラウドが資金調達できた場合などにのみ発効する条件付き。$518B = 390 + 28 + 74 + 20 + 6。訂正文: 「将来コミットメント $518B に加え、条件付きのネオクラウド契約 $32B と保証 $118.0B が別にある」。確度: 高。
3. **12/04 の下落と NT 10-Q の時間関係(N9、N3 の事後変化欄にも波及)**。EDGAR の受理時刻は 2026-12-04 16:45:13 で、通常取引の終了(16:00)より後(ページに時間帯の表示はないが、EDGAR の表示は米東部時間が通例)。したがって終値 -7.8% は「重要な欠陥」の開示への反応ではなく、期限未達の見通しを伝えた報道(Reuters が Semafor を引用)、OpenAI の売上報道、12/3 の公聴会が材料。NT 10-Q の内容への反応は時間外の $133.62(-3.74%)。訂正文: 「12/04 の通常取引 -7.8% は 10-Q 期限未達の観測報道などが材料。重要な欠陥と過去の ICFR 結論の撤回は引け後(16:45 受理)の NT 10-Q で初めて開示され、時間外でさらに -3.7%」。確度: 中〜高(時刻は2回確認。時間帯は通例に基づく)。
4. **Q3 の顧客集中と地域別売上は一次資料にある(N4・N8 の Gaps)**。メモは「10-Q 未提出のため正式開示は確認できない」「CNBC の数値の一次出所は未特定」とするが、11/17 の 8-K の Ex.99.3(Supplemental Financial Information)に記載がある。Q3: 直接顧客3社が売上の 14%、11%、11%。9か月累計: 4社が 13%、12%、12%、11%。売掛金: 2社が 18% と 17%。地域別(直接顧客の本社所在地ベース、$M): United States 72,899(62.9%)、Taiwan 30,295、China (including Hong Kong) 11,050、Other 1,600、計 115,844。メモの「直近3四半期、直接顧客4社がそれぞれ 11〜13%」は「9か月累計で4社が 11〜13%」が正確。確度: 高(2回読み)。
5. **「重要な欠陥2件」(N3)**。NT 10-Q は「material weaknesses」と複数形で書くが件数は明記していない。「2件」はメモ側の数え方(統制環境、情報伝達)。訂正文: 「統制環境と情報伝達に関する重要な欠陥(複数、件数の明記なし)。調査は継続中で、追加の欠陥が特定される可能性にも言及」。確度: 高。影響: 小。
6. **下院の非公開聴取の時間(N3 と N9 で不一致)**。N3 は「約11時間」(Wikipedia)、N9 は「約12時間」(GuruFocus「nearly 12 hours」、CBS の見出しも「12-hour」)。どちらかに統一し「約11〜12時間(報道により差)」とするのが安全。影響: 小。
7. **NYT 報道の日付(N3 の二次資料)**。メモは「11/8: … NYT は米当局が Alice Huang 氏を調査中 … と報道」とするが、CBS(11/9 更新)は NYT のこの報道を「last month」(10月)とする。11/8 は Huang 氏の従業員向けメッセージと取締役会声明の日。影響: 小。
8. **TrendForce とされる推計(N8)**。出典の Tom's Hardware 記事(2026-05-21)で確認できたのは ASIC 27.8%(2026年)、カスタム ASIC +44.6%、汎用 GPU +16.1% のみ。2025年の 20.9%、GPU の 75.9% → 69.7% は同記事にない。27.8% も TrendForce への帰属が明確でない(リンクは +44.6% の箇所)。Counterpoint の「2028年に 1,500 万個超」「2027年に 2024年比3倍」「Broadcom 60%」は原ページで確認。
9. **「現金・有価証券 $53.5B」(N8)**。CFO commentary の定義は「cash, cash equivalents, and marketable debt securities」。貸借対照表には別に marketable equity securities $44,219M があり、3科目の合計は $97,731M(Ex.99.3。stockanalysis の「$97.73 billion in cash」はこの合計)。
10. **軽微な点**。CNBC 11/20 は「roughly 8.4 times forward earnings」を FactSet に帰属させていない。11/23 の「全会一致」は 8-K 本文ではなく Ex.99.1 の記載。11/23 の時価総額増について「報道は $952B」とあるが、出典を確認できなかった(試算 $954B は再現)。

## 3. 派生数値の再計算

Python で再計算(スクリプトは作業用ディレクトリ、プロジェクト外)。1% 超の差は下表で明示。

| 項目 | 再計算 | メモ | 判定 |
|---|---:|---:|---|
| DC 比率 Q2(89.0 / 96.221) | 92.50% | 92.5% | 一致 |
| Q3 ガイダンス上限(108 × 1.02) | $110.16B | $110.2B | 一致 |
| 上限超過額(115.844 − 110.16) | $5.68B | 約$5.6B | 丸めの差(+1.5%)。「約 $5.7B」が正確 |
| DC 比率 Q3(107.6 / 115.8) | 92.92% | 92.9% | 一致 |
| Q4 ガイダンス前年比(130 / 68.127) | +90.8% | +91% | 一致 |
| 13週換算(130 × 13/14) | $120.71B、+77.2% | $120.7B、+77% | 一致 |
| 11/17 → 11/20 | -19.25% | -19.3% | 一致 |
| 11/13 → 12/04 | -14.76% | -14.8% | 一致 |
| GAAP TTM EPS(Q2 まで / Q3 まで) | 7.91 / 9.31 | 7.91 / 9.31 | 一致 |
| non-GAAP TTM EPS | 6.95 / 8.36 | 6.95 / 8.36 | 一致 |
| PER 各種(20.59、14.91、23.4、16.6、17.47、16.86、14.37、9.80、8.36) | 20.59、14.91、23.43、16.60、17.47、16.86、14.37、9.80、8.36 | 同左 | 一致 |
| 逆算 EPS(162.85 / 13.46、138.81 / 9.59、155.46 / 10.84) | 12.10、14.47、14.34 | 同左 | 一致 |
| FactSet ベース 11/13 | 11.36倍 | 約11.4倍 | 一致 |
| 時価総額(× 24.15B) | $3.933T、$3.352T | $3.93T、$3.35T | 一致 |
| 20.59 / 13.46 − 1 | +53.0% | +53% | 一致 |
| non-GAAP 基準(23.43 / 13.46 − 1) | +74.1% | 約+74% | 一致 |
| 逆算 NTM EPS の変化(14.47 / 12.10) | +19.6% | +20% | 丸め |
| Hyperscale / DC、/ 全社 | 55.9%、51.9% | 同左 | 一致 |
| ネットワーキング 21 / 107.6 | 19.5% | 約2割 | 丸め |
| 保証(105 + 9.5 + 3.5) | $118.0B | $118.0B | 一致 |
| コミットメント表(390 + 28 + 74 + 20 + 6) | $518B | $518B | 一致 |
| メモの列挙どおりの合計(390 + 102 + 32 + 20 + 6) | $550B | $518B | **不一致(+6.2%)。訂正 2** |
| Q2 コミットメント(279 + 29 + 25 + 25 + 8) | $366B | $366B | 一致 |
| TTM 売上 | $361.8B | 約$362B | 一致 |
| 日次騰落(11/05、11/12、11/17、11/20、11/23、11/24、12/04) | -9.26、-4.34、-0.44、-14.01、+31.48、-5.86、-7.81% | -9.3、-4.3、-0.4、-14.0、+31.5、-5.9、-7.8% | 一致(丸め) |
| 11/23 の時価総額増(39.52 × 24.15B) | $954B | $954B | 一致 |
| 復職後の上昇分の喪失割合 | 66.4% | 約3分の2 | 一致 |
| Huang 氏の持株合計、比率 | 811.5M、3.37% | 811.5M、約3.4% | 一致 |
| 10-Q 期限(10/25 + 40日)、延長(+5暦日) | 12/4(金)、12/9(水) | 12/9 前後 | 一致 |
| 米国本社顧客の比率 Q3(72,899 / 115,844) | 62.9% | (記載なし) | 新規 |

補足(11/13 時点の FY28 ベース): メモの表は 12/4 時点の FY28E $16.61 を 11/13 の株価に当てて 9.80倍とする。Yahoo の「30 Days Ago」の FY28 $15.91 を使うと 162.85 / 15.91 = 10.24倍、FY27 $9.31 では 17.49倍。「FY27 約17倍、FY28 約10倍」という結論は変わらない。

## 4. 解消できた未確認事項

- **3つのガバナンス書類の文言**: 上表のとおり一次資料で確認。
- **Q3 の 10-Q**: EDGAR の提出一覧(2026-12-06 取得)で最新は 12/4 の NT 10-Q。Q3 の 10-Q、10-Q/A、10-K/A、8-K/A、Item 4.02 の 8-K はない。未提出。
- **SEC・司法省の調査の会社による確認**: 会社の提出書類で確認できるのは、11/23 の Ex.99.1 の「ongoing government investigations and inquiries」(機関名なし)と、Q2 10-Q の一般的な記載「regulatory and government inquiries and investigations」まで。SEC の調査と司法省の召喚状は報道のみ(WSJ 11/17、Reuters・NYT 11/20、NBC 12/1)。CFO Dive(12/1)によれば Kress 氏は SEC の調査へのコメントを避け、当局の求めには協力すると述べた。SEC は「調査の有無にコメントしない」。
- **11/8 の会社発表**: 取締役会声明(November 8, 2026)を確認。「in light of recent reporting that founder and CEO Jensen Huang has been the target of a foreign intelligence effort」、「A committee of independent directors, assisted by outside independent counsel, will oversee the investigation」、「no reason to believe that either national security or NVIDIA secrets were compromised」、「The Board has confidence in Jensen and his leadership team」。8-K の提出はない。NT 10-Q も調査開始日を 11/8 とする。
- **Q3 の決算数値**: Ex.99.1 と 99.2 で売上、DC、粗利率、Q4 ガイダンス、$390B、$518B、$118.0B をすべて確認。
- **顧客集中**: Q3 分は Ex.99.3 で確認(訂正 4)。直近の提出済み 10-Q(Q2)では売掛金の集中(5社: 22%、14%、13%、11%、10%。2026-01-25 は3社: 25%、18%、13%)を確認。Q2 時点の保証は $108.5B($105B + $3.5B)。
- **コンセンサス EPS(2系統)**: (a) stockanalysis / Yahoo Finance(S&P Global 系、数値は同一): FY2027 $9.66(52〜53名)、FY2028 $16.61(55名、低 12.27 / 高 18.78)。(b) Nasdaq.com のアナリスト API: FY2027(Jan 2027)$9.60(19件、高 9.88 / 低 9.12)、FY2028(Jan 2028)$16.31(18件、高 17.3 / 低 12.27)。12/04 終値では FY27 14.4〜14.5倍、FY28 8.4〜8.5倍。
- **11/13 前後の FY28 コンセンサス**: Yahoo の EPS Trend で「30 Days Ago」FY27 9.31、FY28 15.91、「60 Days Ago」FY28 15.68。前任メモの「約 $15.5–15.7」と FY27 $9.32 にほぼ整合。
- **stockanalysis の Forward PE の定義(推定)**: 今後4四半期の予想 EPS の合計(Jan 2027 2.88 + Apr 2027 3.32 + Jul 2027 3.82 + Oct 2027 4.39 = 14.41)で 138.81 を割ると 9.63倍で、表示の 9.59倍(逆算 14.47)に近い。NTM の四半期合計とみられる(サイトに定義の明記はなく、推定)。

## 5. なお不明な点

- 辞任の正式な理由は SEC 提出書類に記載がない(議長の口頭説明と報道のみ)。
- SEC の調査の範囲と正式・非公式の別、司法省の召喚状の内容は会社資料で確認できない。Wikipedia(三次)はカリフォルニア州司法長官の調査召喚状(11/19)にも触れるが、原報道は未読。
- 独立委員会の調査の完了時期、10-Q の実際の提出日、追加の重要な欠陥の有無。
- 12/04 引け後の NT 10-Q を材料とする報道は検索で見つからなかった(検索2回。上位は 11月中旬〜12/4 日中の記事)。12/5〜12/6 の会社の追加発表も見当たらない。
- Q2 10-Q の「売上の10%以上を占める顧客」の記載と地域別売上(WebFetch の取得範囲が約 8.6 万字で切れ、Note 13 の途中まで。オフセットを変えて3回試行)。
- 2026-11-14 時点の stockanalysis の画面(Forward PE 13.46倍)。
- Huang 氏の Form 4(11月以降)、失効したとされる未確定株式報酬 約$108M の扱い。
- 12/3 上院公聴会の証言内容、Reuters の原記事(H200、SEC)、Wikipedia の残り約 7.6 万字。
- TrendForce の 2025年シェア(20.9%、75.9%)と GPU 69.7% の原資料。
- EDGAR の受理時刻の時間帯は該当ページに明記がない。
