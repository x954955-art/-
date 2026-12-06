# NVIDIA に関する主張の独立検証(主張日 2026-11-14 → 確認日 2026-12-06)

- 調査日: 2026-12-06(日)。直近の米国市場終値は 2026-12-04(金)。株価はすべて「Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md」による。
- 「開いた」= 本調査で当該ページを直接開いて内容を確認。「検索結果のみ」= 検索結果の要約・スニペットでのみ確認(本文未読)。「前任メモのみ」= 2026-11-14 の前任調査者メモの記載で、今回は再取得できなかったもの。
- 最重要の事後変化: (1) Huang 氏は 2026-11-22 付で CEO に復職(8-K、11/23 提出)。(2) 2026-12-04 に NT 10-Q を提出し、Q3 の 10-Q 提出を延期、内部統制の「重要な欠陥」を開示。(3) Q3 FY27 決算(11/17)は売上 $115.8B、Q4 ガイダンス $130.0B、粗利率ガイダンスは 71–72% に低下。(4) 株価は 11/13 $162.85 → 12/04 $138.81(-14.8%)。

| ID | PDFの主張 | 判定(11/13時点) | 確認できた事実 | その後の変化(〜12/6) | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|---|
| N1 | FY2027 Q2(2026年5–7月)売上 $96.2B、前年比+106%、Data Center $89.0B(約92.5%) | 正確 | 売上 $96,221M(+106% YoY、+18% QoQ)、Data Center $89.0B(+117% YoY、+18% QoQ)= 売上の 92.5%。Q3 ガイダンス: 売上 $108.0B ±2%、粗利率 74.0% ±50bp、中国向け DC compute はゼロ前提(開いた) | Q3 FY27 実績は売上 $115.8B(+103% YoY、+20% QoQ)、DC $107.6B(+110% YoY)でガイダンス上限超え。Q4 ガイダンス $130.0B ±3%(14週の四半期) | https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027 | 2026-08-26 | 一次 |
| N2 | 2026年5–7月の粗利率 75.0% | 正確 | Q2 FY27: GAAP 75.0% / non-GAAP 75.0%。6四半期推移(GAAP / non-GAAP): Q2 FY26 72.4/72.5 → Q3 FY26 73.4/73.5 → Q4 FY26 75.0/75.1 → Q1 FY27 74.9/75.0 → Q2 FY27 75.0/75.0 → Q3 FY27 74.8/74.9(開いた) | Q3 FY27 は 74.8% / 74.9% に小幅低下(Rubin 立ち上げ)。Q4 ガイダンスは GAAP・non-GAAP とも 71.0–72.0% と約3pt 低下 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm | 2026-11-17 | 一次 |
| N3 | 2026-11-11 に創業者 Jensen Huang が CEO を辞任、CFO Colette Kress が暫定CEO | 正確(ただし 11/22 に復職) | 8-K(Date of report 2026-11-11、提出 2026-11-12、Item 5.02/9.01、accession 0001045810-26-000082)と Ex.99.1 を開いて再確認: 取締役会が Huang 氏の President・CEO・取締役の辞任を受理(即時発効)。Kress 氏(59歳)が interim CEO、CFO 兼任。Harvey C. Jones 氏(73歳)が初の Chair。理由・意見相違・退職条件の記載なし。社内外から後任を探索 | 2026-11-22 付で取締役会が Huang 氏を President・CEO・取締役に復職(8-K 提出 2026-11-23、全会一致)。Kress 氏は CFO 継続、Jones 氏は Chair 継続。恒久的後任は指名されず。独立委員会の調査は継続中。12/4 の NT 10-Q で内部統制の重要な欠陥を開示 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm | 2026-11-12 | 一次 |
| N4 | 次回決算は 2026-11-17(米国時間) | 正確 | 11/12 のプレスリリースが「Q3 FY27 決算は 11/17(火)約1:20 p.m. PT、電話会議 2 p.m. PT、予定どおり」と明記。8-K Item 2.02 は 2026-11-17 提出(開いた) | Q3 FY27: 売上 $115.8B、DC $107.6B、粗利率 GAAP 74.8% / non-GAAP 74.9%、EPS GAAP $2.70 / non-GAAP $2.68。Q4: 売上 $130.0B ±3%、粗利率 71.0–72.0%、中国 DC compute ゼロ前提。FY28 成長見通しを約75%に引き上げ(電話会議、二次) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm | 2026-11-17 | 一次 |
| N5 | 2026-11-13 終値 $162.85、予想PER 13.5倍 | 概ね正確(定義・提供元に依存) | 終値 $162.85 は一致(price_data.md)。13.46倍は stockanalysis.com の Forward PE(NTM相当、11/14 時点、前任メモのみ)と一致。ただし FY27(2027年1月期)EPS ベースでは約17倍、FY28 ベースでは約10倍、FactSet ベース(CNBC 経由の逆算)では約11.4倍。実績PER 20.59倍(GAAP TTM EPS $7.91)、時価総額 約$3.93T、株数 約24.15B | 12/04 終値 $138.81: 実績PER 14.91倍(TTM EPS $9.31)、Forward PE 9.59倍、FY27E $9.66 → 14.4倍、FY28E $16.61 → 8.4倍、時価総額 $3.35T(stockanalysis.com、12/5 更新、開いた) | https://stockanalysis.com/stocks/nvda/statistics/ | 2026-12-05 更新(2026-12-06 取得) | 二次 |
| N6 | NVLink Fusion は他社のカスタムAIチップが NVIDIA の高速インターコネクトとデータセンター基盤を使えるようにする | 正確 | 2025-05-18(Computex)発表。他社のカスタム XPU/CPU を NVLink と NVIDIA のラックスケール基盤(MGX、Spectrum-X 等)に組み込むための IP・シリコン。当初パートナー: MediaTek、Marvell、Alchip、Astera Labs、Synopsys、Cadence、Fujitsu、Qualcomm。AWS が Trainium4 で採用(開いた) | 主張日以降の新規採用の一次情報は見当たらず。2026年中の拡大(SiFive、Marvell への $2B 出資、NVHBM と Annapurna Labs)は検索結果のみ | https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem | 2025-05-18 | 一次 |
| N7 | PyTorch の torch.compile は Triton 経由で NVIDIA と AMD の両 GPU 向けコードを生成する | 概ね正確 | torch.compile の既定バックエンド TorchInductor が Triton カーネルを生成。Triton README の対応ハード: 「NVIDIA GPUs (Compute Capability 8.0+)」「AMD GPUs (ROCm 6.2+)」「Under development: CPUs」。AMD が Triton の ROCm バックエンドを実装(PyTorch 2.0 以降)。ここでの Triton は OpenAI 由来のカーネル言語で、NVIDIA Triton Inference Server とは別物(開いた) | なし(主張日以降の変更は確認していない) | https://github.com/triton-lang/triton | 2026-12-06 閲覧(README、日付表示なし) | 一次 |
| N8 | (分析材料)CUDA の堀の持続性に関する証拠 | 分析材料 | Hyperscale が DC 売上の約56%($60.1B / $107.6B、Q3 FY27)。供給コミットメント $390B、将来コミットメント計 $518B、保証 $118.0B。ネットワーキング売上 Q3 は $21B 超(二次)。ASIC シェア推計は検索結果のみ(GPU 約70% / ASIC 約28%、2026年、TrendForce とされる値) | Q3 の 10-Q は未提出(NT 10-Q)。Q4 粗利率ガイダンス低下、中国向け Hopper 出荷停止、投資・保証の「厳格な再評価」を表明 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm | 2026-11-17 | 一次 |
| N9 | (主張日以降)株価急変日の NVIDIA 固有要因 | 分析材料 | 11/05 -9.3%: 会社発表・提出書類なし(市場全体の AI 売り+H200 滞留報道)。11/20 -14.0%: SEC が会計を調査との Reuters 報道+CEO 不在懸念。11/23 +31.5%: Huang 氏復職の発表。12/04 -7.8%: NT 10-Q(10-Q 提出遅延・重要な欠陥)+議会公聴会+OpenAI 売上報道 | 12/04 時間外 $133.62(-3.74%)。10-Q の延長期限は 12/9 前後(規則上の計算、提出書類に日付の明記なし) | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm | 2026-12-04 | 一次 |

## N1: FY2027 Q2 の売上・Data Center 売上と次四半期ガイダンス

### Takeaway
主張の数値はすべて正確。Q2 FY27 売上 $96.2B(+106% YoY)、Data Center $89.0B(売上の 92.5%)。その後の Q3 は $115.8B で、Q2 時点のガイダンス($108.0B ±2%)を大きく上回った。

### Cited Findings
- Q2 FY27(2026-07-26 終了)売上 $96,221M、前四半期比 +18%、前年同期比 +106%。Data Center 売上 $89.0B、+18% QoQ、+117% YoY(開いた、2026-08-26 付) — [NVIDIA Q2 FY2027 press release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027)
- Q3 FY27 ガイダンス(2026-08-26 時点): 売上 $108.0B ±2%、粗利率 GAAP・non-GAAP とも 74.0% ±50bp、営業費用 GAAP 約 $9.2B / non-GAAP 約 $9.0B、中国向け Data Center compute 売上は見込まず — [NVIDIA Q2 FY2027 press release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027)
- Q2 FY27 の希薄化後 EPS は GAAP $2.46 / non-GAAP $2.22 — [NVIDIA Q2 FY2027 press release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027)
- Q3 FY27 の CFO commentary でも前四半期比較欄に Q2 売上 $96.2B、Data Center $89.0B と記載(開いた、2026-11-17 付) — [Q3 FY27 CFO commentary (8-K Ex.99.2)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)
- Q2 の 10-Q(2026-08-26 提出、期末 2026-07-26)のセグメント注記: Compute & Networking $88,299M、Graphics $7,922M、合計 $96,221M — [Form 10-Q Q2 FY27](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm)

### Inferences
- $89.0B ÷ $96.221B = 92.5%。主張の「約92.5%」は計算上も一致。
- Q3 実績 $115.8B はガイダンス上限($110.2B)を約 $5.6B 上回る。

### Gaps
- なし(主張部分は一次資料で確認済み)。

## N2: 粗利率(GAAP / non-GAAP)と直近6四半期の推移

### Takeaway
Q2 FY27 の粗利率は GAAP・non-GAAP とも 75.0% で主張は正確。直近6四半期は 72%台 → 75% 前後で横ばいだったが、Q4 FY27 ガイダンスは 71–72% と明確に低下する。

### Cited Findings
- Q2 FY27: GAAP 75.0% / non-GAAP 75.0%。Q1 FY27: 74.9% / 75.0%。Q2 FY26: 72.4% / 72.5% — [NVIDIA Q2 FY2027 press release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027)
- Q4 FY26: GAAP 75.0% / non-GAAP 75.1%。Q1 FY26: 60.5% / 60.8%(H20 関連費用の影響期)(開いた) — [NVIDIA Q1 FY2027 press release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2027)
- Q3 FY27: GAAP 74.8% / non-GAAP 74.9%。Q3 FY26: 73.4% / 73.5% — [Q3 FY27 press release (8-K Ex.99.1)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)
- Q3 の前四半期比の小幅低下は「Rubin の初期立ち上げ」、前年比改善は「Blackwell Ultra のミックス改善」と説明。9か月累計は GAAP 74.9% / non-GAAP 75.0%(前年同期 69.3% / 69.4%) — [Q3 FY27 CFO commentary](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)
- Q4 FY27 ガイダンス: GAAP・non-GAAP 粗利率とも 71.0%〜72.0% — [Q3 FY27 press release (8-K Ex.99.1)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)
- Q1 FY27 から non-GAAP 指標は株式報酬費用を除外しなくなり、過去分も遡及修正(「no longer exclude stock-based compensation expense」) — [NVIDIA Q2 FY2027 press release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027)
- 電話会議で経営陣は Q4 の 71–72% を「底」とし、FY28 は 72–73% を見込むと発言(第三者作成の書き起こし、二次) — [Singju Post transcript](https://singjupost.com/nvidia-q3-fy27-earnings-call-transcript/)

### Inferences
- 6四半期の推移(GAAP): 72.4 → 73.4 → 75.0 → 74.9 → 75.0 → 74.8%。主張日(11/13)時点で「75.0%」は最新の確定値だった。
- Q4 ガイダンス中央値 71.5% は Q3 比で約 3.3pt の低下。CFO commentary が供給コミットメント増加の主因を「複数年のメモリ調達」としている点と合わせると、メモリ・システムコスト上昇と Rubin ミックスが要因とみられる(要因の内訳は会社資料に定量記載なし)。

### Gaps
- Q4 粗利率低下の要因別内訳(メモリ価格、Rubin 立ち上げ、製品構成)は一次資料に定量記載がない。

## N3: CEO 辞任(最重要項目、独立に再検証)

### Takeaway
主張は 11/13 時点で正確: 8-K(Item 5.02)は「取締役会が 2026-11-11 に Huang 氏の President・CEO・取締役の辞任を受理、即時発効、Kress 氏が interim CEO」と記載する。ただし状況は一変しており、取締役会は 2026-11-22 付で Huang 氏を全会一致で復職させた(8-K 2026-11-23 提出)。独立委員会の調査、SEC・司法省・議会の調査、内部統制の重要な欠陥は未解決のまま残っている。

### Cited Findings
一次資料(SEC 提出書類・会社発表)
- 2026-11-08 取締役会声明: 「創業者兼CEO Jensen Huang が外国情報機関の工作の標的だったとの最近の報道」を受け独立調査を開始。独立取締役の委員会が外部の独立弁護士の支援を受けて監督。「国家安全保障や NVIDIA の機密が侵害されたと考える理由はない」。Huang 氏は調査を全面支持。取締役会は「Jensen と経営陣を信任」と表明(開いた) — [Statement from NVIDIA Board of Directors](https://investor.nvidia.com/news/press-release-details/2026/Statement-from-NVIDIA-Board-of-Directors/default.aspx)
- 8-K(Date of report 2026-11-11、提出 2026-11-12 08:52 受理、Item 5.02 / 9.01、accession 0001045810-26-000082): 取締役会が Jen-Hsun Huang 氏の President・CEO・取締役の辞任を受理、即時発効。辞任理由の記載なし、意見相違に関する記述なし。EVP 兼 CFO の Colette M. Kress 氏(59歳、2013年から CFO)を、取締役会が新 CEO を探す間の interim CEO に任命(CFO 兼任)。Harvey C. Jones 氏(73歳、1993年から取締役)を 11/11 付で Chair に任命。報酬・移行・退職条件の開示なし(開いた) — [Form 8-K 2026-11-11](https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm)
- Ex.99.1 プレスリリース「NVIDIA Announces CEO Transition」(2026-11-12 付): Huang 氏は即時辞任、理由の記載なし。Kress 氏は恒久的後任の指名まで CFO を兼ねて暫定 CEO。取締役会は社内外の候補から恒久的 CEO を探索(サーチ会社名・期限の記載なし)。Jones 氏が「初の」取締役会議長。Huang 氏の顧問等の継続的役割、健康、調査、意見相違への言及なし。Q3 決算は予定どおり 11/17(開いた) — [8-K Ex.99.1 (2026-11-12)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm)
- 8-K(Date of report 2026-11-22、提出 2026-11-23 08:57 受理、Item 5.02 / 9.01、accession 0001045810-26-000090): 取締役会が 2026-11-22 に Huang 氏を President・CEO・取締役に「reinstated」、即時発効。報酬条件の記載なし。Kress 氏は EVP 兼 CFO を継続(開いた) — [Form 8-K 2026-11-22](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm)
- Ex.99.1「NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director」(2026-11-23 付): 取締役会は Huang 氏との一連の協議の後、全会一致で復職を決議。同氏の「candor and ability to lead NVIDIA」に納得したと説明。米国政府高官レベルから意見を得て、復職は国家安全保障上のリスクにならないと結論。Jones 氏は Chair を継続。独立取締役のみの委員会による調査は「完了まで継続」。独立取締役のみの National Security and Export Control Committee を設置、新たな Chief Compliance Officer を探索。政府の調査・照会に協力を継続(開いた) — [8-K Ex.99.1 (2026-11-23)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm)
- NT 10-Q(Form 12b-25、2026-12-04 提出): 調査対象は (a) Huang 氏と Megaspeed International Pte. Ltd. の元幹部との関係が米国法・会社方針(Code of Conduct、Conflict of Interest Policy)に違反したか、(b) Huang 氏と NVIDIA 従業員との関係、(c) Ajay K. Puri 氏(元 EVP, Worldwide Field Operations)と Super Micro Computer の元営業責任者との関係、(d) 輸出管理規則違反の有無。内部統制の重要な欠陥2件: 統制環境(上級経営陣が「appropriate tone at the top」を設定せず、関係の自己申告を怠った)と情報伝達(関係に関する情報が財務報告担当・Disclosure Committee に適時伝わらず、Speak Up Hotline の通報の上申統制が不十分)。これらは過去の連結財務諸表の虚偽表示にはつながっていないが、FY2026 10-K の ICFR 有効性評価(経営者および PwC の報告)と FY27 Q1・Q2 10-Q の開示統制の結論は「依拠すべきでない」。台湾での規制対象製品の出荷の輸出管理順守と議会公聴会後の開示内容を再評価中。10-Q は延長期間内に提出する意向(開いた) — [Form NT 10-Q (2026-12-04)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)
- EDGAR の提出一覧(2026-08 以降): 8-K は 2026-11-12、11-17、11-23 の3件、NT 10-Q が 12-04。Q3 の 10-Q は 12/6 時点で未提出(開いた) — [SEC EDGAR filing index](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=1045810&type=&dateb=&owner=exclude&count=40)
- Q3 決算リリース(11/17)の将来見通し注記は「CEO 探索」と「独立取締役委員会による調査」に言及。Kress 氏を「interim CEO and CFO」として引用 — [Q3 FY27 press release](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)

二次資料(報道。以下は「報じられた」内容であり、会社は辞任理由を提出書類で確認していない)
- 11/8: Huang 氏が従業員向けメッセージで不倫を認め謝罪。NYT は米当局が Megaspeed 元幹部 Alice Huang 氏を調査中で、米情報当局者が同氏を中国国家安全部の協力者とみていると報道。11/9: 司法省国家安全保障部門が Megaspeed を輸出規制違反の疑いで調査中(匿名の法執行関係者2名)。中国外務省は「根拠なし」と否定(開いた、2026-11-09 更新) — [CBS News](https://www.cbsnews.com/news/nvidia-jensen-huang-investigation-china-intelligence/)
- 11/11: NYT が Huang 氏と部下の Kimberly Powell 氏との関係を報道。11/12: 辞任発表。11/17: Jones 議長が決算説明会で「Jensen を CEO に復職させる意向はない」と発言。11/23: 復職(開いた、2026-11-23 更新) — [CBS News timeline](https://www.cbsnews.com/news/jensen-huang-nvidia-resignation-scandal-timeline/)
- 11/17 の電話会議で Jones 氏は、Huang 氏が「会社の基準に反する個人的行為の開示を受けて自発的に辞任した」と説明し、サーチは Heidrick & Struggles が主導、社内外の候補を検討すると発言(第三者書き起こし) — [Singju Post transcript](https://singjupost.com/nvidia-q3-fy27-earnings-call-transcript/)
- CNBC(2026-11-17): Jones 氏「does not intend to reinstate Jensen as CEO」。Heidrick & Struggles を起用。Wachtell Lipton が Huang 氏の行為を調査。Huang 氏は取締役会が株主利益に適うと判断すれば「honored」に復帰すると声明(開いた) — [CNBC 2026-11-17](https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html)
- Wikipedia の時系列(各報道の引用。三次情報、本文の前半 10万字のみ読了): 11/18 全社集会で Jones 氏が辞任受理の理由を個人的行為と「lack of candor」と説明(CNBC)。11/17 WSJ が SEC の調査を報道、11/20 Reuters・NYT が SEC は会計を初期段階で調査と報道。11/21 司法長官が Huang 氏は司法省調査の対象でないと説明(WSJ)。11/22 Trump 氏が復職を希望と投稿、取締役会が議決(Bloomberg)。11/23 BIS が Megaspeed を Entity List に追加。12/1 下院委員会が約11時間の非公開聴取、司法省が NVIDIA に証人として召喚状(NBC)。12/3 上院銀行委員会で Huang 氏が公開証言 — [Wikipedia: Jensen Huang scandal](https://en.wikipedia.org/wiki/Jensen_Huang_scandal)
- 持株(二次、Form 4 自体は未読): 2026-09-18 提出の Form 4 ベースで合計約 8.115億株(直接 7,010万株、リビングトラスト 4.677億株、取消不能信託 3,140万株+1.09億株、LLC 6社 1.333億株)、発行済 241億株の約3.4%。委任状によれば役員との雇用・退職・支配権変更契約はなし。11/12 の 8-K は株式の売却・移転に言及なし。Bloomberg は未確定株式報酬 約$108M の失効を報道(同記事の引用、未確認)(開いた、2026-11-12 付) — [FourWeekMBA](https://fourweekmba.com/ai-nvidia-ex-ceos-stake-is-126b-plan-bars-faster-vesting/)
- 上院銀行委員会の民主党議員が社内調査結果の提出を要求(検索結果のみ) — [Senate Banking Committee minority release](https://www.banking.senate.gov/newsroom/minority/us-senators-want-to-see-nvidias-internal-investigation-of-ceos-misconduct)

### Inferences
- 主張の日付「11/11」は 8-K の Date of report(取締役会の受理日)と一致。公表は 11/12 朝で、報道の多くは 11/12 を辞任日とする。どちらも誤りではない。
- 恒久的後任は一度も指名されていない。11/22 の復職により CEO サーチは事実上不要になったとみられるが、11/23 のリリースはサーチの終了を明記していない。
- 辞任理由について会社の提出書類は沈黙しており、「個人的行為」「candor の欠如」は議長の口頭説明と報道による。NT 10-Q が「上級経営陣が関係を自己申告しなかった」と一次資料で認めた点が、最も確度の高い公式の裏付け。
- 復職後もリスクは残る: 独立委員会の調査、SEC の会計調査(報道)、司法省の召喚状(報道)、議会調査、10-Q 未提出、過去の ICFR 結論の撤回。投資判断上は「CEO リスクが解消した」とは言えない。

### Gaps
- 辞任の正式な理由は SEC 提出書類に記載がなく、報道ベースでしか確認できない。
- 11/17 に設置されたとされる委員会に関する会社発表そのもの、および Huang 氏の Form 4(11月以降の売買・失効)は開いていない。失効した株式報酬が復職時に再付与されたかは不明(11/23 の 8-K は報酬条件を記載せず)。
- SEC 調査は Reuters・WSJ・NYT の報道のみで、会社・SEC の公式確認は見つからなかった。
- Wikipedia の後半部分(約17.6万字)は未読。12/3 上院証言の内容詳細は未確認。

## N4: 決算日(2026-11-17)と Q3 FY2027 の実績

### Takeaway
決算日の主張は正確。Q3 FY27 は売上 $115.8B(+103% YoY)、DC $107.6B、non-GAAP 粗利率 74.9% で市場予想を上回り、Q4 売上ガイダンスは $130.0B ±3%。一方で粗利率ガイダンスは 71–72% に低下し、中国向け DC compute はゼロ前提のまま。

### Cited Findings
- 11/12 のリリース: Q3 FY27 決算は 11/17(火)約 1:20 p.m. PT 公表、電話会議 2 p.m. PT、「予定どおり」 — [8-K Ex.99.1 (2026-11-12)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm)
- Q3 FY27(2026-10-25 終了): 売上 $115.8B(+20% QoQ、+103% YoY)、Data Center $107.6B(+21% QoQ、+110% YoY)、Edge Computing $8.2B(+14% QoQ、+42% YoY) — [Q3 FY27 press release](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)
- 粗利率 GAAP 74.8% / non-GAAP 74.9%。営業利益 GAAP $77.5B / non-GAAP $77.9B。純利益 GAAP $65.3B / non-GAAP $64.9B。希薄化後 EPS GAAP $2.70 / non-GAAP $2.68(前年同期 $1.30 / $1.27)。加重平均希薄化後株式数 24,186M — [Q3 FY27 press release](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)
- Q4 FY27 見通し(1週多い四半期): 売上 $130.0B ±3%、粗利率 GAAP・non-GAAP 71.0–72.0%、営業費用 GAAP 約 $11.0B / non-GAAP 約 $10.7B、通期税率 16.0–18.0%、中国向け Data Center compute 売上は見込まず — [Q3 FY27 press release](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)
- Data Center 内訳: Hyperscale $60.1B(+23% QoQ、+71% YoY)、AI Clouds, Industrial & Enterprise $47.5B(+18% QoQ、+195% YoY)。セグメント: Compute & Networking $106.0B、Graphics $9.8B — [Q3 FY27 CFO commentary](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)
- 中国: Q3 の中国向け Data Center Hopper 出荷は $2.4B。Q4 見通しは中国 DC compute ゼロ前提。H20 関連費用は FY27 の各期で僅少 — [Q3 FY27 CFO commentary](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)
- 供給: 在庫 $39.7B(前四半期 $31.6B、Rubin 立ち上げ向け)。供給コミットメント $390B(前四半期 $279B、主に複数年のメモリ調達)。売掛金 $81.0B、DSO 64日(前四半期 60日) — [Q3 FY27 CFO commentary](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)
- 株主還元: Q3 に過去最高の $28.1B(自社株買い+配当)。2026年9月に自社株買い枠を $150B 増額、期末残 $227.3B。四半期配当 $0.25(12/23 支払、基準日 12/2)。Hugging Face 買収は合意済みで未完了 — [Q3 FY27 press release](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)
- Kress 氏(interim CEO 兼 CFO)の引用: 「Vera Rubin is off to an explosive start, our roadmap is on track」。Vera Rubin NVL72 は出荷済みで「社史上最速の製品立ち上げ」 — [Q3 FY27 press release](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)
- 市場予想との比較(LSEG / StreetAccount、CNBC 経由): 調整後 EPS $2.68(予想 $2.48)、売上 $115.84B(予想 $109.10B)、DC $107.6B(予想 $101.87B)、non-GAAP 粗利率 74.9%(予想 74%)、Q4 売上ガイダンス約 $130B(予想平均 $125.1B)。FY28 成長見通しを 70% → 75% に引き上げ。時間外で株価は +3〜4% — [CNBC 2026-11-17](https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html)
- 電話会議(第三者書き起こし): Rubin は量産出荷の初四半期で「約 $20B」。ライセンス済み Hopper の中国向け DC 出荷は停止。Kress 氏「メモリも先端パッケージングも確保した」、Kinsus・Samsung Electro-Mechanics・SPIL と基板・パッケージングの新契約。割当について「全顧客が同一価格」 — [Singju Post transcript](https://singjupost.com/nvidia-q3-fy27-earnings-call-transcript/)
- 顧客集中(CNBC 経由): 直近3四半期、直接顧客4社がそれぞれ売上の 11〜13%。10月末の売掛金は直接顧客2社が 18% と 17%。フロンティアラボ(OpenAI、Anthropic 等)は今年の DC 売上の約15% の見込み — [CNBC 2026-11-17](https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html)

### Inferences
- DC 比率は Q3 で 92.9%($107.6B / $115.8B)と Q2(92.5%)からさらに上昇。
- Q4 ガイダンス中央値 $130.0B は前年同期(Q4 FY26 $68.1B)比 +91%。ただし Q4 は14週のため、13週換算では約 $120.7B(+77%)相当(単純按分による試算)。
- 決算は好調だったが、株価は 11/17 $155.46 → 11/20 $125.53(-19.3%)と下落しており、この期間の値動きは業績ではなくガバナンス・規制要因が支配した。

### Gaps
- Q3 の 10-Q が未提出のため、Q3 の顧客集中・地域別売上の正式開示は確認できない(CNBC の数値の一次出所は未特定)。
- 電話会議の内容は第三者書き起こしと報道に依拠(NVIDIA 公式の書き起こしは未確認)。

## N5: 株価 $162.85 と予想PER 13.5倍

### Takeaway
株価は正確。「13.5倍」は stockanalysis.com の Forward PE(13.46倍、11/14 時点)と一致するが、これは定義が明示されていない NTM 相当の値で、会計年度ベースでは FY27 約17倍、FY28 約10倍、FactSet ベースの逆算では約11.4倍と幅がある。「実績PERと予想PERの差から EPS 成長 +53%」という推論は算術的には合うが、GAAP 実績と non-GAAP 予想を混ぜており、同一基準ではコンセンサスの成長率はもっと高い(FY27 +102%、FY28 +72%)。

### Cited Findings
- 2026-11-13 終値 $162.85、2026-12-04 終値 $138.81(11/13 比 -14.8%) — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- 2026-12-05 更新の統計(12/4 終値ベース): 時価総額 $3.35T、企業価値 $3.29T、発行済株式数 24.15B(前年比 -1.06%)、実績PER 14.91倍、Forward PE 9.59倍、EPS(TTM)$9.31、インサイダー保有 3.69%、直近の株式分割は 2024-06-10 の 10:1。データ元は S&P Global Market Intelligence(curl で取得して開いた) — [stockanalysis.com NVDA statistics](https://stockanalysis.com/stocks/nvda/statistics/)
- コンセンサス(2026-12-04 更新、S&P Global、non-GAAP ベース): FY2027(2027-01-31 終了)EPS $9.66(高 10.10 / 低 9.39、アナリスト53名、前年 $4.77 から +102.4%)、売上 $423.80B(+96.3%)。「EPS Next Year」= FY2028 $16.61(+72.0%)、売上 $727.02B(+71.6%)。FY27E の Forward PE 欄は 14.38倍。平均目標株価 $239.11(63名) — [stockanalysis.com NVDA forecast](https://stockanalysis.com/stocks/nvda/forecast/)
- GAAP 希薄化後 EPS: Q3 FY26 $1.30、Q4 FY26 $1.76、Q1 FY27 $2.39、Q2 FY27 $2.46、Q3 FY27 $2.70。non-GAAP: $1.27、$1.59、$1.87、$2.22、$2.68 — [Q3 FY27 press release](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm); [NVIDIA Q1 FY2027 press release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2027); [NVIDIA Q2 FY2027 press release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027)
- 加重平均希薄化後株式数: Q3 FY27 24,186M、Q2 FY27 24,285M、Q3 FY26 24,483M — [Q3 FY27 press release](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)
- 10-Q 表紙: 2026-08-21 時点の発行済普通株式 24.1B 株 — [Form 10-Q Q2 FY27](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm)
- FactSet ベースの予想PER(CNBC 経由): 11/17 時点 10.84倍(AMD は 30.4倍)。11/20 時点 約8.4倍(AMD 29倍) — [CNBC 2026-11-17](https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html); [CNBC 2026-11-20](https://www.cnbc.com/2026/11/20/nvidias-7-week-losing-streak-is-longest-since-2008-financial-crisis.html)
- 前任メモのみ(2026-11-14 時点の stockanalysis.com、今回は当時の画面を再取得できず): Forward PE 13.46倍、実績PER 20.59倍(EPS TTM $7.91)、時価総額 $3.93T、FY2027 コンセンサス EPS $9.32(54名)、売上 $411.7B — [stockanalysis.com NVDA statistics](https://stockanalysis.com/stocks/nvda/statistics/)

### Inferences
再計算(株価 ÷ EPS。株価は price_data.md、EPS は上記出典)

| 指標 | EPS(出所・時点) | 11/13 終値 $162.85 | 12/04 終値 $138.81 |
|---|---|---:|---:|
| 実績PER(GAAP TTM、Q2 FY27 まで) | $7.91(4四半期合計 1.30+1.76+2.39+2.46、会社リリース) | 20.59倍 | — |
| 実績PER(GAAP TTM、Q3 FY27 まで) | $9.31(1.76+2.39+2.46+2.70) | — | 14.91倍 |
| 実績PER(non-GAAP TTM) | $6.95(Q2 まで)/ $8.36(Q3 まで) | 23.4倍 | 16.6倍 |
| FY2027 予想(2027年1月期) | $9.32(11/14 時点、前任メモのみ) | 17.47倍 | — |
| FY2027 予想(2027年1月期) | $9.66(12/4 時点) | 16.86倍 | 14.37倍 |
| FY2028 予想(2028年1月期) | $16.61(12/4 時点) | 9.80倍 | 8.36倍 |
| Forward PE(stockanalysis 表示、NTM 相当・定義明記なし) | 逆算 $12.10(11/14)/ $14.47(12/5) | 13.46倍(前任メモのみ) | 9.59倍 |
| FactSet 予想PER(CNBC 経由) | 逆算 約$14.34(11/17 終値 $155.46 ÷ 10.84) | 約11.4倍(試算) | — |

- 13.5倍の妥当性: stockanalysis.com の当時の表示値(13.46倍)とは一致するので「出典どおり」だが、決算前の 11/14 時点の FY2028 コンセンサスを一次的に再確認できていない。FactSet ベース(約11.4倍)とは約2倍分の差がある。「予想PER 13.5倍」は提供元と EPS の対象期間を明記すべき数字。
- 時価総額(試算): 11/13 = $162.85 × 24.15B ≒ $3.93T、12/04 = $138.81 × 24.15B ≒ $3.35T(stockanalysis の $3.35T と一致)。
- 「+53%」の検算: 20.59 ÷ 13.46 = 1.530 で算術的には成立。ただし分子は GAAP TTM EPS($7.91、Q1・Q2 FY27 は GAAP が non-GAAP を $0.52・$0.24 上回り、営業外の利益を含むとみられる)、分母は non-GAAP 予想 EPS。non-GAAP TTM($6.95)基準なら 23.4 ÷ 13.46 → 約 +74%。コンセンサスそのものは FY27 +102%、FY28 +72% の EPS 成長を見込む。
- 12/04 時点の Forward PE 9.59倍は、11/13 から株価 -14.8%、逆算 NTM EPS が $12.10 → $14.47(+20%)へ上方修正された結果。

### Gaps
- 2026-11-13/14 時点の FY2028 コンセンサス EPS の一次的な確認ができなかった(web.archive.org は取得不可、前任メモの「約 $15.5–15.7」は出典 URL なしのため不採用)。
- stockanalysis.com の Forward PE の厳密な定義(NTM か、どの期間の加重か)は同サイトに明記がない。
- Nasdaq、Yahoo Finance、macrotrends での照合は行っていない。

## N6: NVLink Fusion

### Takeaway
主張は正確。NVLink Fusion は 2025-05-18 に発表された、他社製カスタム XPU・CPU を NVIDIA の NVLink スケールアップ接続とラックスケール基盤に組み込むための IP・シリコンで、AWS(Trainium4)が最も重要な採用例。ただし「半カスタム」であり、NVIDIA 製品との併用が前提になる点に注意。

### Cited Findings
- 2025-05-18(Computex)発表。「industries が NVIDIA NVLink エコシステムで半カスタム AI インフラを構築できる新シリコン」。第三者は (1) NVLink でスケールアップするカスタム AI シリコンの構築、(2) 自社カスタム CPU と NVIDIA GPU のラックスケール統合ができる。当初パートナー: MediaTek(ASIC 設計サービス)、Marvell(カスタムシリコン)、Alchip(設計・製造支援)、Astera Labs(スケールアップ接続)、Synopsys・Cadence(設計ツール・IP)、Fujitsu(MONAKA CPU)、Qualcomm(カスタム CPU)。設計サービスは発表時点で提供開始、Fujitsu・Qualcomm は計画段階(開いた) — [NVIDIA press release](https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem)
- 製品ページ: NVLink Fusion は「高帯域・低遅延の接続技術と IP」で、ハイパースケーラーや AI ネイティブ企業がカスタム XPU・CPU を NVIDIA の AI インフラ基盤(スケールアップ/スケールアウト、MGX ラック)に展開できる。名前の挙がる採用企業は AWS(Trainium4)(開いた、日付表示なし) — [NVIDIA NVLink Fusion page](https://www.nvidia.com/en-us/data-center/nvlink-fusion.md)
- NVIDIA 開発者ブログ(2025-05-18 公開、「12月8日」に顧客採用情報を追記): AWS が Trainium4、Graviton CPU、Elastic Fabric Adapter、Nitro System を載せる半カスタムラックに NVLink Fusion と MGX ラックを採用。Fujitsu の MONAKA-X CPU は理研の FugakuNEXT で NVIDIA GPU と組み合わせる計画(開いた) — [NVIDIA Developer Blog](https://developer.nvidia.com/blog/integrating-semi-custom-compute-into-rack-scale-architecture-with-nvidia-nvlink-fusion)
- 検索結果のみ: NVIDIA が Marvell に $2B を出資し NVLink Fusion 連携を強化。「すべての NVLink Fusion プラットフォームは NVIDIA 製品(CPU、GPU、スイッチのいずれか)を最低1つ含む必要がある」、Broadcom は不参加との指摘 — [Tom's Hardware](https://www.tomshardware.com/tech-industry/nvidia-invests-2-billion-in-marvell-whose-biggest-clients-are-trying-to-replace-nvidia-chips)
- 検索結果のみ: 2026-08-26 付の NVIDIA ブログで NVLink Fusion をカスタム HBM「NVHBM」に拡張、Amazon の Annapurna Labs が最初の協業先 — [NVIDIA Blog](https://blogs.nvidia.com/blog/2026/08/26/nvlink-fusion-nvhbm/)

### Inferences
- NVLink Fusion は「CUDA を使わない顧客(カスタム ASIC)からもインターコネクト・ラック・ネットワーキングで収益を得る」ための仕組みで、堀を GPU からシステム全体へ広げる戦略と読める。一方で AWS が Trainium4 を NVIDIA ラックに載せること自体は、演算チップの内製化が進んでいる証拠でもある。
- 開発者ブログの「12月8日」追記は年の表示がないが、公開日からみて 2025年とみられる。

### Gaps
- 2026年末時点の採用企業の完全な一覧は一次資料で確認できなかった(製品ページはカテゴリ名のみ)。SiFive の参加(2026年1月とされる)は検索要約のみで出典 URL を特定できず。
- NVLink Fusion 関連の売上規模は開示がない。

## N7: torch.compile と Triton(NVIDIA / AMD)

### Takeaway
概ね正確。torch.compile の既定バックエンド TorchInductor は GPU 向けに Triton カーネルを生成し、Triton は NVIDIA GPU と AMD GPU(ROCm)の両方を公式にサポートする。ここでの Triton は OpenAI 由来のカーネル言語・コンパイラで、NVIDIA の Triton Inference Server とは無関係。ただし「両対応」は「同等の性能・成熟度」を意味しない。

### Cited Findings
- Triton README: 「a language and compiler for writing highly efficient custom Deep-Learning primitives」。対応プラットフォームは Linux、対応ハードウェアは「NVIDIA GPUs (Compute Capability 8.0+)」「AMD GPUs (ROCm 6.2+)」「Under development: CPUs」(開いた、2026-12-06 閲覧) — [triton-lang/triton](https://github.com/triton-lang/triton)
- PyTorch 公式ブログ(AMD 寄稿): PyTorch 2.0 は torch.compile を TorchInductor 基盤で導入し、「OpenAI Triton deep learning compiler を通じて AMD Instinct と Radeon GPU をサポート」。AMD は「Triton の独自 MLIR dialect を ROCm コンパイラスタックに接続する新しいバックエンドを書いた」。Triton は「CUDA/HIP と Torch の間の抽象化レイヤー」。MI250 で HuggingFace 45モデル中44で eager 比最大 1.54倍(開いた、最終更新 2024-11-14、試験は 2023-03-10) — [pytorch.org blog](https://pytorch.org/blog/experience-power-pytorch-2.0/)
- AMD ROCm ブログ(2024-07-11): TorchInductor は AMD GPU 向けに「OpenAI Triton を基本コンポーネントとして使用」し、Triton カーネルをその場で生成。MI210、ROCm 6.0+ で ResNet-152 3.5倍超、ViT 約2.3倍、Llama 2 7B 最大2.6倍(eager 比)。初回コンパイルは長い(ResNet-152 の max-autotune で約820秒)(開いた) — [AMD ROCm blog](https://rocm.blogs.amd.com/artificial-intelligence/torch_compile/README.html)
- 検索結果のみ: PyTorch ブログの FlyDSL 記事によれば、AMD MI350 系では TorchInductor が GEMM について FlyDSL・ATen・Triton を比較し最速を採用する — [pytorch.org blog (FlyDSL)](https://pytorch.org/blog/accelerating-pytorch-on-amd-gpus-with-flydsl/)

### Inferences
- 主張の技術的骨子(TorchInductor → Triton → NVIDIA / AMD)は一次資料で裏付けられる。「CUDA を直接書かなくても両ベンダーで動く層が PyTorch 内に存在する」ことは事実。
- ただし堀の議論では割り引きが必要: (a) AMD 向けは AMD 自身がバックエンドを保守しており、最適化は機種ごと、(b) Triton の下層は NVIDIA では CUDA/PTX、AMD では ROCm/HIP で、ライブラリ(cuDNN 等)・ツール群・運用実績の差は残る、(c) AMD が FlyDSL のような別経路を追加していることは、Triton だけでは最適性能に届かない場面があることを示唆する。
- 性能数値はいずれも eager モード比の AMD 自社測定で、NVIDIA GPU との比較ではない。

### Gaps
- PyTorch 公式ドキュメント(docs.pytorch.org の torch.compiler ページ)は取得結果が空で、TorchInductor の CPU 向け出力(C++/OpenMP)等の記述は今回確認できなかった。
- NVIDIA と AMD で同一モデルを torch.compile した場合の性能・安定性の第三者比較(2026年)は見つけていない。

## N8: CUDA の堀の持続性に関する分析材料

### Takeaway
需要面の数字は依然として強い(FY28 売上成長見通し約75%、供給コミットメント $390B)が、売上はハイパースケーラーと少数の直接顧客に集中し、粗利率は低下局面に入り、顧客への出資・保証($118B の保証を含む)という循環的な資金供与が拡大している。ASIC のシェア上昇を示す推計はあるが、今回は一次的な推計元を開けておらず確度は低い。

### Cited Findings
顧客集中
- Q3 FY27 Data Center $107.6B のうち Hyperscale $60.1B、AI Clouds, Industrial & Enterprise $47.5B(+195% YoY) — [Q3 FY27 CFO commentary](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)
- Q2 10-Q(直近の提出済み 10-Q、2026-08-26): 2026-07-26 時点で直接顧客5社が売掛金の 22%、14%、13%、11%、10%(2026-01-25 時点は3社で 25%、18%、13%) — [Form 10-Q Q2 FY27](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm)
- 直近3四半期、直接顧客4社がそれぞれ売上の 11〜13%。10月末の売掛金は2社が 18%・17%。フロンティアラボは今年の DC 売上の約15%(二次) — [CNBC 2026-11-17](https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html)
- 米国本社の顧客が FY2026(2026年1月期)売上の 69.3%(二次) — [Yahoo Finance 2026-11-05](https://finance.yahoo.com/markets/stocks/articles/nvidia-sinks-9-midterm-data-180809681.html)

AI アクセラレータのシェア(すべてアナリスト推計、検索結果のみで本文未読)
- TrendForce とされる推計: AI サーバーに占める ASIC は 2025年 20.9% → 2026年 27.8%、GPU は 75.9% → 69.7%。2026年の出荷成長は カスタム ASIC +44.6%、汎用 GPU +16.1% — [Tom's Hardware (May 2026)](https://www.tomshardware.com/tech-industry/semiconductors/custom-ai-asics-examined-from-broadcom-to-mtia)
- Counterpoint: AI サーバー向け ASIC 出荷は 2027年までに3倍、2028年に 1,500万個超で DC 向け GPU 出荷を上回る見通し。Broadcom は設計パートナーとして 2027年に約60% シェア — [Counterpoint Research](https://counterpointresearch.com/de/insights/AI-Server-Compute-ASIC-Shipments-to-Triple-by-2027)
- Omdia: 2028年にカスタム AI ASIC 1,050万個が GPU 1,010万個を数量で上回る見通し — [Omdia](https://omdia.tech.informa.com/blogs/2026/aug/2028-the-year-of-the-custom-asic-transition)

推論 vs 学習
- Q3 電話会議の書き起こしには推論・学習の売上構成比の明示はない(「OpenRouter のトークンの約80% がエージェント用途」という市場統計への言及のみ)(第三者書き起こし) — [Singju Post transcript](https://singjupost.com/nvidia-q3-fy27-earnings-call-transcript/)
- Cerebras と NVIDIA が「エージェント推論の高速化」で協業(2026-12-01 のリリース見出しのみ確認) — [NVIDIA Newsroom](https://nvidianews.nvidia.com/news/latest)

供給・購入コミットメント
- 供給コミットメント $390B(Q2 $279B、Q1 $119B)、主に複数年のメモリ調達。クラウドサービス契約とデータセンターリース計 $102B(前四半期 $74B)、うち未開始のデータセンターリース $74B(最長20年、Q4 FY27〜FY33 に開始)。ネオクラウド契約 $32B、株式投資コミットメント $20B、設備投資コミットメント $6B。将来コミットメント合計 $518B — [Q3 FY27 CFO commentary](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)
- 保証の最大エクスポージャー $118.0B: SB Energy 向け信用補完 $105.0B(オハイオ州 4.25GW サイト、NVIDIA インフラを OpenAI に20年リース)、電力・システム $9.5B、ネオクラウド向け土地・電力・建屋 $3.5B。支払い実績なし — [Q3 FY27 CFO commentary](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)
- Q2 時点のコミットメント合計は $366B(供給・キャパシティ $279B、クラウドサービス $29B、未開始リース $25B、株式投資 $25B、設備投資 $8B) — [Form 10-Q Q2 FY27](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm)
- 供給コミットメントの年度別内訳: FY27 残り $92B、FY28 $87B、FY29 $88B(二次) — [CNBC 2026-11-17](https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html)

戦略投資
- 非上場証券の残高 $51.2B(2026-07-26、2026-01-25 は $22.3B)。うち非上場株式 $47.9B(上期の純増 $31.0B)、インフラ金融への持分法投資 $3.3B。Groq 関連で上期 $2.9B の支出 — [Form 10-Q Q2 FY27](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm)
- Q3 の株式関連損益: 純利益 $1.8B(上場株 +$2.8B、非上場は -$1.0B で $1.8B の減損を含む)。現金・有価証券 $53.5B、営業 CF $48.3B、FCF $43.8B — [Q3 FY27 CFO commentary](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)
- 株式投資総額は 2026-07-26 時点で約 $99B(1年前 約$7B)。OpenAI に $30B(2026年2月の $110B 調達ラウンドの一部)、フロンティアラボ合計「約 $50B」(Kress 氏)、CoreWeave $2B(2026年1月)、Nebius $2B、Lumentum・Coherent・Marvell 各 $2B、Nokia $1B、Intel は $5B 出資で評価額 約$30B、SpaceX 持分 $21B(2026年6月)、Hugging Face 買収 $12.9B(2026-09-03 発表)(二次、開いた) — [CNBC 2026-09-04](https://www.cnbc.com/2026/09/04/nvidia-ai-investments-99-billion.html)
- Anthropic への出資は 2025年11月発表の「最大 $10B」とされる(検索結果のみ。CNBC 9/4 記事と会社資料には Anthropic の個別記載なし、実行額は未確認) — [AI Funding Tracker](https://aifundingtracker.com/nvidia-startup-investments/)
- Kress 氏は今後の「投資、コミットメント、保証を厳格に評価する」と発言(二次) — [CNBC 2026-11-17](https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html)

ネットワーキング・その他
- Q3 のネットワーキング売上は $21B 超(成長率の言及なし)。FY28 売上成長見通しは約75%(従来 約70%)(第三者書き起こし) — [Singju Post transcript](https://singjupost.com/nvidia-q3-fy27-earnings-call-transcript/)
- 株価指標の対比: 11/17 時点の FactSet 予想PER は NVIDIA 10.84倍に対し AMD 30.4倍 — [CNBC 2026-11-17](https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html)

### Inferences
- Hyperscale は DC 売上の 55.9%、全社売上の 51.9%($60.1B / $115.8B)。非ハイパースケール(AI クラウド・産業・企業)の伸び(+195% YoY)が速く、顧客基盤は広がっているが、その一部は NVIDIA 自身が出資・保証・契約で支える先(ネオクラウド、フロンティアラボ)である。
- 将来コミットメント $518B と保証 $118B は、直近12か月売上(約 $362B、stockanalysis)を上回る規模。需要が鈍化した場合の固定費・偶発債務リスクは、堀の議論とは別に評価が必要。
- ネットワーキング $21B 超は DC 売上の約2割に相当する(21 / 107.6 の試算)。NVLink Fusion と合わせ、収益源が GPU 単体からシステム・接続へ広がっていることを示す。
- ASIC のシェア推計は定義(数量か金額か、サーバー台数か)で大きく変わる。金額ベースでは NVIDIA 70〜85% とする二次情報が多いが、出所の質は低い。

### Gaps
- Q3 FY27 の 10-Q が未提出のため、最新の顧客集中(売上の10%超顧客)と地域別売上は一次資料で確認できない。Q2 10-Q の売上集中の表も WebFetch の切り詰めで抽出できなかった(売掛金集中のみ確認)。
- 推論と学習の売上構成比に関する 2026年の経営陣の定量発言は見つからなかった。
- ASIC シェアの推計(TrendForce、Counterpoint、Omdia)は検索結果の要約のみで、原資料の定義・公表日は未確認。
- OpenAI・Anthropic への実際の払込額、Intel 持分の最新評価額は一次資料で確認できていない(会社資料は個社名を挙げていない)。
- ネットワーキング売上の前年比成長率は未確認。

## N9: 主張日以降の株価急変と NVIDIA 固有の要因

### Takeaway
4つの急変日のうち NVIDIA 固有の材料が主因なのは 11/20(SEC 会計調査の報道+CEO 不在)、11/23(Huang 氏復職)、12/04(10-Q 提出遅延と内部統制の重要な欠陥)の3日。11/05 は会社発表がなく、市場全体の AI 関連売りが主因だった。

### Cited Findings
- 終値と前日比: 11/05 $181.60(-9.3%)、11/12 $166.19(-4.3%)、11/17 $155.46(-0.4%)、11/20 $125.53(-14.0%、期間安値)、11/23 $165.05(+31.5%)、11/24 $155.38(-5.9%)、12/04 $138.81(-7.8%) — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- 11/05: NVIDIA の発表・提出書類なし。中間選挙で民主党が上下両院を制し AI 規制強化への懸念が広がり、半導体全般が売られた。NVIDIA 固有では Reuters が「中国向け H200 約60万個が滞留」と報道(二次、開いた) — [Yahoo Finance 2026-11-05](https://finance.yahoo.com/markets/stocks/articles/nvidia-sinks-9-midterm-data-180809681.html)
- 11/05 前後の 8-K 提出なし(8-K は 9/3 の次が 11/12) — [SEC EDGAR 8-K list](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=1045810&type=8-K&dateb=&owner=include&count=40)
- 11/20: Reuters が「SEC が NVIDIA の会計上の問題の可能性を調査」と報道。CEO 不在への懸念も重なり 14% 安、7週連続の週間下落(2008年以来最長)。7週間で -46%、時価総額 約$2.6T 減、時価総額は約 $3T で4位に後退。記事は調査対象の会計項目や会社コメントを示していない(二次、開いた) — [CNBC 2026-11-20](https://www.cnbc.com/2026/11/20/nvidias-7-week-losing-streak-is-longest-since-2008-financial-crisis.html)
- 11/20 には年次評価(追加の株式付与を含みうる)の時期を3月から12月に前倒ししたとの報道もあった(二次) — [CNBC 2026-11-20](https://www.cnbc.com/2026/11/20/nvidias-7-week-losing-streak-is-longest-since-2008-financial-crisis.html)
- 11/23: 取締役会が Huang 氏を復職(8-K は 11/23 08:57 ET 受理、取引開始前) — [8-K Ex.99.1 (2026-11-23)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm)
- 12/04: NT 10-Q を提出。Q3 の 10-Q を期限内に提出できず、内部統制の重要な欠陥2件、FY26 10-K の ICFR 結論の撤回、台湾での規制対象製品出荷の再評価を開示 — [Form NT 10-Q (2026-12-04)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)
- 12/04 の他の要因(二次): Reuters(Semafor 引用)が 10-Q 期限未達の見通しを報道。WSJ が OpenAI の年換算売上は 11月末で約 $50B、社内目標を約20% 下回ると報道。12/3 に Huang 氏が議会公聴会で輸出慣行を質され「制限対象チップを中国へ横流しする顧客に故意に販売したことはない」と証言。Kress 氏は同週前半に「リスク開示を追加で見直しているが期限には間に合う見込み」と発言していた(開いた、12/5 頃) — [Stocks Down Under](https://stocksdownunder.com/nvidia-stock-falling-today-sec-filing-delay/)
- 12/1〜12/3(二次): Huang 氏は 12/1 に下院で約12時間の非公開聴取、12/3 に上院銀行委員会の公開公聴会。次期議会指導部は 2027年の追加調査を示唆。12/3 朝の株価は約 $150.96(開いた、2026-12-03 付) — [Yahoo Finance / GuruFocus 2026-12-03](https://finance.yahoo.com/markets/stocks/articles/why-nvidia-stock-falling-today-153254413.html)
- 12/04 時間外: $133.62(-3.74%、7:59 PM EST) — [stockanalysis.com NVDA statistics](https://stockanalysis.com/stocks/nvda/statistics/)
- アナリスト評価の変化: Strong Buy 49名(10月)→ 39名(11月・12月)、Hold 2名 → 12名、Strong Sell 1名 → 2名。平均目標株価 $239.11 — [stockanalysis.com NVDA forecast](https://stockanalysis.com/stocks/nvda/forecast/)

### Inferences
- 11/23 の +31.5% は時価総額で約 +$954B($39.52 × 24.15B 株の試算。報道は $952B)。市場は「Huang 氏の有無」に約 $1T の値を付けたことになる。
- 12/04 の下落で株価($138.81)は復職発表前日(11/20 $125.53)に近づいており、復職による上昇分の約3分の2を失った。10-Q の提出(延長期限は規則上 12/9 前後)と独立委員会の調査結果が次の材料。
- 11/05 の下落は TSM -10.8%、AVGO -10.4%、AMD -17.3% と同時で、NVIDIA の下落率はむしろ同業より小さい(price_data.md)。

### Gaps
- 11/05 の「H200 滞留」報道(Reuters)の原記事は未読。香港での在庫積み上げ・ベンダーファイナンス懸念は検索要約のみ。
- SEC 調査の対象範囲(Reuters 原記事)は未読で、CNBC 経由の記述のみ。
- 市場全体の要因(中間選挙、金利、指数の動き)は別の調査担当の範囲のため掘り下げていない。
