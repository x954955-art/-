# AI による半導体設計が進んだ場合の利益構造

基準日は 2026-12-06(株価は 2026-12-04 終値、出所は price_data.md=Yahoo Finance chart API、2026-12-06 取得)。本稿は分析であり、売買の推奨ではない。記述は【事実】(出典つき)、【推論】(事実から導いたもの)、【判断】(不確実な中での筆者の見方)に分ける。本稿の作成に使った Claude は、検証対象の 1 社 Anthropic のモデルである。利益相反として扱い、Anthropic の主張にも他社と同じ基準を当てた。必須項目と出典 URL を載せたため、分量は目安を超えている。

## 1. 対話の主張と前提の点検

**対話の主張(Q3・Q4)** ①AI による設計は「すでに現実になり始めている」。②設計は差別化しにくくなり、開発期間の短縮で新規参入が増える。③AI がソフトの移植を自動化し、CUDA(NVIDIA の GPU 用ソフト基盤)の囲い込みが弱まる。④利益は製造・先端パッケージ・通信・電力など「現実世界の制約」を解く企業に移る。耐久性は TSMC・ASML「非常に高い」、Broadcom「高い」、NVIDIA・SK hynix・EDA 2 社「中〜高」。

**2026 年末の実態【事実】**
- OpenAI「Jalapeño」: 公式の表現は、AI が設計と最適化の「一部」を加速した、まで。9 か月は最初の RTL(回路の動作を記述した設計データ)からテープアウト(設計データの製造への引き渡し)までで、構想から初回シリコンは 20 か月弱。物理設計は Broadcom、サインオフ(製造前の最終検証と承認)は既存ツール。公表された AI の定量効果は演算ユニットの面積 10% 減など。責任者は AI を「100% は信頼していない」と述べた。https://openai.com/index/OpenAI-broadcom-jalapeno-inference-chip/ (2026-06-24)、https://spectrum.ieee.org/llms-for-chip-design (2026-09-14)、https://thenextweb.com/news/openai-jalapeno-chip-richard-ho-ai-design (2026-10-05)
- 「GB200 比 1.9 倍」は OpenAI の自社計測で、公表は 9 月ではなく 2026-08-25。各チップの定格電力(700W 対 1,200W)で割った値で、相手は 1 世代前。第三者の測定はない。https://openai.com/index/jalapeno-first-results/ (2026-08-25)
- Google AlphaChip の対象はブロック配置という一工程。優位性の再現性は 2026 年 3 月時点でも学術的に争われている。https://arxiv.org/abs/2302.11014 (v3 2026-03-10)
- EDA(設計自動化ソフト)3 社のエージェント製品の効果は「最大」付きのベンダー・顧客申告のみ。Synopsys 自身が人間は「will and must always be in the loop」と述べる。https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers (2026-09-30)
- エージェントが仕様から製造用データまで作った例(Verkor)は単純な CPU で、学術用の設計ルールを使い、実シリコンはない。チップ設計ベンチマークの最高点は 16.6%。https://arxiv.org/abs/2603.08716 (2026-02-06)、https://dealroom.co/news/169588-anthropic-tells-ipo-investors-its-15-person-chip-team-designs-custom-sil/ (2026-11-03)
- Anthropic の社内チップチーム(約 15 人、Claude を設計に利用)は上場直前の二次報道で、公式発表も製造先もテープアウトの情報もない(同 Dealroom 記事)。
- Meta は最先端の自社学習用チップを設計上の問題で中止したと報じられた(§6-5)。

【推論】1.9 倍をチップ 1 個当たりに戻すと 85,448×0.7 ÷ (44,960×1.2) = 約 1.11 倍(当方試算)。差の大半は定格電力の比(1.71 倍)から来る。

【判断】確認できるのは「AI が設計前半(RTL の作成と検証)の一部を速くした」段階である。第三者が確認した AI 主導設計の実シリコンは 1 件もなく、「AI が人間を超える」は仮定にとどまる。対話の「現実になり始めている」は言い過ぎで、以下は仮定が実現した場合の条件つき分析である。現に進んでいるのは自社チップの増加だが、原動力は AI 設計より発注規模にある(§3)。

**対話後に変わった点【事実】** NVIDIA の CEO は 11/22 付で復職し、12/04 引け後に内部統制の重要な欠陥と四半期報告書の提出遅延を開示した(https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm 2026-12-04)。Anthropic は 11/19 に上場した。11/13 から 12/04 の株価は NVDA −14.8%、AVGO −8.6%、SNPS −10.7%、CDNS −9.4%。TrendForce は 12/04 に 2027 年の AI サーバー出荷成長率を 36% から約 30% に下げ、2028 年を約 10% とした(https://www.trendforce.com/presscenter/news/20261204-13338.html 2026-12-04)。

## 2. 層別の分析

「強気・基本・弱気」はその層の利益の方向を指す(5〜10 年、すべて【判断】)。「交渉力の移る先」も【判断】である。

### 2.1 チップのアーキテクチャと RTL 設計
- 希少なもの【事実】: 先端チップの設計費は約 5 億ドル(Reuters、業界関係者)。Jalapeño のチームは平均 100 人未満。
- AI 設計で変わること【推論】: Anthropic の Broadcom 2026 年リース約 $125.2B に対し、設計費 $0.5B は 0.4%。AI が半減させても節約は 0.2% で、大口の買い手の制約は費用ではなく期間と性能である。費用低下の恩恵が大きいのは小規模な参入者だが、製造枠・メモリ・顧客の壁に当たる。同じ道具は NVIDIA も使う(Cadence の事例顧客)。
- 残る障壁: 自社の処理内容の知識、システム全体の共同最適化、毎年新世代を出す実行力。
- 交渉力の移る先: 設計専業から、処理内容と発注量を持つ買い手へ。
- 強気: 設計の差が性能差として残り、優れた設計組織に対価が残る。基本: 設計差は縮むがシステム統合の差は残る。弱気: 設計単体の対価はほぼ消える。
- 指標: AI 主導設計の実シリコンの第三者測定、テープアウトまでの月数、自社チップの中止・遅延。
- 根拠: https://finance.yahoo.com/sectors/technology/articles/exclusive-anthropic-weighs-building-own-230013504.html (2026-04-09)、https://www.sec.gov/Archives/edgar/data/2130357/000162828026072952/anthropicpbc-fwpukmaterials.htm (2026-11-12)、§1 の IEEE Spectrum と Tom's Hardware

### 2.2 検証とサインオフ
- 希少なもの【事実】: エージェントの判断はすべて既存の検証ツール(Xcelium、Jasper、Questa、Calibre など)で確認され、人間が承認する。
- 変わること【推論】: 生成が安くなるほど検証する量は増える。ソフト移植の研究でも失敗の 49% はエラーを出さない失敗で、「正しいことの確認」が残る工程になる。
- 残る障壁: ファウンドリ(受託製造会社)が認証した決定論的ツール、長年の不具合事例、作り直しの損失の大きさ。
- 交渉力の移る先: 検証ツールの保有者と、認証を出すファウンドリ。
- 強気: 検証需要が設計数とともに増える。基本: 量は増えるが課金方式の移行で単価は不確実。弱気: AI による形式検証が普及し既存ツールが汎用品になる。
- 指標: ファウンドリのサインオフ認証、作り直し(リスピン)の頻度、エージェント検証の第三者評価。
- 根拠: §1 の Tom's Hardware (2026-09-30)、https://arxiv.org/abs/2610.34422 (2026-10-29)

### 2.3 EDA ツールと IP
- 希少なもの【事実】: Cadence の 2026 年 Q3 は売上 $1.633B(前年比 +22.0%)、non-GAAP 営業利益率 44.1%(前年 47.6%)、受注残 $8.2B(通期売上見通しの約 1.3 年分)。Synopsys は FY2030 まで 10% 台半ばの成長と約 50% の non-GAAP 営業利益率を目標とする(二次)。
- 変わること【事実と推論】: 課金は人数(席数)からエージェントの利用量とロイヤルティへ移ろうとしているが、Synopsys の課金モデルは「開発中」で、新収益は FY2027 にも大きく寄与しない(二次)。OpenAI と共同の設計モデルは成果連動の収益分配で、AI 企業が取り分を持つ。
- 残る障壁: サインオフの認証、IP、長期契約。RTL 生成や検証エージェントの層は新興企業と AI 企業が競い、障壁は低い。
- 交渉力の移る先: 一部が基盤モデルの提供者と大口顧客へ。検証エンジンは EDA 側に残る。
- 強気: 設計数の増加と利用量課金で成長が加速。基本: 成長は 1 桁後半から 10% 台前半、利益率は投資負担で横ばい。弱気: 技術者数の減少で席数収入が減り、利用量課金が補えない。
- 指標: 受注残、利用量課金の開示、営業利益率、2026-12-08 の Synopsys 決算。
- 根拠: §6-1、§6-2、§6-3

### 2.4 カスタム ASIC の設計受託
- 希少なもの【事実】: Broadcom は FY2026 Q3 の AI 半導体売上 $16.7B(売上の 56.4%)。XPU(顧客専用の演算チップ)顧客は 6 社で、AI 売上見通しは FY2026 $58B から FY2028 約 $230B(説明会、二次)。購入コミットメント $126.8B。次期の粗利率見通しは約 73%(前年 78%)。
- 変わること【推論】: 顧客が設計前半を AI で内製すると、受託側の価値は物理設計、高速通信の IP、製造枠の確保、資金の提供に寄る。粗利率の低下は AI 比率の上昇と同時に起きており、「量は増えるが率は下がる」形と整合する(因果は会社資料に明記なし)。
- 残る障壁: 先端ノードの物理設計、IP、TSMC の枠。ただし Marvell は FY2028 に倍増超を見込み、Anthropic は Samsung と協議と報じられた。
- 交渉力の移る先: 顧客へ。ただし顧客 6 社への集中は双方向の依存で、Anthropic の利用は「continued commercial success」が条件である。
- 強気: 売上は見通しどおり約 4 倍、粗利率 70% 台。基本: 売上は伸びるが粗利率は 60% 台へ下がり、顧客 1 社の計画変更で振れる。弱気: 顧客の資金難や直接発注で売上が見通しを大きく下回り、購入コミットメントが負担になる。
- 指標: 2026-12-09 決算の AI 売上見通しと粗利率、XPU 顧客数、顧客の直接発注。
- 根拠: https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000076/avgo-08022026x8kxex99.htm (2026-09-02)、https://www.webull.com/news/15511095937917952 (2026-09-02)、https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm (2026-04-06)、https://thenextweb.com/news/anthropic-samsung-custom-ai-chip-talks (2026-07-02)

### 2.5 汎用 GPU プラットフォーム(NVIDIA)
- 希少なもの【事実】: FY2027 Q3 の売上は $115.8B(+103%)、粗利率 74.8%。Q4 見通しは 71.0〜72.0% で、低下要因の内訳は非開示。ネットワーキングは $21B 超(二次)。供給コミットメントは $390B(うち FY2028 分 $203B)、保証の最大額は $118.0B。
- 変わること【事実】: 最大手は既に他のチップを使う(Anthropic は TPU と Trainium でも学習・実行)。移植エージェントは 10 件中 8 件が目標を達成したが、実行の 76% が失敗し、その 49% は無言の失敗だった。別のベンチマークでは最良のモデルで合格率 75%、「remains unreliable」。
- 残る障壁【推論】: チップ間通信とラック一体の設計、毎年の新世代、供給の確保。FY2028 分の $203B は、FY2028 コンセンサス売上 $727B に粗利率 72% を当てた原価約 $204B とほぼ同額(当方試算、規模の比較)。部材を先に押さえる力は、需要が鈍れば固定費に変わる。対抗策は NVLink Fusion(他社チップに接続技術を売る)と Hugging Face の買収(§6-6)。
- 交渉力の移る先: 自社チップという代替を持つ大口顧客と、メモリ各社へ。
- 強気: 粗利率 70% 台と高いシェアを維持。基本: 売上は伸びるが粗利率は 60% 台へ、成長率は急低下(売上 $50B 超の企業が 5 年で年 20% 超成長した例は 0.9%)。弱気: 設備投資の調整と ASIC の浸透が重なり、コミットメントと保証が損失になる(過去の下降期の粗利率低下は 8〜11 ポイント)。
- 指標: 粗利率、ネットワーキング売上、NVLink Fusion の採用、推論費用の第三者比較、10-Q の提出(延長期限 12/09)と調査の結果。
- 根拠: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm と同 q3fy27cfocommentary.htm (2026-11-17)、https://arxiv.org/abs/2610.34422 (2026-10-29)、https://arxiv.org/abs/2611.08472 (2026-11-05)、https://www.anthropic.com/news/google-broadcom-partnership-compute (2026-04-06)、https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf (2016-09-26)

### 2.6 先端ファウンドリ(TSMC)
- 希少なもの【事実】: 7nm 以下がウエハー売上の 79%、粗利率 66.4%、2026 年の設備投資 $60–64B。売上の 79% が北米、68% が HPC 向け。
- 変わること【推論】: 設計できる企業が増えても、量産できる工場は同じだけ増えない。対話のこの指摘は妥当。顧客が分散すれば価格交渉は工場側に有利になる(2027 年 1 月から 3〜6% 値上げとの報道、会社の確認なし)。AI が製造プロセスの開発を速める効果を示す定量データは確認できず、不明。
- 残る障壁: 歩留まりの学習、投資規模、PDK(製造プロセスの設計ルール一式)に合わせた顧客の設計資産。
- 交渉力の移る先: TSMC へ。ただし少数の顧客の設備投資に依存する。
- 強気: 粗利率 60% 超を維持。基本: 海外工場の希薄化(今後数年で 3〜4 ポイント)と循環で 50% 台後半。弱気: AI 投資の調整で稼働率が下がり 50% 台前半。台湾の地政学は別枠のリスク。
- 指標: 2nm の比率と歩留まり、粗利率、設備投資に対する FCF、他社工場での AI チップ量産。
- 根拠: https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm (2026-10-15)、https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/ (2026-10-27)

### 2.7 先端パッケージと検査・試験
- 希少なもの【事実】: CoWoS(TSMC の先端パッケージ方式)は 2026 年の月 13 万枚超から 2027 年目標の月 20 万枚へ(+54%)。最大 20% の値上げを検討との報道。試験時間は世代ごとに延びている(証券会社推計)。
- 変わること【推論】: チップの種類が増えれば検査と試験の品種も増える、という筋は通るが実証はない。
- 残る障壁: 能力不足は増設で解消する種類の希少性である。装置の小型株は集中が大きい(Camtek は中国 49%、ACM Research は中国本土 99.6%、Aehr は上位 2 社で 72.6%)。
- 交渉力の移る先: 当面は供給側、増設後は顧客側。
- 強気: 大型化と積層化で工程数が増え続ける。基本: 2027〜28 年に需給が緩み価格は平常化、数量は増える。弱気: 過剰能力。
- 指標: CoWoS の月産能力と価格、試験時間、パネル方式(2028 年頃)の立ち上げ。
- 根拠: 同 TrendForce News (2026-10-27)、https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm (2026-03-19)、https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm (2026-03-02)、https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm (2026-11-06)

### 2.8 HBM とメモリ
- 希少なもの【事実】: HBM(AI チップ用の積層メモリ)の売上シェアは SK hynix 50%(1 年前 64%)、Samsung 33%、Micron 18%。SK hynix の営業利益率は 79.7%。長期契約は 2027–28 年の能力の 50% 超を覆うが、価格は合意の範囲内で市況を反映する。
- 変わること【事実と推論】: カスタムチップも HBM4 を使うので、GPU か ASIC かには中立。一方 AWS の Trainium3SR は SRAM 中心で HBM を使わない(二次)。設計の自由度が上がると、最も高い部材を避ける設計が出てくる。
- 残る障壁: 3 社の寡占と積層の量産技術。ただしシェアは 1 年で 14 ポイント動いた。
- 交渉力の移る先: 現在はメモリ側(NVIDIA のコミットメント増の主因は複数年のメモリ調達)。
- 強気: 顧客別の仕様化で価格を維持。基本: 期間中に少なくとも 1 回の下降期。弱気: 過去型の急落(Micron は FY2022→FY2023 に売上 −49.5%、粗利率 45.2% → −9.1%)。
- 指標: HBM の契約価格、3 社のシェア、DRAM 契約価格、HBM を使わない推論チップの比率。
- 根拠: https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share (2026-09-02)、https://news.skhynix.com/en/q3-2026-business-results/ (2026-10-28)、https://news.lavx.hu/article/amazon-unveils-trainium3sr-trainium4-and-expanded-graviton5-lineup-at-re-invent-2026 (2026-12-05)、https://data.sec.gov/api/xbrl/companyfacts/CIK0000723125.json (2026-12-06 取得)

### 2.9 光接続
- 希少なもの【事実】: 現在の主力は差し込み型の光モジュール。AAOI は粗利率 28.2%、設備投資が売上の 1.8 倍、2026 年に増資枠を 4 本設定した。CPO(光部品をチップの近くに実装する方式)は 2027 年が「検証の年」、2028 年に 6,290 万個との予測(二次)。
- 変わること【判断】: チップの種類が増えるほど接続の規格と部品が重要になる。ただし組立て側の利益率は低く、利益はスイッチ用チップ、信号処理チップ(DSP)、レーザー、パッケージの側に寄る可能性が高い。
- 残る障壁: 顧客の認定、レーザーの内製、DSP の調達(AAOI は DSP 不足で出荷が制約、二次)。
- 交渉力の移る先: 部品の供給者とハイパースケーラー。
- 強気: CPO が予測どおり普及。基本: 普及は後ずれし、数量が増えても単価は下がる。弱気: 通信バブル型(北米通信会社の投資は 2000→2002 年に −66.7%、当事者発言)。
- 指標: CPO の量産認定、単価、粗利率、株式数の増加。
- 根拠: https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm (2026-11-05)、https://cryptobriefing.com/trendforce-cpo-npo-optical-engines-2028/ (2026-12-04)、https://www.lightreading.com/network-technology/kalkhoven-it-s-the-end-user-stupid- (2002-08-22)

### 2.10 電力・冷却設備
- 希少なもの【事実】: Vertiv は Q3 売上 +61%、受注 +100% 超、調整後営業利益率 25.2%(受注額は今後開示しない方針)。Eaton はデータセンター受注 +101%、受注残 $20B 超、増産 25 件中 18 件完了(説明会、二次)。
- 変わること【推論】: 電力が制約なら設置量は電力量で決まり、どのチップが勝っても需要は変わらない。効率の向上が総需要を増やすか減らすかは不明。
- 残る障壁: 納期、認証、保守網。ただし増産が進み、規制が需要を左右する(中間選挙後の建設規制懸念で VRT は 11/4 −12.9%、11/5 −14.0%)。
- 交渉力の移る先: 当面は供給側。
- 強気: 受注残の消化が続く。基本: 期間中に投資の小休止が 1 回(2019 年は +8%、2023 年は −7% の前例)。弱気: −30〜−65% の調整。
- 指標: 受注と納期、価格とコストの差、州の規制。
- 根拠: https://www.sec.gov/Archives/edgar/data/1674101/000162828026067893/vrt-20260930.htm (2026-10-28、受注の記述は同日の決算リリース)、https://www.sec.gov/Archives/edgar/data/0001551182/000155118226000037/etn09302026exhibit99.htm (2026-11-03)、https://stockanalysis.com/stocks/etn/transcripts/721435-q3-2026/ (2026-11-03)、https://data.sec.gov/api/xbrl/companyfacts/CIK0001652044.json (2026-12-06 取得)

### 2.11 クラウド・ネオクラウドの計算能力
- 希少なもの【事実】: 電力つきで稼働できる容量と資金。AWS の営業利益率は 38.7%、Google Cloud は 36.2%。AWS がネオクラウド(GPU 貸し専業の新興事業者)から借りた設備は利益率が約 3,500bp 低い(説明会、二次)。Amazon の直近 12 か月 FCF は −$42.4B、Alphabet は自社株買いを止めて増資している。
- 変わること: 自社チップで原価は下がる。削減分が利益率に残るか値下げに回るかの定量データはなく、不明。
- 残る障壁: 自社チップ、自社需要、資金調達力の組み合わせ。ネオクラウドは NVIDIA の保証や高金利の借入に依存する。
- 交渉力の移る先: 大口契約者(Anthropic の計算資源契約は総額約 $900.9B)に見えるが、その支払能力が連鎖全体の前提である。供給者 6 社は Anthropic の上場時に計 $25.0B の株を取得した(売り手が買い手に出資する循環)。OpenAI の年換算売上は約 $50B で横ばいと報じられた。
- 強気: 自社チップの原価低下を利益率に取り込む。基本: 競争で値下げが進み利益率は 30% 台前半、投資負担が続く。弱気: 大口契約者の支払不能で稼働率低下と減損。
- 指標: クラウドの利益率、FCF、契約条件の変更、契約者の売上成長。
- 根拠: https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx (2026-10-29)、https://s206.q4cdn.com/479360582/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf (2026-10-28)、https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm (2026-11-17)、https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html (2026-12-04)

## 3. 因果の連鎖と反論

1. **設計の費用と期間が下がる**【事実】一部の工程で短縮の申告がある。【推論】ただし設計費は配備額の 0.4% で、大口の買い手の制約ではない(§2.1)。
2. **カスタムチップが増える**【事実】2027 年の ASIC 出荷は北米 4 大クラウドで +85%、GPU は約 +30%(TrendForce、個数基準で金額基準は未確認)。【判断】原動力は AI 設計ではなく発注規模である。Meta の中止例は、AI 支援があっても自社チップが難しいことを示す。
3. **NVIDIA の利益率が下がる**【事実】Q4 の粗利率見通しは低下したが、原因の内訳は非開示。【判断】ASIC との競争が原因だという証拠はまだない。
4. **利益が物理的な制約に移る**【事実】値上げ報道と長期契約は現在の供給側優位を示す。【推論】ただし 2 種類を分ける必要がある。ASML の EUV 独占や TSMC の量産技術は構造的な障壁。HBM・パッケージ・電力機器・光モジュールの不足は増設で解消する循環的な希少性である。

**反論との突き合わせ**
- 同じ道具は既存企業も速くする: 妥当。EDA のエージェントは誰にでも売られ、NVIDIA も顧客である。設計 AI は下位と上位の差を縮めるが、順位を逆転させる根拠にはならない。
- ソフトの囲い込み: 最大手では既に崩れた。一般企業では検証費用が残る。評価は二分される。
- 物理的制約は循環する: 半導体売上は 39 年で 9 回縮小し、2026 年 1〜9 月の +122.9% は過去最大の年成長(+41.7%)の圏外にある(https://www.wsts.org/esraCMS/extension/media/f/WST/7849/WSTS-Historical-Billings-Report-Sep_2026.xlsx 2026 年 9 月版)。
- 大口契約者の交渉力: 強いが、支払能力は自社の売上成長と資金調達に依存する。
- 輸出規制と規制: 計算資源の遠隔利用を制限する規則が 11/19 に発効(https://www.federalregister.gov/documents/full_text/text/2026/11/19/2026-23529.txt)。ASML は対中規制強化法案が成立すれば 2028 年売上が予想比約 10% 減との試算がある(https://nltimes.nl/2026/11/30/analysts-asml-revenue-fall-10-percent-due-us-match-act 2026-11-30)。規制は中国の国産化を促し、長期には障壁を崩す側にも働く。

**筆者の主な結論と最強の反論**
- 結論 A【判断】: AI 設計が進んだ場合に最も確実に残るのは「正しさの保証」(サインオフ)と構造的な製造障壁である。反論: AI が検証も製造プロセス開発も自動化すれば両方とも薄れる。見方を変える証拠: 既存のサインオフを通さない先端チップの量産、または新規企業の先端量産。
- 結論 B【判断】: 利益の最大の移動先は装置や部材ではなく、需要と資金を持つ買い手である。反論: 買い手は巨額の固定契約を抱え、需要が鈍れば最も傷む。見方を変える証拠: 大口契約の減額や条件変更の連鎖。
- 結論 C【判断】: 不足による高利益率を恒久的と見てはいけない。反論: 電力と先端製造は増設に数年かかり、不足が長引く可能性がある。見方を変える証拠: 増設後も価格と利益率が 2 サイクル続けて維持されること。

## 4. 第1の問いへの回答: CUDA・EDA・装置に残る障壁

耐久性はすべて【判断】。

| 障壁 | 5 年 | 10 年 | 崩れたことを示す観測事象 |
|---|---|---|---|
| CUDA: 既存コードの資産 | 低〜中 | 低 | 第三者ベンチマークで移植の合格率が 95% 超かつ無言の失敗がほぼゼロ。一般企業が本番移行の費用と期間を公表 |
| CUDA: 学習用ライブラリと開発ツール | 中 | 低〜中 | 自社チップを持たない企業が最先端モデルを非 NVIDIA で学習(Anthropic と Google では既に実現) |
| NVIDIA: チップ間通信とラック一体設計 | 中〜高 | 中 | 主要な自社チップのラックが NVLink 以外を標準採用し、ネットワーキング売上が減少 |
| NVIDIA: 供給確保と資金力(CUDA の外) | 中〜高 | 中(両刃) | 部材の不足解消、またはコミットメントの減損計上 |
| EDA: サインオフと認証 | 高 | 中〜高 | ファウンドリが新規企業や AI 企業の検証フローを先端ノードで認証。3 社のツールを通さない量産 |
| EDA: 席数課金 | 中 | 低〜中 | 設計数が増えるのに受注残が伸びない。営業利益率が複数年低下 |
| EDA: 設計前半のツール | 低〜中 | 低 | AI 企業が設計エージェントを直接販売し、EDA は呼び出される部品になる |
| EDA: IP | 中〜高 | 中 | AI が生成したアナログ IP が先端ノードで量産実績を得る |
| 装置: EUV 露光(ASML) | 非常に高い | 高 | 中国の試作機が最初のウエハーを露光(現状は未達、§6-4)。国産 EUV でのチップ生産 |
| 装置: 液浸 DUV 露光 | 高 | 中 | 中国の国産機が年数十台規模に達する(2026 年は約 5 台、ASML は年約 130 台) |
| 装置: 検査・試験・洗浄の中小型 | 中 | 低〜中 | 大手が同じ工程に参入してシェアが動く。代替方式の採用(Aehr の経営陣自身が代替機を挙げている) |

補足【推論】: NVIDIA の強みの重心は、CUDA のコードから供給確保・システム・資金力へ既に移っている。対話は CUDA を 4 層に分けたが、この「CUDA の外」の層を扱っていない。装置の売上が循環で減ること(2009 年は −46%、検索要約のみ)は障壁の崩壊とは別の話である。

## 5. 対話の推論の評価

**妥当な点**
- 「高性能なチップを設計できることと、NVIDIA の事業を超えることは別」という区別。
- CUDA を層に分け、通信と運用実績を残りやすいとした点。
- 自社申告のベンチマークに独立検証がないと断った点。
- 設計受託の価格が下がり得るという指摘(Broadcom の粗利率見通しの低下と整合)。
- 製造技術も AI で加速するなら TSMC・ASML の優位も永久ではない、という留保。

**誤り、または誤解を招く点**
- AI 設計が「すでに現実」という表現。実態は設計前半の一部の支援である。
- 1.9 倍の公表月(8 月が正しい)。定格電力基準で 1 世代前との比較である点の説明不足。
- 「開発期間の短縮で新規参入が増える」。9 か月は Broadcom の基盤の上での一区間で、新規参入の実例は確認できない。
- 物理的な制約を持つ企業をまとめて「耐久性が高い」とした点。構造的な障壁と循環的な不足が混ざっている。「設計自動化への耐性」は利益の持続性と同じではない。
- Broadcom を「高い」、EDA 2 社を「中〜高」とした順序。利益率の面では設計受託のほうが露出が大きい【判断】。
- 「学習は NVIDIA に残りやすい」。提携先のチップを持つ企業では学習も移っている。
- 粗利益モデル(0.88 倍)。算術は正しいが、シェア 60% が相対値か絶対値かで符号が変わる(元のシェアが 85% なら 1.04 倍)。
- NVIDIA の CEO 辞任は 11/22 付の復職で古くなった。新たな論点は内部統制の欠陥と調査である。

**証明されていない点**
- AI による移植が乗り換え費用を実質的に消すか(無言の失敗が残る)。
- カスタム ASIC が総費用で NVIDIA より安いか(第三者の比較がない)。
- 自社チップの原価低下が利益率に残るか。
- EDA の課金移行の純効果。
- チップの多様化が検査・試験の小型株の利益を増やすか。
- NVIDIA の粗利率低下の原因。
- 金額基準での ASIC の比率。

## 6. 追加で確認した事実(2026-12-06 に取得)

1. Cadence 2026 年 Q3(一次、開封): 売上 $1.633B(前年 $1.339B)、GAAP 営業利益率 26.2%(前年 31.8%)、non-GAAP 44.1%(前年 47.6%)、受注残 $8.2B、12 か月内に認識される残存履行義務 $4.2B、通期売上見通し $6.387–6.417B、「more than 100 active customer engagements」。https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm (2026-10-26)
2. Synopsys のエージェント課金(二次、開封): 「the monetization model itself remains in development」「Synopsys expects no 2026 revenue contribution from its integrated AI solutions」。50 倍などの数値は「vendor-published engagement results from a pre-GA product」。https://futurumgroup.com/insights/synopsys-autopilot-aims-to-consolidate-chip-design-around-one-stack/ (2026-09-28)
3. Synopsys Investor Day(二次、開封。会社資料は未開封): 「mid-teens revenue CAGR through fiscal 2030」「an approximately 50% non-GAAP operating margin objective by fiscal 2030」。Amazon との契約は「per-unit royalties layered on top as designs reach production」。OpenAI と共同のモデルは「subscription, consumption, and outcome-based revenue share」。「None of the new streams contributes materially to fiscal 2027」。https://futurumgroup.com/?p=96308 (2026-10-02)
4. 中国の露光装置(二次、開封): EUV 試作機は「generates EUV photons but hasn't yet exposed a wafer」。政府目標は 2028 年のチップ生産で、Reuters の情報源は 2030 年が現実的とする。国産の液浸 DUV は「around five systems planned for this year and roughly 20 in 2027」、ASML は年「roughly 130」。重要部品の多くは日本からの輸入。光源は約 100W(ASML の量産機は約 600W)。https://www.tomshardware.com/tech-industry/semiconductors/chinese-chipmaking-tool-roadmap-examined (2026-08-04)
5. Meta の学習用チップ中止(The Information の報道を伝える二次、開封): 「Meta scrapped its most advanced in-house AI training chip due to design challenges and is shifting to a simpler version」。https://dataconomy.com/2026/02/27/meta-scraps-advanced-ai-training-chip-after-design-roadblocks/ (2026-02-27)
6. NVIDIA の Hugging Face 買収(一次、開封): 「approximately $11.9 billion purchase price」、従業員向け「up to approximately $1.0 billion」、「expected to close in the first half of 2027」、「keep Hugging Face's platform open」。https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000078/nvda-20260902.htm (報告日 2026-09-02)。司法省が照会との報道は検索要約のみで未開封: https://news.bgov.com/mergers-and-acquisitions/doj-inquires-about-nvidias-hugging-face-deal-reuters-says (2026-10-28)
7. Meta が Google の TPU を借りる契約(検索要約のみ、両社の確認なし): https://siliconangle.com/2026/02/26/google-meta-reportedly-strike-new-multibillion-dollar-ai-chip-deal/ (2026-02-26)。本文の論拠には使っていない。
8. SEMI の装置販売予測(検索要約のみ): 2026 年 $165.9B(+23.2%)、2028 年 $229.5B。SEMI のページは HTTP 403、転載サイトは JavaScript の確認画面で、どちらも回避していない。数値は未確認として扱い、本文の論拠には使っていない。https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-forecast-to-reach-a-record-229-billion-dollars-in-2028-semi-reports

**不明のまま残る点**: AI 主導設計チップの第三者測定。カスタムチップと GPU の総費用の比較。金額基準の ASIC 比率。EDA のエージェント課金の単価。AI が製造プロセス開発を速める定量的な効果。NVIDIA の粗利率低下の要因別内訳。NVLink Fusion の売上規模。
