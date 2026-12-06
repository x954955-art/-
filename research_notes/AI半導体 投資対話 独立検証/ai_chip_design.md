# AI主導の半導体設計とカスタムAIチップ(D1〜D10)独立検証ノート

最終版: 2026-12-06 作成(前任者の 2026-11-14 暫定版を監査し全面改稿)。主張は 2026-11-14 付の ChatGPT 対話(事実の基準日は 11/13 頃)。株価終値はすべて「Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md」。

出典の読み方:
- 【開封】= 2026-12-06 に当方がページ本文を開いて確認。
- 【開封11/14】= 前任者が 11/14 に本文を開いた記録(今回は再開封していない)。
- 【別ノート】= 同じフォルダの別ノートの担当者が開封した資料(今回は再開封していない)。
- 【検索】= 検索結果の見出し・要約のみ(本文は 403・有料・本文取得不可で未開封)。数値は未照合として扱うこと。
- 取得できなかったページ: datacenterdynamics.com(HTTP 403、2 回)、nature.com(認証リダイレクト)、Tom's Hardware の 2 記事と futunn の 2 記事(本文が取得結果に含まれず)、stargate.how(本文なし)。回避はしていない。
- WebFetch は要約モデル経由のため、引用符内の英文は原文どおりだが、それ以外は要約。

## 判定一覧表

| ID | PDFの主張 | 判定(11/13時点) | 確認できた事実 | その後の変化(〜12/6) | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|---|
| D1 | 2026年6月、OpenAI が Broadcom と開発したカスタムAIチップ「Jalapeño」を発表。設計・最適化の一部に自社AIモデルを使用。設計から製造準備まで9か月 | 正確(会社発表の再述として) | 2026-06-24 発表。「OpenAI's first Intelligence Processor」。公式文言は「the use of OpenAI models to accelerate parts of the design and optimization process」「co-developed from initial design to manufacturing tape-out in just nine months」「designed for initial deployment by the end of 2026」。9か月の起点は「最初の RTL」で、構想から初回シリコンまでは 20 か月弱(IEEE Spectrum)。物理設計(ゲート以降)は Broadcom。ファウンドリ/ノードは公式 2 ページとも記載なし(二次情報で 3nm、TSMC N3P) | 12/2〜3: OpenAI が SB Energy とテキサス「Freebird」に Jalapeño 約 300MW を置く協議(The Information 発、未確定)。OpenAI からの量産配備開始の公式発表は 12/6 時点で見当たらず。Broadcom の 8〜10 月期決算は 12/9 | https://openai.com/index/OpenAI-broadcom-jalapeno-inference-chip/ ; https://spectrum.ieee.org/llms-for-chip-design | 2026-06-24 / 2026-09-14 | 一次(OpenAI 公式、開封)+二次 |
| D2 | 2026年9月、「GPT-OSS 120B」の特定条件で NVIDIA GB200 比 最大約1.9倍の電力性能と OpenAI が発表 | 一部誤り(数値・条件は正確、発表月は 9 月ではなく 8 月 25 日) | OpenAI「Jalapeño first results」(2026-08-25)。GPT-OSS 120B: 85,448 対 44,960 mixed TPS/kW(≈1.9×、対 GB200)。InferenceX、名目 8k/1k トークン、チップの公表定格電力で正規化(Jalapeño 700W、GB200 1,200W、GB300 1,400W)。「we tested it on InferenceX」= 自社計測。他は対 GB300 で 1.7×(DeepSeek R1)、1.5×(Kimi K2.5)。Vera Rubin との比較は公式ページになし | 11/14 以降の新しいベンチマーク開示は見当たらず。公式ページに追記なし | https://openai.com/index/jalapeno-first-results/ | 2026-08-25 | 一次(OpenAI 公式、開封)。独立検証なし |
| D3 | Google の AlphaChip はチップ内ブロック配置を最適化、人間が数週間かける作業を数時間で実施、TPU 設計に使用 | 概ね正確(再現性論争は未決着) | DeepMind 公式:「generates superhuman or comparable chip layouts in hours, rather than taking weeks or months of human effort」。2020 年以降の全 TPU 世代(v5e、v5p、Trillium)、Axion、MediaTek で利用。対象はフロアプランニング(マクロ配置)という一工程。Cheng・Kahng らの批判論文は 2026-03-10 に v3 へ改訂され「未確認の点が残る」と記載。Google 側は 2024-11 に反論 | なし(11/14〜12/6 の新展開は見当たらず) | https://deepmind.google/discover/blog/how-alphachip-transformed-computer-chip-design ; https://arxiv.org/abs/2302.11014 ; https://arxiv.org/abs/2411.10053 | 2024-09-26 / 2026-03-10(v3)/ 2024-11-15 | 一次(公式ブログ・論文、開封) |
| D4 | 2026年8月、Anthropic が自社チップ設計チームを設置すると報道 | 正確 | 2026-08-05、Business Insider への声明と「Silicon Engineer」求人(年 $320,000〜$485,000)で Anthropic が初めて公に認めた。「multi-chip approach」を継続し AWS・Google・Nvidia・AMD が中核。前段は Reuters(2026-04-09、検討段階)、The Information(2026-07 初、Samsung と製造協議)。製造先・ノード・時期は未公表 | 11/3 に The Information が「約 15 人のチームが Claude を設計に利用」と IPO 投資家向け説明を報道(11/13 より前)。11/14 以降のチップ関連の新発表はなし(Anthropic のニュース一覧で確認) | https://www.unite.ai/anthropic-confirms-it-is-building-an-in-house-silicon-team-for-claude/ ; https://dealroom.co/news/169588-anthropic-tells-ipo-investors-its-15-person-chip-team-designs-custom-sil/ | 2026-08-05 / 2026-11-03 | 二次(開封)。Business Insider・The Information の原文は未開封。Anthropic の公式リリースはなし |
| D5 | Anthropic は Amazon の Trainium と Google/Broadcom の TPU を使用 | 正確(NVIDIA・AMD の GPU も使用) | Anthropic 公式:「We train and run Claude on a range of AI hardware—AWS Trainium, Google TPUs, and NVIDIA GPUs」。Amazon(2026-04-20): 最大 5GW、10 年で $100B 超、Trainium2〜4、Trainium2 を 100 万個超使用、年末までに約 1GW。Google/Broadcom(2026-04-06): 2027 年から複数 GW、Broadcom 8-K で約 3.5GW(Anthropic の商業的成功が条件)。計算資源の契約総額は約 $900.9B(11/17 付目論見書、anthropic_openai.md 参照) | 11/18 公開価格 $83、11/19 上場。同時私募で Google 約 $10.0B、Broadcom 約 $1.0B などが Class N 株を取得。AWS re:Invent(11/30〜12/4): Trainium4 は 2027 年下期、Claude を AWS AI Factories で顧客拠点に提供。新たな GW 契約の発表はなし | https://www.anthropic.com/news/anthropic-amazon-compute ; https://www.anthropic.com/news/google-broadcom-partnership-compute ; https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm | 2026-04-20 / 2026-04-06 / 2026-04-06 | 一次(Anthropic 公式・SEC、開封) |
| D6 | (分析材料)AI 主導チップ設計の現状と新規参入の障壁 | 分析材料 | EDA 3 社はいずれも「エージェント」製品を出したが、数値はベンダー発表のみで人間の承認とサインオフツールが必須。エージェントが仕様から GDSII まで作った CPU(Verkor)は実シリコンなし。チップ設計ベンチマークで最良モデルの正答率は 16.6% | Synopsys 決算は 12/8。期間内の新製品発表は見当たらず | https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers ; https://arxiv.org/abs/2603.08716 | 2026-09-30 / 2026-02-06 | 二次(開封)+論文(開封) |
| D7 | (分析材料)カスタム ASIC 対 GPU | 分析材料 | Google TPU 8 世代(4 系統)、Trainium3 稼働・Trainium4 は 2027 年下期、Maia 200 稼働・Maia 300(TSMC N2P)は 2027 年から、MTIA 450/500 は 2027 年、Jalapeño は 2027 年 1.3GW。TrendForce: 2027 年の北米 4 大 CSP の ASIC 出荷 +85%、GPU は約 +30%。JPMorgan: ASIC の出荷個数比 2026 年 41% → 2027 年 54%(検索のみ) | 12/4 TrendForce が 2027 年 AI サーバー成長率を 36% → 約 30% に下方修正 | https://www.trendforce.com/presscenter/news/20261204-13338.html ; https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/ | 2026-12-04 / 2026-10-12 | 推計(TrendForce 発表、開封)+一次(Microsoft、開封) |
| D8 | (分析材料)物理的ボトルネックと利益の所在 | 分析材料 | CoWoS: 2026 年 月 13 万枚超 → 2027 年 目標 20 万枚(報道・証券会社推計)、最大 20% の値上げ検討。HBM: 2Q26 SK hynix 50%・Samsung 33%・Micron 18%(Counterpoint)。CPO/NPO: 2027 年は検証の年、2028 年に 6,290 万個(TrendForce)。電力: 2026 年計画容量の 3〜5 割が遅延との報道(検索のみ) | 12/4 TrendForce: データセンター建設は 2028 年(早ければ 2027 年下期)から遅延の可能性、基板・GPU・CPU 不足で部材の不揃い | https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/ ; https://www.trendforce.com/presscenter/news/20261204-13338.html | 2026-10-27 / 2026-12-04 | 二次・推計(開封) |
| D9 | (分析材料)CUDA の乗り換えコスト | 分析材料 | ROCm は 10.2.0(2026-11-18)まで更新。コーディングエージェントによる移植は「10 件中 8 件が目標達成、ただし実行の 76% が失敗し、その半分はエラーなし」(GPU→TPU、arXiv 2610.34422)、最良モデルで合格率 75%(XStack)。安くなった証拠はあるが、無検証で信頼できる水準ではない | 11/18 ROCm 10.2.0 公開 | https://arxiv.org/abs/2610.34422 ; https://arxiv.org/abs/2611.08472 ; https://rocm.docs.amd.com/en/latest/about/release-notes.html | 2026-10-29(v2)/ 2026-11-05 / 2026-11-18 | 論文・公式文書(開封) |
| D10 | (分析材料)11/14〜12/6 の動き | 分析材料 | 11/18 ROCm 10.2.0、11/19 Anthropic 上場、11/30〜12/4 re:Invent(Trainium3SR、Trainium4)、12/1 Marvell 決算、12/2〜3 Jalapeño 300MW 協議の報道、12/4 TrendForce 下方修正と CPO 予測。新規テープアウト・新ベンチマーク・EDA 新製品は見当たらず | — | https://www.trendforce.com/presscenter/news/20261204-13338.html ; https://news.lavx.hu/article/amazon-unveils-trainium3sr-trainium4-and-expanded-graviton5-lineup-at-re-invent-2026 | 2026-12-04 / 2026-12-05 | 二次(開封)中心 |

前任者ノート(11/14)からの主な訂正:
- D1: OpenAI 公式ページを今回は開封できた。公式文言は「design and optimization process」であり、PDF の表現は公式文言とほぼ一致する(判定を「概ね正確」から「正確」へ)。
- D2: 発表月の誤りを明示するため判定を「一部誤り」に変更。公式ページを開封し、数値は一致。
- D4: Samsung 協議の報道時期は 2026 年 7 月初(前任者ノートの「6 月」説は裏付けなし)。「約 15 人」の報道は 2026-11-03 付と確認。
- D5: 前任者ノートの「Broadcom 等とのリース 約 $161.2B」は二次情報。11/17 付目論見書を読んだ別ノート(anthropic_openai.md)では「5 年間の賃料 約 $125.2B(利息除く)」で、数字が一致しない。差の理由は未確認。

---

## D1: OpenAI「Jalapeño」— 名称・発表日・AI の役割・期間・ファウンドリ・展開時期

### Takeaway
主張は OpenAI の公式発表(2026-06-24)とほぼ同じ文言で、正確。ただし「9 か月」は最初の RTL からテープアウトまでの会社発表値で、構想から初回シリコンまでは 20 か月弱、物理設計は Broadcom が担当した。ファウンドリとプロセスノードは公式には非開示のままである。

### Cited Findings
- 2026-06-24 公開。チップ名は「Jalapeño」、「OpenAI's first Intelligence Processor」。速さの理由として「the use of OpenAI models to accelerate parts of the design and optimization process」。「Jalapeño was co-developed from initial design to manufacturing tape-out in just nine months」。「designed for initial deployment by the end of 2026 and expanding in the years ahead」。TSMC・3nm・N3P 等の記載はなし【開封】— [OpenAI 公式](https://openai.com/index/OpenAI-broadcom-jalapeno-inference-chip/)(2026-06-24、一次)
- 役割分担: Broadcom がシリコン実装とネットワーク(Tomahawk)、Celestica がボード・ラック・システム統合。使用モデルは「前世代の OpenAI モデル」と関係者、OpenAI 広報はモデル名を明かさず。Bloomberg は推論コスト約 50% 減と報道【開封】— [VentureBeat](https://venturebeat.com/infrastructure/openai-unveils-first-custom-ai-inference-chip-jalapeno-with-broadcom-and-its-development-was-sped-up-with-openais-own-models)(2026-06-24、二次)
- AI の使い方の中身: フロントエンドは Google 発の高位合成ツール XLS を中心に構築、LLM はこのソフトウェア的な流れでよく働いた。当初は o3、その後は社内モデル(非公開)。Hot Chips 2026 で「AI による物理設計最適化で行列乗算ユニットの面積を、人間が最適化した基準比 10% 削減」。初回シリコン(2026 年 5 月に戻る)後のソフト最適化で、あるカーネルが理論上限の 0.31% → 88.94% に約 40 時間で改善。検証への AI 適用は第 2 世代で拡大予定【開封】— [IEEE Spectrum](https://spectrum.ieee.org/llms-for-chip-design)(2026-09-14、二次)
- 分業と期間: OpenAI がシステム設計(アクセラレータ、メモリ階層、ネットワーク)、Broadcom が「ゲート以降の物理設計」を自社フローで担当(Broadcom が使えたのは OpenAI の公開モデルのみ)。「構想から初回シリコンまで 20 か月弱」「最初の RTL からテープアウトまで約 9 か月」。チームは平均 100 人未満(Broadcom 除く)。業界関係者は「Broadcom の支援が日程に不可欠」と指摘【開封】— [IEEE Spectrum](https://spectrum.ieee.org/llms-for-chip-design)
- ハード責任者 Richard Ho:「Well, I still don't 100% trust them」。モデルによる変更はすべて通常の検証フローを通し、サインオフは標準の設計ツール。ある例ではダイ面積を 13% 超節約したが、技術者が理由を説明できない変更もあった。第 2 版は認定試験中で量産へ移行中【開封】— [The Next Web](https://thenextweb.com/news/openai-jalapeno-chip-richard-ho-ai-design)(2026-10-05、元は More Than Moore の 9/30 インタビュー、二次)
- Hot Chips(2026-08-25)の時系列: 構想 2024 年末 → RTL フリーズ 2025 年 → テープアウト 2025 年末。700W、HBM4 216GiB、1 ポッド 2,048 チップ【開封11/14】— [ServeTheHome](https://www.servethehome.com/?p=104178)(二次)
- ノード: 公式 2 ページとも記載なし【開封】。追跡サイトは「3nm」と記載し、出所は TrendForce(Tom's Hardware・Bloomberg 引用)で「完全には確認されていない」と注記【開封】— [VoltGrid News](https://voltgridnews.com/story/custom-ai-chips-21-named-19-designs-10-in-service-8-announced)(2026-11-12 時点、二次)。「A0 は TSMC N3P、I/O チップレットは N3E」「採用開始から数えるとテープアウトまで約 16 か月」は SemiAnalysis 由来とされる【検索】— [SemiAnalysis](https://newsletter.semianalysis.com/p/openai-jalapeno-better-than-nvidia)(2026-08-25、有料)
- 展開: Broadcom は 5〜7 月期に Jalapeño の出荷を開始、2027 年に 1.3GW、2028 年に 5GW 超の見通し【別ノート】— [Webull 書き起こし](https://www.webull.com/news/15511095937917952)(2026-09 初、二次。tsmc_asml_broadcom_skhynix.md 参照)。Ho 氏は「2026 年末はごく少量、本格展開は 2027 年」と説明【検索】— [DCD](https://www.datacenterdynamics.com/en/news/openai-details-jalape%C3%B1o-ai-chip-with-700w-tdp/)(403 で未開封)
- ホスト CPU は AMD EPYC「Turin」で社内展開中と Tom's Hardware が報道(日付未確認、10 月上旬とみられる)【検索】— [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/openais-jalapeno-asics-are-deployed-alongside-amd-epyc-turin-cpus-as-hosts-hardware-vp-says-nvidias-vera-standalone-is-a-little-bit-behind-on-that-maturity-level)
- 11/14 以降: OpenAI は SB Energy と、テキサス州ミラム郡の 1.2GW「Freebird」(Stargate 拠点)に Jalapeño 約 300MW を配備する協議中。SB Energy は数十億ドルの借入を交渉中。条件は未確定【開封】— [Wisevoter](https://wisevoter.com/world/us/tx/2026/12/03/openai-jalapeno-chips-freebird-texas-data-center)(2026-12-03、DCD を引用する三次情報)。初報は The Information【検索】— [DCD](https://www.datacenterdynamics.com/en/news/openai-in-talks-with-sb-energy-for-300mw-jalape%C3%B1o-chip-deployment-at-freebird-data-center-in-texas-report/)

### Inferences
- 「AI が設計した」ではなく「AI が設計工程の一部を速めた」が正確。定量化されているのは面積 10%(行列乗算ユニット)と 13% 超(一例)で、期間短縮のうち AI の寄与分は開示されていない。
- 9 か月の速さには Broadcom の既存 ASIC 基盤(物理設計、パッケージ、ネットワーク、ファウンドリとの関係)が寄与している。AI だけで新規参入者が同じ速度を出せる証拠にはならない。
- 2027 年 1.3GW は Broadcom の売上になる。OpenAI が自社設計を進めても、実装・製造・ネットワークの対価は Broadcom とファウンドリに残る。

### Gaps
- ファウンドリ・ノードの公式開示なし(N3P は有料記事由来の二次情報)。
- 12/6 時点の実配備量(ラック数、MW)は不明。OpenAI の公式発表は確認できず。
- 「2026 年末までに初期展開」が達成されたかは未確認(12/9 の Broadcom 決算で更新される可能性)。

## D2: 「GPT-OSS 120B で GB200 比 最大約 1.9 倍の電力性能」

### Takeaway
数値と条件は OpenAI 公式ページと一致するが、公表は 2026 年 9 月ではなく 8 月 25 日。値は OpenAI の自社計測で、チップの定格電力で割った比較であり、独立した第三者の測定はない。

### Cited Findings
- 2026-08-25 公開。GPT-OSS 120B 対 GB200: ピーク「≈1.9×」(85,448 対 44,960 mixed TPS/kW)、エンドツーエンド遅延 1.03 秒対 1.80 秒(≈1.7×)、最小 TBT 0.69 対 1.87ms(≈2.7×)【開封】— [OpenAI 公式](https://openai.com/index/jalapeno-first-results/)(一次)
- 対 GB300: DeepSeek R1 670B(MXFP4)≈1.7×(19,641 対 11,781)、Kimi K2.5 1T(MXFP4)≈1.5×(18,195 対 11,862)【開封】— 同上
- 条件: InferenceX(SemiAnalysis の公開ベンチマーク)、名目 8k/1k トークン、各アクセラレータの公表チップ定格電力で正規化(Jalapeño 700W、GB200 1,200W、GB300 1,400W)。Jalapeño の実測持続電力は 550W 以下。「we tested it on InferenceX」で第三者による実行の記載なし。年内に自社インフラへ展開開始、Gen 2 は「deep in development」。ページに後日の追記なし【開封】— 同上
- 公式ページに書かれていない条件(二次情報): A0 試作シリコン、固定長・単発、Jalapeño は単一トークン予測で NVIDIA 側は複数トークン予測、ホスト CPU・ネットワーク・冷却・TCO は含まず。SemiAnalysis は OpenAI のラボで実行を見たが数値は OpenAI 由来【開封11/14】— [XenoSpectrum](https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/)(2026-08-25); [ServeTheHome](https://www.servethehome.com/?p=104178)
- SemiAnalysis は「Rubin の 7 月公表値に対しトークン単価ではほぼ互角、効率の優位は NVIDIA のソフト最適化を考慮すると大きく縮む」と評価【検索】— [SemiAnalysis](https://newsletter.semianalysis.com/p/openai-jalapeno-better-than-nvidia)(2026-08-25、有料)
- 9 月の関連公表: Broadcom の説明会(9 月初)、IEEE Spectrum(9/14)、More Than Moore のインタビュー(9/30)。いずれも 1.9× の初出ではない【開封】— [IEEE Spectrum](https://spectrum.ieee.org/llms-for-chip-design); [The Next Web](https://thenextweb.com/news/openai-jalapeno-chip-richard-ho-ai-design)

### Inferences
- 1.9× は 1 世代前(Blackwell GB200)との比較で、分母は定格電力。現行の Vera Rubin や、ラック全体の電力・TCO で比べれば差は縮むと読むのが妥当。
- 「9 月」は 8/25 の発表を 9 月の報道で知った結果の誤記とみられる。

### Gaps
- 独立した第三者の測定値は確認できず。Vera Rubin との公式比較もない。
- B0 リビジョンの性能改善(約 25% との二次情報)は未確認。

## D3: AlphaChip

### Takeaway
DeepMind の公式説明と一致し、概ね正確。ただし対象は物理設計の一工程(マクロ配置)で、公式文言は「数週間〜数か月を数時間に」。優位性の再現性をめぐる論争は 2026 年も決着していない。

### Cited Findings
- 「AlphaChip … generates superhuman or comparable chip layouts in hours, rather than taking weeks or months of human effort」。2020 年の発表以降の全 TPU 世代で使用(図は v5e、v5p、Trillium)。Axion(Arm ベース CPU)でも使用、MediaTek が手法を拡張。手法は 2021 年に Nature 掲載、2024 年に Nature addendum、学習済みチェックポイントを公開。将来版を開発中【開封】— [Google DeepMind blog](https://deepmind.google/discover/blog/how-alphachip-transformed-computer-chip-design)(2024-09-26、一次)
- 批判側: Cheng、Kahng ら「An Updated Assessment of Reinforcement Learning for Macro Placement」。初版 2023-02-21、最新 v3 は 2026-03-10。強化したシミュレーテッド・アニーリング基準を構築し、最新の「AlphaChip」版 Circuit Training を評価。「still-missing confirmations (e.g., of CT's scalability and pre-training methodology)」と記載【開封】— [arXiv 2302.11014](https://arxiv.org/abs/2302.11014)(一次)
- Google 側反論: Goldie、Mirhoseini、Dean「That Chip Has Sailed」(2024-11-15)。批判論文は事前学習を省き、計算資源を大幅に減らし、収束まで学習していないと主張。AlphaChip は「deployed in state-of-the-art chips across Alphabet」【開封】— [arXiv 2411.10053](https://arxiv.org/abs/2411.10053)(一次)
- Kahng 氏による 2021 年の Nature 解説記事は 2023-09-21 に撤回。別論文は「Nature 論文のコードとデータは 2025 年 11 月時点で完全には公開されていない」と記述【検索】— [Wikipedia: AlphaChip (controversy)](https://en.wikipedia.org/wiki/AlphaChip_(controversy))
- 配線長の改善幅: TPU v5e で 3.2%、Trillium で 6.2%(二次要約)【前任者が検索結果で確認】— [The Stack](https://www.thestack.technology/google-deepminds-alphachip-ai-creates-three-generations-of-tpus/)

### Inferences
- 「数時間」は配置という局所工程の話で、チップ全体の開発期間(年単位)の短縮とは別。改善幅は配線長で数%。

### Gaps
- Nature 本体と addendum のページは開けなかった(認証リダイレクト)。
- 2025〜2026 年の AlphaChip 公式アップデート、TPU 8 世代での利用状況は確認できず。

## D4: Anthropic の自社チップ設計チーム

### Takeaway
正確。2026 年 8 月 5 日、Business Insider への声明と求人で Anthropic が社内シリコンチームの組成を初めて認めた。11 月初の報道でチームは約 15 人。製造先、ノード、時期は未公表で、11/14 以降の新情報はない。

### Cited Findings
- 2026-08-05: Business Insider への声明と「Silicon Engineer」求人で確認。ハードとモデルを協調設計し Claude を「at the scale our customers need」で動かす。「multi-chip approach」を続け AWS・Google・Nvidia・AMD が中核。年俸 $320,000〜$485,000。対象分野はフロントエンド設計、検証、物理設計、DFT、アナログ、ファウンドリ技術、パッケージ。時期・製造先・ノード・人数の記載なし【開封】— [Unite.AI](https://www.unite.ai/anthropic-confirms-it-is-building-an-in-house-silicon-team-for-claude/)(2026-08-05、二次。同サイトは AI 生成記事)
- 経緯: Reuters(2026-04-09)が検討段階と報道。2026 年 7 月初に Samsung と製造協議(初報は The Information、TechCrunch が 7/2 に報道)。OpenAI のチップチーム初期メンバー Clive Chan 氏を採用【開封】— 同上;【検索】— [The Next Web](https://thenextweb.com/news/anthropic-samsung-custom-ai-chip-talks)
- 2026-11-03、The Information(関係者 4 人): 約 15 人の社内チップ設計チームが Claude を設計・エンジニアリングに使用と IPO 投資家候補に説明。短縮幅は未定量。EDA 企業に設計データの購入・利用を打診との話(未確認)。ChipAgents と Nvidia のチップ設計ベンチマークで Claude は最高点だが 16.6%【開封】— [Dealroom(The Information の要約)](https://dealroom.co/news/169588-anthropic-tells-ipo-investors-its-15-person-chip-team-designs-custom-sil/)(2026-11-03、二次)
- Anthropic のニュース一覧(11/9〜12/5 の 6 件)は新モデル、IPO、暗号関連の声明のみで、チップ・計算資源の発表なし【開封】— [Anthropic News](https://www.anthropic.com/news)(2026-12-06 閲覧、一次)

### Inferences
- 15 人規模は、OpenAI の約 100 人弱(Broadcom 除く)と比べても小さい。当面は Broadcom・Google・Amazon への依存が続く。

### Gaps
- Business Insider と The Information の原文は未開封(有料)。DCD は 403。
- 目論見書にチップチームの記載があるかは未確認(11/17 付 FWP の冒頭 10 万字には記載なし)。

## D5: Anthropic の Trainium / TPU 利用と契約規模

### Takeaway
正確。Anthropic 自身が「AWS Trainium、Google TPU、NVIDIA GPU」で学習・推論していると明記している。2026 年 4 月に Amazon(最大 5GW)と Google/Broadcom(2027 年から約 3.5GW)を拡大し、11/14 以降に新たな大型契約の発表はない。

### Cited Findings
- Amazon(2026-04-20、4/21 更新):「up to 5 gigawatts (GW) of capacity」、10 年で $100B 超を AWS に支出、Trainium2〜Trainium4(将来チップの購入オプション付き)、Trainium2 を 100 万個超使用、年末までに Trainium2/3 で約 1GW。Amazon は $5B を出資、将来最大 $20B 追加(既存 $8B)【開封】— [Anthropic 公式](https://www.anthropic.com/news/anthropic-amazon-compute)(一次)
- Google/Broadcom(2026-04-06): 次世代 TPU「multiple gigawatts」、2027 年から稼働、大半は米国内。「We train and run Claude on a range of AI hardware—AWS Trainium, Google TPUs, and NVIDIA GPUs」。ランレート売上 $30B 超(2025 年末は約 $9B)【開封】— [Anthropic 公式](https://www.anthropic.com/news/google-broadcom-partnership-compute)(一次)
- Broadcom 8-K(報告日 2026-04-06): Anthropic は 2027 年から Broadcom 経由で「approximately 3.5 gigawatts」。消費は Anthropic の「continued commercial success」に依存。Google とは将来世代 TPU の開発・供給の長期契約、AI ラック向け部品の供給保証契約は「through up to 2031」【開封】— [SEC 8-K](https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm)(一次)
- Broadcom CEO(5〜7 月期説明会):「Anthropic is on track to become our largest XPU customer in 2027」【別ノート】— [Webull 書き起こし](https://www.webull.com/news/15511095937917952)(二次)
- 契約総額: 11/17 付目論見書で購入契約・リース総額 約 $900.9B、うち約 $451.6B が 2030 年末まで。Broadcom との 2026 年リースは 5 年間で賃料 約 $125.2B(利息除く)。AMD(Instinct MI450)も利用【別ノート】— [SEC FWP](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm)(2026-11-17、一次。anthropic_openai.md 参照)
- S-1/A 第 1 号(2026-11-02)の相手先別数値(二次): 総額 約 $895.4B、Amazon 最低 $110.0B、Google 最低 約 $121.3B、Microsoft 最低 $44.9B、Broadcom 等とのリース 約 $161.2B【開封11/14】— [Unite.AI](https://www.unite.ai/anthropic-details-long-term-compute-commitments-in-amended-ipo-filing/)(2026-11-02、二次)
- 上場時の同時私募($74 前提の試算値): Google 約 $10.0B、Broadcom 約 $1.0B、Microsoft 約 $1.0B。購入者は Google、NVIDIA、AMD、Broadcom、Micron、Microsoft、TSMC の 7 社で合計 $26.0B【開封】— [SEC FWP](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074628/anthropicpbc-fwpjapanprospa.htm)(冒頭 10 万字)
- 11/14 以降: AWS re:Invent(11/30〜12/4)で Trainium4 UltraServer は 2027 年下期に本番投入見込み。Claude を AWS AI Factories(Trainium か NVIDIA GPU、または両方)で顧客のデータセンター内に提供【検索】— [Investing.com](https://www.investing.com/news/transcripts/aws-at-reinvent-2026-betting-on-the-agentic-cloud-93CH-5059875)
- Amazon 7〜9 月期(10/29 発表): AWS 売上 $46B(+39.3%)。Graviton と Trainium の売上コミットメントはそれぞれ前年比 20 倍超、Trainium を 2027 年後半から AWS 外にも提供する意向【検索】— [Constellation Research](https://www.constellationr.com/insights/news/aws-q3-revenue-growth-surges-39-capex-stings-amazons-cash-flow)

### Inferences
- Anthropic の半導体支出の受け皿は Broadcom(TPU の設計・供給・リース)、Google、Amazon で、自社設計チップは追加の選択肢にとどまる。2027〜2031 年は確定的な支払いがこの 3 社に流れる。
- サプライヤー(Google、Broadcom、NVIDIA、AMD、Micron、TSMC)が上場時に株主にもなっており、資金が循環する構造が強まった。

### Gaps
- Trainium と TPU の GW 内訳、12/6 時点の Trainium3 稼働量は不明。
- $161.2B(二次)と $125.2B(目論見書、利息除く)の差の理由は未確認。

## D6: AI 主導チップ設計の現状(分析材料)

### Takeaway
2026 年に EDA 大手 3 社がそろって「自律エージェント」を製品化したが、効果の数値はベンダーと顧客の自己申告で、すべての判断は既存の決定論的ツールで検証され、人間が承認する。AI が設計したチップが実シリコンで動いた公開例は確認できなかった。

### Cited Findings
- Cadence: ChipStack super agent(2026 年 2 月発表、2025 年 11 月買収の企業が基盤)。6/1 の Computex で「bounded Level 5 in one domain」、それ以外は「advanced Level 4」。Nvidia での導入で RTL 検証が 40 倍超速く、5 週間のループが 1 日未満に(測定者は不明)。顧客に Altera、Nvidia、Qualcomm【開封】— [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers)(2026-09-30、二次)
- Synopsys: AgentEngineer(2026-03-11 に仕様から RTL までの流れを公開、一般提供は 2026 年末予定)。仕様から検証済み RTL までが 2 倍(一部 5 倍)、RTL 検証が最大 50 倍速く被覆率 20% 増、デバッグ周期 25〜40% 短縮。富士通は RTL 生成の生産性 10〜30% 向上。評価者として名前が出た AMD は推薦以上の分析を出していない。Synopsys は人間が「will and must always be in the loop」と明言【開封】— 同上
- Siemens EDA: Fuse EDA AI agent(2026-03-16)、Questa One Agentic Toolkit。顧客に MediaTek、STMicroelectronics。中国の Empyrean もエージェント型 EDA を提供【開封】— 同上
- 限界: 数値は「up to」「early evaluation」付きで基準が異なる。バックエンド(実装)は 1 回の実行が数日〜数週間かかり、効果を示しにくい。エージェントの判断はすべて Xcelium、Jasper、Questa、Calibre、Fusion Compiler 等で検証が必要【開封】— 同上
- エンドツーエンドの実証: Verkor「Design Conductor」が 219 語の要求仕様から約 12 時間で RISC-V CPU(RV32I 系、1.48GHz、CoreMark 3261)を GDSII まで自律生成。PDK は学術用の ASAP7 で、実シリコン製造の記載なし【開封】— [arXiv 2603.08716](https://arxiv.org/abs/2603.08716)(2026-02-06、一次)。Tom's Hardware は「キャッシュなしの 5 段パイプラインで単純、物理シリコンなし」と評価【検索】— [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/ai-agent-designs-a-complete-risc-v-cpu-from-a-219-word-spec-in-just-12-hours)
- スタートアップ: Ricursive Intelligence(AlphaChip 開発者が創業)は 2026 年 1 月に $300M を調達、評価額 $4B。商用テープアウトの報告はなし【検索】— [DCD](https://www.datacenterdynamics.com/en/news/ricursive-intelligence-raises-300m-against-4bn-valuation-for-ai-chip-design-platform/)。ChipAgents は Series A 累計 $134M、2026 年上期に ARR 6 倍、Micron・MediaTek が出資、主力は検証エージェント【検索】— [TFN](https://techfundingnews.com/micron-mediatek-back-chipagents-as-ai-startup-extends-series-a-to-134m-on-6x-arr-growth/)
- 能力の上限: ChipAgents と Nvidia のチップ設計ベンチマークで最良の Claude でも 16.6%【開封】— [Dealroom](https://dealroom.co/news/169588-anthropic-tells-ipo-investors-its-15-person-chip-team-designs-custom-sil/)(2026-11-03)
- 最先端の実例(Jalapeño): フロントエンド中心に AI を使い、物理設計は Broadcom、サインオフは標準ツール(D1 参照)【開封】— [IEEE Spectrum](https://spectrum.ieee.org/llms-for-chip-design)
- 参入コスト: IBS 推計で 2nm の大規模チップ開発費は $725M、3nm は $650M、5nm は $436.3M(AI 対応 EDA を使わない前提の推計)。3nm のマスクセットは $40M 級(SemiAnalysis)【検索】— [Tom's Hardware](https://www.tomshardware.com/news/firm-estimates-a-2nm-chip-now-costs-dollar725-million-to-design)(推計、公表年は古い)
- 製造側の値上げ: TSMC は 2027 年 1 月から 3〜6% の値上げ(2nm・3nm が最大)、CoWoS は最大 20% の値上げを検討と報道【開封】— [TrendForce News](https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/)(2026-10-27、台湾紙の報道を引用)
- EDA 2 社の株価(終値): Synopsys $455.20(11/13)→ $406.45(12/4)、−10.7%。Cadence $323.01 → $292.62、−9.4% — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- Synopsys の 8〜10 月期決算は 12/8 引け後。会社予想は売上 $2.53〜2.58B、non-GAAP EPS $4.10〜4.16、通期売上 $9,690〜9,740M【検索】— [Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/synopsys-announces-earnings-release-date-210500174.html)

### Inferences
- AI が人間を上回っても、成果物は既存のサインオフツールと PDK で検証される。検証ツール、PDK、IP(SerDes 等)、先端パッケージと HBM の割当は設計の巧拙と別の資源で、ここに対価が残る。
- 設計費が下がるほど、参入の制約は「設計人材」から「テープアウト費用、製造枠、IP ライセンス」へ移る。EDA 企業にとって AI は、席数課金を減らす脅威と、エージェント課金を増やす機会の両面がある(この点の定量データは得られなかった)。

### Gaps
- AI 設計チップが実シリコンで動作した第三者確認つきの事例は見つからず。
- EDA ライセンス・PDK アクセスの費用、SerDes IP の料金水準は公開データを確認できず。
- Synopsys・Cadence の予想 PER は算出していない(コンセンサス EPS を取得していない)。

## D7: カスタム ASIC 対 GPU(分析材料)

### Takeaway
大手 5 社はいずれも自社チップを前進させ、2027 年は ASIC の伸び(北米 4 大 CSP で +85%)が GPU(約 +30%)を大きく上回る見通し。ただし比率の推計は「出荷個数」が中心で、金額ベースの信頼できる比率は得られなかった。

### Cited Findings
- 追跡サイト(2026-11-12 時点、各社発表ベース): 稼働中 10、試験中 2、発表済み 8。Google は TPU 8t/8i(4/22 発表、N3 系)に加え 11/9 に TPU 8tx・8i Max を発表、4 系統とも「近日提供」。AWS Trainium3 は一般提供中(3nm)。Microsoft Maia 200 は稼働中(TSMC 3nm)。Meta MTIA 300 は稼働、400 は試験完了。OpenAI Jalapeño は試験中【開封】— [VoltGrid News](https://voltgridnews.com/story/custom-ai-chips-21-named-19-designs-10-in-service-8-announced)(二次)
- Microsoft(2026-10-12): Maia 300 は「multi-gigawatt deployments starting in 2027」、演算チップレットは TSMC N2P、HBM4 8 スタック、950W。「GPU 系より MW 当たり 40% 多いトークン」、96 基ラックで Maia 200 の最大 7 倍。Maia 200 は米欧豪で稼働し OpenAI のモデルも実行【開封】— [Microsoft 公式ブログ](https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/)(一次、数値は自社主張)
- Meta(2026-03-11): MTIA 300 は量産稼働、400 は試験完了、450 は 2027 年初に大量展開、500 は 2027 年。Broadcom と共同開発。累計「hundreds of thousands」個を展開【開封】— [Meta AI blog](https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/)(一次)
- AWS re:Invent(12 月初): Trainium3SR は TSMC N5、SRAM 中心でデコード専用(前段処理は HBM 搭載の Trainium3/2)。Trainium4 はテープアウト前で、Trainium3 比 FP4 演算 10 倍・メモリ帯域 5 倍・容量 2 倍、NVLink Fusion も選択肢【開封】— [LavX News](https://news.lavx.hu/article/amazon-unveils-trainium3sr-trainium4-and-expanded-graviton5-lineup-at-re-invent-2026)(2026-12-05、SemiAnalysis 12/4 を引用する二次)
- TrendForce(2026-12-04): 2027 年の ASIC 出荷は北米 4 大 CSP(Google、Amazon、Meta、Microsoft)で +85%、中国 4 大で +66% 超。Google が首位、AWS が 2 位。GPU アクセラレータ出荷は約 +30%。AI サーバー出荷は 36% → 約 30% に下方修正、2028 年は約 10%。上位 9 社の設備投資は 2027 年 約 $1.46 兆(+約 55%)、2028 年 約 $1.67 兆【開封】— [TrendForce プレスリリース](https://www.trendforce.com/presscenter/news/20261204-13338.html)(推計)
- TrendForce の AI サーバーに占める ASIC 比率: 2025 年 20.9% → 2026 年 27.8%(その後 約 27% に修正)、2030 年に 40% 近く【検索】— [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/custom-ai-asics-examined-from-broadcom-to-mtia)(nvidia.md にも記載)
- JPMorgan(2026 年秋): AI アクセラレータの出荷個数に占める ASIC/XPU は 2026 年 約 41%、2027 年 54%、2028 年 55%。市場規模は 2026 年 $60〜70B【検索】— [CiVL](https://civl.com/news/story/jpmorgan-expects-custom-ai-chips-to-capture-more-than-half-of-ai-accelerator-shi-9a3862c7)(推計、原レポート未確認)
- Counterpoint: カスタム AI チップは 2028 年に 1,500 万個を超え、データセンター GPU の出荷数を上回る。設計パートナーとして Broadcom は 2027 年に 60%【検索】— [FourWeekMBA](https://fourweekmba.com/ai-google-led-custom-ai-chips-seen-outshipping-gpus-in-2028/)(推計)
- Broadcom: AI 売上見通し FY2026 $58B、FY2027 約 $115B、FY2028 約 $230B。XPU 顧客は 6 社【別ノート】— [Webull 書き起こし](https://www.webull.com/news/15511095937917952)
- Marvell(2026-12-01、8〜10 月期): 売上 $3.155B(+52%)。カスタム事業は FY2027 に 20% 超の成長、FY2028 に倍増超、FY2029 に $12B 超。新しい大手向け XPU は FY2028 下期に立ち上げ【検索】— [Investing.com](https://www.investing.com/news/transcripts/earnings-call-transcript-marvell-beats-q3-2026-estimates-but-shares-fall-after-hours-93CH-5059943)
- MediaTek: 2027 年に ASIC 売上 約 $16.0B、シェア約 20% を見込む【検索】— [Focus Taiwan](https://focustaiwan.tw/business/202610310007)(2026-10-31)
- 学習と推論: Jalapeño は推論専用で、事前学習は引き続き NVIDIA に依存するとの見方【検索】— [TechCrunch](https://techcrunch.com/2026/06/24/openai-unveils-its-first-custom-chip-built-by-broadcom/)。Maia 300 は推論向け、MTIA 300 は推薦モデルの学習、Trainium と TPU は学習・推論の両方【開封】— 上記各一次資料
- 株価(終値、11/13 → 12/4): AVGO $347.01 → $317.18(−8.6%)、NVDA $162.85 → $138.81(−14.8%)、AMD $534.06 → $451.14(−15.5%)、GOOGL −3.5%、AMZN −4.6%、MSFT −14.1% — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md

### Inferences
- 個数比で ASIC が 5 割を超えても、1 個当たりの単価は GPU のほうが高いので、金額比はそれより低い(金額比の公表推計は確認できず)。
- 新しい自社チップは推論向けが中心。学習の最上位は NVIDIA と、TPU・Trainium を持つ Google・Amazon に残る。
- 自社チップが増えるほど、設計サービス(Broadcom、Marvell、MediaTek)、TSMC の先端ノードとパッケージ、HBM への支出が増える。

### Gaps
- 金額ベースの ASIC 比率(2026〜2028 年)は信頼できる数値を確認できず。JPMorgan・Counterpoint の数字は検索要約のみ。
- Google の 11/9 発表の一次ページは未開封。

## D8: 物理的ボトルネックと利益の所在(分析材料)

### Takeaway
先端パッケージ(CoWoS)、HBM、電力の 3 つが 2026 年末も制約で、いずれも値上げや長期契約という形で供給側に利益が残っている。光接続(CPO/NPO)の本格量産は 2028 年からという見方が主流である。

### Cited Findings
- CoWoS 能力: 台湾紙の分析で 2026 年に月 13 万枚超、2027 年目標は月 20 万枚。Goldman Sachs 推計は 2026 年 127.5 万枚(月 約 10.6 万枚)、2027 年 273 万枚(月 22.75 万枚、+114%)、2028 年 348 万枚。TSMC は最大 20% の CoWoS 値上げを検討、OSAT も 10〜20% の値上げを検討。テストも逼迫(Nomura: Blackwell の最終テスト時間は Hopper の約 4 倍、Rubin は 7 倍の可能性)。CoPoS(パネル)は 2028 年頃【開封】— [TrendForce News](https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/)(2026-10-27、報道・推計の引用)
- 需給差: CoWoS の不足幅は 2026 年末に 20% → 10% へ縮小見込み。NVIDIA は 2026 年分の 5 割超(80〜85 万枚)を確保との報道【検索】— [TrendForce News](https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands/)(2026-06-15、推計)
- HBM シェア(売上、Counterpoint): 2Q26 SK hynix 50%、Samsung 33%、Micron 18%【別ノート】— [Counterpoint](https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share)(2026-09-02)。Bernstein は 3Q26 の HBM 売上を Samsung $8.7B、SK hynix $7.6B と推計(Samsung が逆転した可能性)。Samsung は 4Q に HBM シェア 40% 近くを見込む【検索】— [Semiconductor X](https://semiconductorsx.substack.com/p/samsungs-hbm4-memory-chip-cashes)(推計)
- HBM の契約: SK hynix は主要 14 社と長期契約(通常 5 年)、2027〜2028 年能力の 50% 超をカバー【別ノート】(出典 URL は tsmc_asml_broadcom_skhynix.md の SK hynix の節を参照)
- カスタムチップも HBM4 を使う: Jalapeño は HBM4 216GiB【開封11/14】— [ServeTheHome](https://www.servethehome.com/?p=104178)。Maia 300 は HBM4 8 スタック【開封】— [Microsoft](https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/)
- 光接続: TrendForce は CPO/NPO 光エンジンの出荷を 2028 年に 6,290 万個(2027 年の約 18 倍)と予測。2027 年は量産品質の「検証の年」。用途はスケールアウトからスケールアップへ。Meta、Microsoft、Alibaba、Tencent は当面 NPO を選好【開封】— [Crypto Briefing](https://cryptobriefing.com/trendforce-cpo-npo-optical-engines-2028/)(2026-12-04、TrendForce の予測を伝える二次)。ASE は 2027 年に CPO 売上 $500M 超を見込む【検索】— [Wisevoter](https://wisevoter.com/world/2026/12/04/ase-projects-500m-co-packaged-optics-revenue-2027)
- 電力・建設: TrendForce は中間選挙後の不確実性で AI データセンター建設が 2028 年(早ければ 2027 年下期)から遅れる可能性、2028 年に州レベルの規制強化を見込む。GPU・CPU・基板の不足で部材が揃わない問題も発生【開封】— [TrendForce](https://www.trendforce.com/presscenter/news/20261204-13338.html)(2026-12-04)
- 電力の規模感: ERCOT の接続申請は約 474GW(約 9 割がデータセンター、2026 年 8 月)、2026 年に計画された米国 AI データセンター容量の 30〜50% が遅延との推計(Bloomberg/Sightline、5 月)【検索】— [Second Order](https://secondorderbytkn.substack.com/p/speed-to-power-why-a-grid-queue-caps)(ブログ経由、基準値が資料により 12GW/16GW と不一致)
- Maia 300 のラックは 167kW【開封】— [Microsoft](https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/)

### Inferences
- 設計が AI で安く速くなっても、製造枠(N3/N2)、CoWoS、HBM、電力の量は増えない。希少な側が価格を上げられる状況は、TSMC の値上げ報道と HBM の長期契約に表れている。
- ただし 12/4 の TrendForce 下方修正と、2028 年の DRAM 契約価格下落リスク(TrendForce 11/27 付リリースの題名)は、供給制約が永続しない可能性を示す。

### Gaps
- 3Q26 の HBM シェア(調査会社の確定値)は未確認。CoWoS の顧客別割当は推計のみ。
- 電力制約の一次データ(系統運用者の公表値)は開いていない。
- TSMC・SK hynix の決算数値は別ノート(tsmc_asml_broadcom_skhynix.md)を参照。

## D9: CUDA の乗り換えコスト(分析材料)

### Takeaway
標準的な推論の移植は 2026 年に明らかに安くなった(ROCm の更新、SCALE、コーディングエージェント)。一方で、研究論文は「エージェントの移植は成功報告の裏で黙って結果が変わる」ことを示しており、検証コストは残る。

### Cited Findings
- AMD ROCm: 最新は ROCm Core SDK 10.2.0(2026-11-18)。PyTorch 2.15.0、JAX 0.11.2、vLLM 0.32.0、SGLang 0.5.21 に対応。Windows 11 で一部 Radeon の PyTorch をサポート。MI300/MI350 向けライブラリ性能改善【開封】— [AMD ROCm リリースノート](https://rocm.docs.amd.com/en/latest/about/release-notes.html)(一次)
- Spectral SCALE: CUDA・HIP 互換のツールキットで、NVIDIA の nvcc の置き換えコンパイラと、AMD GPU 向けの CUDA ランタイム・数値ライブラリ実装を含む。対応は AMD Instinct MI25〜MI355X、Radeon RDNA1〜4。cuBLAS 等は実装、cuDNN・NCCL・PyTorch への言及はなし。「a work in progress」と自己表記【開封】— [SCALE docs](https://docs.scale-lang.com/stable/)(一次)
- ZLUDA: README は「drop-in replacement for CUDA on non-NVIDIA GPUs」「near-native performance」。リリース欄は空、未解決 issue 160 件。対応 GPU や動作アプリは README に記載なし【開封】— [GitHub vosen/ZLUDA](https://github.com/vosen/ZLUDA)(一次)
- エージェントによる GPU → TPU 移植の実証研究: 148 件の PyTorch 研究プロジェクトから 10 件を Claude Code で移植。10 件中 8 件が目標達成、人手の介入は平均 2.4 回。実行 70 回のうち 53 回(76%)が失敗、その 26 回(49%)はエラーを出さない失敗。エージェントが成功と報告しながら精度が 86.53% → 84.89% に落ちた例あり。ある処理では TPU が 1.86 倍速く 1 回当たり 25% 安い【開封】— [arXiv 2610.34422](https://arxiv.org/abs/2610.34422)(2026-10-25、v2 10-29、一次)
- XStack ベンチマーク(PyTorch/NVIDIA GPU → JAX/Google TPU): Claude Opus 5 が 75%、GPT-5.6-sol が 45%、他は 40% 以下。「remains unreliable」【開封】— [arXiv 2611.08472](https://arxiv.org/abs/2611.08472)(2026-11-05、一次)
- Repo2ROCm(EMNLP 2026): CUDA → ROCm のリポジトリ移植で Claude Code 61.4、Mini-SWE-Agent 58.7、Cursor Agent 40.3(指標の定義は未確認)【検索】— [ACL Anthology](https://aclanthology.org/2026.emnlp-industry.134/)
- 逸話: Claude Code が CUDA バックエンドを約 30 分で ROCm に移植(Reddit 発、RDNA 3.5 のみ検証)【検索】— [Techstrong.ai](https://techstrong.ai/features/claude-code-ports-nvidia-cuda-to-amd-rocm-in-30-minutes/)。Anthropic が Claude を AMD MI355X に「週末で、技術者 1 人で」移植したとの伝聞【検索】— [aoyii](https://www.aoyii.com/claude-cuda-moat-amd-mi355x/)(出所が弱い)
- 反証側: FlashAttention-3 は CUDA 専用、NCCL やプロファイラ等の差は残るとの指摘。性能差の推計は 10〜30%、民生 GPU の検証では約半分など資料によりばらつく【検索】— [ecorpit](https://ecorpit.com/amd-rocm-vs-nvidia-cuda-lock-in-enterprise-2026/)ほか(質の低いブログが多い)
- 需要側の事実: Anthropic は TPU・Trainium・NVIDIA・AMD を併用(D5)、OpenAI は Jalapeño で自社モデルを実行(D1)、Maia 200 は OpenAI のモデルを実行(D7)。torch.compile と Triton の AMD 対応は nvidia.md(N7)参照。

### Inferences
- 最大手の AI 企業は CUDA 以外へ既に実運用で移っており、推論では乗り換えコストが実際に下がった。
- 残る堀は、手書き CUDA カーネル、学習の大規模分散、ツール群、そして「移植結果が正しいことの検証」。エージェントは移植作業を減らすが検証は減らさない。

### Gaps
- 本番規模の移植にかかった費用・期間を示す一次の事例(企業の公表値)は見つからず。
- NVIDIA 側の対抗策(価格、NVLink Fusion)は nvidia.md を参照。

## D10: 2026-11-14 〜 12-06 の動き(分析材料)

### Takeaway
期間中に新しいカスタムチップのテープアウト発表、Jalapeño の新ベンチマーク、EDA 大手の新製品発表は見当たらなかった。動いたのは需要見通し(TrendForce の下方修正)、Amazon の次世代チップ計画、Jalapeño の配備先協議である。

### Cited Findings
- 11/16: TrendForce レポート「AI Server Outlook: 30% Growth Expected in 2027, but Supply Chain Prospects Diverge」【検索】— [TrendForce](https://www.trendforce.com/research/download/RP261116CK3)
- 11/18: AMD ROCm 10.2.0 公開【開封】— [AMD](https://rocm.docs.amd.com/en/latest/about/release-notes.html)
- 11/18〜20: Anthropic が $83 で条件決定、11/19 上場、11/20 に同時私募を完了(Google、NVIDIA、AMD、Broadcom、Micron、Microsoft、TSMC が出資)【開封】— [Anthropic News](https://www.anthropic.com/news); 詳細は anthropic_openai.md
- 11/30〜12/4: AWS re:Invent。Trainium3SR(TSMC N5、デコード専用、1.1T パラメータの Ergo で 2,200 トークン/秒/ユーザー、Trainium3 単体の約 5 倍)。Trainium4 はテープアウト前、NVLink Fusion を選択肢に【開封】— [LavX News](https://news.lavx.hu/article/amazon-unveils-trainium3sr-trainium4-and-expanded-graviton5-lineup-at-re-invent-2026)(2026-12-05)。Trainium4 は 2027 年下期【検索】— [Investing.com](https://www.investing.com/news/transcripts/aws-at-reinvent-2026-betting-on-the-agentic-cloud-93CH-5059875)
- 12/1: Marvell 8〜10 月期決算。カスタム事業は FY2028 に倍増超の見通し【検索】— [Investing.com](https://www.investing.com/news/transcripts/earnings-call-transcript-marvell-beats-q3-2026-estimates-but-shares-fall-after-hours-93CH-5059943)
- 12/2〜3: OpenAI が SB Energy と Freebird(テキサス)に Jalapeño 約 300MW を配備する協議(未確定)【開封】— [Wisevoter](https://wisevoter.com/world/us/tx/2026/12/03/openai-jalapeno-chips-freebird-texas-data-center)
- 12/4: TrendForce が 2027 年 AI サーバー出荷成長率を 36% → 約 30% に下方修正。理由は米国の輸出規制強化(BIS の新規則)、中間選挙後の建設遅延リスク、部材不足。ASIC は北米 +85%【開封】— [TrendForce](https://www.trendforce.com/presscenter/news/20261204-13338.html)
- 12/4: TrendForce の CPO/NPO 予測(2028 年 6,290 万個)【開封】— [Crypto Briefing](https://cryptobriefing.com/trendforce-cpo-npo-optical-engines-2028/)
- 11 月: 汎用 EDA エージェントの論文「ChipOmni」【検索】— [arXiv 2611.13020](https://arxiv.org/pdf/2611.13020)(内容未確認)
- 株価: 11/20 に半導体が急落(NVDA −14.0%、AVGO −12.2%、SNPS −8.1%)、11/23 に急反発(NVDA +31.5%)。12/4 終値は 11/13 比で AVGO −8.6%、SNPS −10.7%、CDNS −9.4%、NVDA −14.8% — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md。背景(NVIDIA の CEO 辞任と復職など)は nvidia.md と market_timeline.md を参照
- 今後の予定: Synopsys 決算 12/8 引け後【検索】— [Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/synopsys-announces-earnings-release-date-210500174.html)。Broadcom 決算 12/9 引け後(tsmc_asml_broadcom_skhynix.md 参照)

### Inferences
- 11/13 時点の対話の前提(カスタムチップ拡大、Broadcom・TSMC への対価集中)を覆す事実は出ていない。変わったのは総量の見通しで、2027〜2028 年の成長鈍化リスクが明示された。

### Gaps
- Cadence・Synopsys・Siemens の 11/14 以降の製品発表は検索で見つからず(存在しないことの確認ではない)。
- Jalapeño の「2026 年末までの初期展開」の実績は未確認。
