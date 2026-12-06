# AI主導の半導体設計・カスタムAIチップ(D1〜D9)検証ノート

調査日: 2026-11-14。(作業中 — D1〜D5 は一次確認済み、D6〜D9 は追記中)

注記(アクセス制約): openai.com と datacenterdynamics.com は取得ツールで HTTP 403、SEC EDGAR の S-1/A 本文は容量超過(10MB超)で本文を開けなかった。これらは「検索結果で確認(未開封)」と明示し、内容は実際に開いた二次情報で裏取りした。

## 検証サマリー表

| ID | PDFの主張 | 判定 | 確認できた事実 | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|
| D1 | 2026年6月、OpenAIがBroadcomと開発したカスタムAIチップ「Jalapeño」を発表。設計・最適化の一部に自社AIモデルを使用。設計から製造準備まで9か月 | 概ね正確 | 2026-06-24 発表。名称 Jalapeño(OpenAI初の "Intelligence Processor"、LLM推論専用ASIC)。OpenAI=設計、Broadcom=シリコン実装とネットワーク(Tomahawk)、Celestica=ボード/ラック。「OpenAI's own models helped speed up parts of the design process」(一部のみ。どの工程かは非開示)。「initial design → manufacturing tape-out」9か月(=テープアウトまで。Hot Chips資料では「initial RTL→tapeout 約9か月」、構想は2024年末。SemiAnalysisは16か月と記載との二次要約あり)。ファウンドリ/ノードは公式発表に記載なし(二次情報で TSMC 3nm級/N3P)。2026年末までに初期展開予定、量産立ち上げは2027年(SemiAnalysis経由) | 一次: https://openai.com/index/OpenAI-broadcom-jalapeno-inference-chip/ (検索結果で確認、本文403)/二次(開封): https://the-decoder.com/openai-and-broadcom-unveil-jalapeno-a-custom-chip-built-for-llm-inference/ ; https://www.servethehome.com/?p=104178 | 2026-06-24(発表)/2026-08-25(Hot Chips) | 一次(未開封)+二次(開封) |
| D2 | 2026年9月、「GPT-OSS 120B」の特定条件で NVIDIA GB200 比 最大約1.9倍の電力性能とOpenAIが発表 | 概ね正確(数値は正確、月は誤り=8月25日) | OpenAI の "Jalapeño first results" と Hot Chips 2026 講演は 2026-08-25。GPT-OSS 120B: 85,448 vs 44,960 mixed TPS/kW(約1.9x、対GB200)。条件: InferenceX、入力8K/出力1Kトークンの固定長・単発、パッケージ定格TDPで正規化(Jalapeño 700W / GB200 1,200W / GB300 1,400W)、A0試作シリコン、ホストCPU・ネットワーク・冷却・TCOは含まず。他モデルは対GB300で1.7x(DeepSeek R1)・1.5x(Kimi K2.5)。数値はOpenAI自社計測(SemiAnalysisはラボで立会い確認のみ)。Vera Rubin は比較表に含まれず | 一次: https://openai.com/index/jalapeno-first-results/ (検索結果で確認、本文403)/二次(開封): https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/ ; https://www.servethehome.com/?p=104178 | 2026-08-25 | 一次(未開封)+二次(開封) |
| D3 | Google の AlphaChip はチップ内ブロック配置を最適化、人間が数週間かける作業を数時間で実施、TPU設計に使用 | 概ね正確(ただし学術的な再現性論争あり) | DeepMind公式: 「generates superhuman or comparable chip layouts in hours, rather than taking weeks or months of human effort」。2020年の発表以降、全世代のTPU(v5e, v5p, Trillium)で使用、Axion CPUやMediaTekでも利用。対象は「マクロ配置(floorplanning)」という物理設計の一工程。Cheng/Kahng ら(arXiv 2302.11014)と Markov は再現不能・SAや人手に劣ると批判。Googleは "That Chip Has Sailed"(arXiv 2411.10053)で反論、Nature は調査後に Editor's note を外し addendum を掲載 | https://deepmind.google/discover/blog/how-alphachip-transformed-computer-chip-design ; https://arxiv.org/html/2302.11014v3 ; https://arxiv.org/html/2411.10053v1 | 2024-09-26(blog)/2023-02初版(批判論文)/2024-11(反論) | 一次(公式blog・論文) |
| D4 | 2026年8月、Anthropic が自社チップ設計チームを設置すると報道 | 正確 | 2026-08-05、Business Insider 初報に対し Anthropic 広報が「custom silicon team」組成を公式に認めた(「multi-chip approach の最新ステップ」)。求人は年俸 $320,000〜$485,000、"shipped silicon" 経験者。前段: Reuters(2026年4月)が検討を報道、The Information(2026年6〜7月)が Samsung との製造協議を報道。その後 The Information が「約15人のチームが Claude を設計に使用」とIPO投資家向け説明を報道。製造委託先・ノード・時期は未公表 | https://thenextweb.com/news/anthropic-in-house-chip-team-custom-silicon-claude ; https://www.datacenterdynamics.com/en/news/anthropic-publicly-confirms-its-putting-together-an-in-house-chip-design-team/ (403・未開封) | 2026-08-05 | 二次(開封)。Anthropic公式リリースは見当たらず(広報コメントのみ) |
| D5 | Anthropic は Amazon の Trainium と Google/Broadcom の TPU を使用 | 正確 | Anthropic公式: 「AWS Trainium, Google TPUs, and NVIDIA GPUs」で学習・推論(NVIDIAも使用、報道ではAMDも)。Amazon: 2026-04-20 最大5GW、10年で$100B超(S-1/Aでは2026年5月〜2036年4月に最低$110.0B)、Trainium2が100万個超稼働、2026年末までにTrainium2/3で約1GW。Google/Broadcom: 2025-10-23 最大100万個のTPU・2026年に1GW超、2026-04-06「multiple gigawatts」を2027年から(Broadcom 8-Kで約3.5GW)。S-1/A(2026-11-02): Googleに最低約$121.3B(2026年4月〜2033年7月)、Broadcom等とのリース約$161.2B、Microsoftに最低$44.9B、総額約$895.4B | https://www.anthropic.com/news/anthropic-amazon-compute ; https://www.anthropic.com/news/google-broadcom-partnership-compute ; https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0002130357&type=S-1 ; https://www.unite.ai/anthropic-details-long-term-compute-commitments-in-amended-ipo-filing/ | 2026-04-20 / 2026-04-06 / 2026-11-02 | 一次(Anthropic公式・EDGAR索引)+二次(S-1/Aの数値) |
| D6〜D9 | (分析用エビデンス) | — | 下記各節(追記中) | — | — | — |

---

# AI主導の半導体設計とカスタムAIチップ

## D1: OpenAI「Jalapeño」— 名称・発表日・AIの役割・期間・ファウンドリ・展開時期

### Takeaway
主張はほぼ事実。2026年6月24日に OpenAI と Broadcom が推論専用ASIC「Jalapeño」を発表し、「自社モデルが設計工程の一部を高速化」「初期設計からテープアウトまで9か月」と会社が述べている。ただし AI が担った範囲は「一部」とだけ開示され定量情報はなく、9か月は起点の取り方に依存(構想は2024年末)、ファウンドリ/ノードは公式には非開示。

### Cited Findings
- 2026-06-24、OpenAI と Broadcom が Jalapeño を発表。OpenAI 初の "Intelligence Processor"(LLM推論用カスタムアクセラレータ)。役割分担は OpenAI=チップ設計、Broadcom=シリコン実装・ネットワーク(Tomahawk)、Celestica=ボード/ラック/システム統合 — [The Decoder, 2026-06-24](https://the-decoder.com/openai-and-broadcom-unveil-jalapeno-a-custom-chip-built-for-llm-inference/)(二次・開封)。一次の所在: [OpenAI 公式](https://openai.com/index/OpenAI-broadcom-jalapeno-inference-chip/)(検索結果で確認、本文は403で未取得)
- AI の関与: 「OpenAI's own models helped speed up parts of the design process」。これ以上の詳細(どの工程か、どの程度か)は記事・発表とも示していない — [The Decoder](https://the-decoder.com/openai-and-broadcom-unveil-jalapeno-a-custom-chip-built-for-llm-inference/)
- 期間: 設計からテープアウトまで9か月。OpenAI は「高性能半導体で自社が知る限り最速のASIC開発サイクル」と主張 — [The Decoder](https://the-decoder.com/openai-and-broadcom-unveil-jalapeno-a-custom-chip-built-for-llm-inference/)
- Hot Chips 2026(2026-08-25)での時系列: アーキテクチャ構想 2024年末 → RTLフリーズ 2025年 → テープアウト 2025年末 → 2026年初に Codex 稼働。「initial RTL から tapeout まで約9か月」 — [ServeTheHome, 2026-08-25](https://www.servethehome.com/?p=104178)(二次・開封、講演のライブ記録)
- 仕様(Hot Chips スライド由来): 700W パッケージ、HBM4 216GiB・15.4TB/s、13.4 PFLOP/s(MXFP4)、2,048チップ構成、Broadcom Tomahawk6 による2階層Clos — [ServeTheHome](https://www.servethehome.com/?p=104178)
- 展開: Broadcom CEO Hock Tan は 2026年末に Microsoft 等とギガワット規模で初回展開と発言。Broadcom が Microsoft に初期分の40%購入保証を求めたとの報道あり(reportedly) — [The Decoder](https://the-decoder.com/openai-and-broadcom-unveil-jalapeno-a-custom-chip-built-for-llm-inference/)
- 8月時点でも「2026年末までに自社インフラへ展開開始」計画、試作(A0)は量産認定中。Gen 2 は本格開発中、Gen 3 は方向性策定中。SemiAnalysis によれば約25%電力性能を改善した B0 リビジョンが生産中で、量産は2027年に立ち上がる — [XenoSpectrum, 2026-08-25](https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/)(二次・開封)
- 背景: 2025年10月の OpenAI–Broadcom 10GW カスタムアクセラレータ契約(ラック展開は2026年下期開始、2029年末完了目標。発表時点の契約状態は term sheet) — [XenoSpectrum](https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/)
- ファウンドリ/ノード: The Decoder(6/24)・ServeTheHome(8/25)・XenoSpectrum(8/25)のいずれも「記載なし」。検索結果の要約レベルでは「TSMC の3nm級」「SemiAnalysis は TSMC N3P・16か月でテープアウトと記述」との二次情報がある(SemiAnalysis 原文は有料で未確認) — [SemiAnalysis "OpenAI Jalapeño: Better Than Nvidia Blackwell", 2026-08-25](https://newsletter.semianalysis.com/p/openai-jalapeno-better-than-nvidia)(検索結果で確認・未開封)

### Inferences
- PDFの「製造準備まで9か月」は「テープアウト(製造データの引き渡し)まで9か月」と読むのが正確。構想(2024年末)から初期展開(2026年末)までは約2年で、「9か月でチップが完成した」わけではない。
- 「AIが設計した」ではなく「AIが設計工程の一部を高速化した」が会社自身の表現。実装(物理設計)は Broadcom が担っており、AIによる期間短縮と Broadcom の既存ASIC設計基盤の寄与は切り分けられない。

### Gaps
- OpenAI 公式ブログ本文(403)を直接開けていないため、公式文面の逐語確認は二次情報経由。
- ファウンドリ・プロセスノードの公式開示は確認できず(TSMC N3P は SemiAnalysis 由来の二次要約のみ)。
- 「9か月」と「16か月」の差の理由(起点の違いと推測されるが未確認)。

## D2: 「GPT-OSS 120B で GB200 比 最大約1.9倍の電力性能」

### Takeaway
数値と条件は事実だが、公表は2026年9月ではなく8月25日(Hot Chips 2026 講演と OpenAI ブログ "Jalapeño first results")。値は OpenAI 自社計測・定格TDP正規化・試作シリコン・固定長単発ワークロードという限定条件付きで、独立検証はない。

### Cited Findings
- GPT-OSS 120B: ピーク 85,448 vs 44,960 mixed TPS/kW(約1.9x、対 GB200)、E2Eレイテンシ 1.03秒 vs 1.80秒。DeepSeek R1: 19,641 vs 11,781(約1.7x、対 GB300)。Kimi K2.5: 18,195 vs 11,862(約1.5x、対 GB300) — [XenoSpectrum, 2026-08-25](https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/)
- 条件: SemiAnalysis の公開ベンチマーク InferenceX、公開モデル3種、名目 入力8,000/出力1,000トークンの固定長・単発。Jalapeño は single-token prediction、NVIDIA側は multi-token prediction — [XenoSpectrum](https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/); [ServeTheHome](https://www.servethehome.com/?p=104178)
- 電力の基準: 実測の施設電力ではなくパッケージ定格TDP(Jalapeño 700W、GB200 1,200W、GB300 1,400W)で正規化。ホストCPU・ネットワーク・冷却・電力変換・TCO は含まない。Jalapeño の実消費は550W未満 — [XenoSpectrum](https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/)
- シリコンは A0 リビジョンの試作品(量産認定中)。長文脈・マルチターン・ツール呼び出し等は未計測(InferenceX全スイートや AgentX は未実施) — [XenoSpectrum](https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/)
- 検証主体: SemiAnalysis は OpenAI のラボで実行を目視確認したが、数値は OpenAI 由来。SemiAnalysis は perf/TCO では「Vera Rubin と Jalapeño は互角」と評価、Jalapeño は HBM4 搭載で比較対象としては GB200/GB300 より Vera Rubin が妥当と指摘(検索結果の要約) — [XenoSpectrum](https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/); [SemiAnalysis, 2026-08-25](https://newsletter.semianalysis.com/p/openai-jalapeno-better-than-nvidia)(未開封)
- 比較は2026年7月時点のパレート前線に対するもの。OpenAI は NVIDIA 等のアクセラレータの導入も継続すると表明 — [ServeTheHome](https://www.servethehome.com/?p=104178); [XenoSpectrum](https://xenospectrum.com/en/openai-jalapeno-inference-benchmark/)

### Inferences
- 1.9x は「1世代前(Blackwell GB200)」対比かつ定格TDP基準。現行世代(Vera Rubin)やシステム全体の電力・TCOでは優位が縮む/消える可能性がある。
- PDFの「9月」は誤記の可能性が高い(9月に別途の公表があったかは未確認)。

### Gaps
- OpenAI 公式ポスト本文は403で未開封。9月中の追加発表の有無は未確認。

## D3: AlphaChip

### Takeaway
DeepMind 公式の説明と一致する。ただし対象は物理設計の一工程(マクロ配置)に限られ、優位性の再現性をめぐる学術論争は決着していない(Nature は論文を維持、批判側は再現不能を主張)。

### Cited Findings
- 「AlphaChip … generates superhuman or comparable chip layouts in hours, rather than taking weeks or months of human effort」。2020年以降の全TPU世代で採用(v5e, v5p, Trillium)、Axion(Arm CPU)、MediaTek でも利用。事前学習済みチェックポイントを公開し Nature addendum を掲載 — [Google DeepMind blog, 2024-09-26](https://deepmind.google/discover/blog/how-alphachip-transformed-computer-chip-design)(一次・開封)
- 批判側: Cheng, Kahng ら「An Updated Assessment of Reinforcement Learning for Macro Placement」は、Nature 論文の主張は再現できず、シミュレーテッド・アニーリングや人手のベースラインが最新 AlphaChip より少ない計算資源で優位と報告 — [arXiv 2302.11014v3](https://arxiv.org/html/2302.11014v3)(検索結果で確認)
- Google側反論: Goldie, Mirhoseini, Dean「That Chip Has Sailed」(2024年11月)。Nature は2023年9月に Editor's note を付し再査読を実施、2024年4月に調査完了・9月に note を削除と Google は説明 — [arXiv 2411.10053](https://arxiv.org/html/2411.10053v1)(検索結果で確認)
- 二次要約(The Stack): TPU v5e では10ブロック・配線長3.2%短縮、Trillium では25ブロック・6.2%短縮 — [The Stack](https://www.thestack.technology/google-deepminds-alphachip-ai-creates-three-generations-of-tpus/)(検索結果で確認)

### Inferences
- 「数週間→数時間」はマクロ配置という局所工程の話で、チップ全体の設計期間(年単位)の短縮とは別。配線長の改善幅は数%。

### Gaps
- 2025〜2026年の AlphaChip の新たな公式アップデートは未確認(後継は AlphaChip 開発者が創業した Ricursive Intelligence の動向として D6 に記載)。

## D4: Anthropic の自社チップ設計チーム

### Takeaway
事実。2026年8月5日に Business Insider の報道に対し Anthropic 広報が社内カスタムシリコンチームの組成を初めて公式に認めた。ただし採用段階であり、製造先・ノード・投入時期は未公表。

### Cited Findings
- 2026-08-05、Business Insider 報道。Anthropic 広報は、ハードとモデルを協調設計し Claude を「at the scale our customers need」で高速・高効率に動かすと説明、「multi-chip approach」を継続。求人は "custom silicon team"、年俸 $320,000〜$485,000、"shipped silicon" 経験を要求 — [The Next Web, 2026-08-05](https://thenextweb.com/news/anthropic-in-house-chip-team-custom-silicon-claude)(二次・開封)
- 経緯: Reuters(2026年4月)が検討段階を報道 → The Information(2026年7月、別ソースでは6月)が Samsung との製造協議を報道 → OpenAI のチップ計画に関わった Clive Chan の採用 → 8/5 公式確認。AWS・Google・Nvidia・AMD は引き続き中核 — [The Next Web](https://thenextweb.com/news/anthropic-in-house-chip-team-custom-silicon-claude)
- The Information(4人の関係者): 約15人の社内チップチームが既に Claude を設計・エンジニアリングに利用、と IPO 投資家候補に説明。Nvidia/AMD の従来ワークフロー比で設計時間を短縮との見積りは社内エンジニアの推定で、定量値なし — [dealroom (The Information 要約)](https://dealroom.co/news/169588-anthropic-tells-ipo-investors-its-15-person-chip-team-designs-custom-sil/)(検索結果で確認・未開封)
- Samsung・2nm などは Anthropic の公式発言には存在しない(報道のみ) — 検索結果の要約([DCD](https://www.datacenterdynamics.com/en/news/anthropic-publicly-confirms-its-putting-together-an-in-house-chip-design-team/)、403で未開封)

### Inferences
- 15人規模は Broadcom や Google TPU チーム(数百〜千人規模)と比べ極小で、当面は Broadcom 等の設計サービスや既存 TPU/Trainium への依存が続くと読むのが妥当。

### Gaps
- Business Insider 原文、The Information 原文は未開封(有料)。公開 S-1/A にチップチームの記載があるかは未確認(S-1/A 本文は容量超過で開けず。二次情報は「記載なし」と報道)。

## D5: Anthropic の Trainium / TPU 利用と契約規模(2026年11月まで)

### Takeaway
事実。Anthropic は公式に「AWS Trainium、Google TPU、NVIDIA GPU」のマルチチップ構成を表明。2026年4月に Amazon(最大5GW・10年$100B超)と Google/Broadcom(2027年から複数GW、Broadcom 8-Kで約3.5GW)を相次ぎ拡大し、2026年11月2日の S-1/A では購入・リース契約総額が約 $895.4B と開示された(二次報道経由)。

### Cited Findings
- Amazon(2026-04-20): 最大5GWの新規容量、10年で$100B超を AWS に支出、Graviton と Trainium2〜Trainium4 が対象(将来世代の購入オプション付き)。2026年末までに Trainium2/3 で約1GW。「currently use over one million Trainium2 chips」。Amazon は $5B を追加出資、将来最大 $20B 追加(既存 $8B) — [Anthropic 公式, 2026-04-20](https://www.anthropic.com/news/anthropic-amazon-compute)(一次・開封)
- Google/Broadcom(2026-04-06): 「multiple gigawatts of next-generation TPU capacity that we expect to come online starting in 2027」、大半は米国内。「AWS Trainium, Google TPUs, and NVIDIA GPUs」で学習・推論。ランレート収益は $30B 超(2025年末は約 $9B) — [Anthropic 公式, 2026-04-06](https://www.anthropic.com/news/google-broadcom-partnership-compute)(一次・開封)
- Broadcom 8-K(2026-04-06): Anthropic は 2027年から Broadcom 経由で約3.5GWにアクセス。「dependent on Anthropic's continued commercial success」との条件文言。Broadcom は Google と将来世代TPU・ネットワーク部品の長期供給契約(最長2031年まで)。金額は非開示 — [StreetInsider (8-K 写し)](https://www.streetinsider.com/SEC+Filings/Form+8-K+Broadcom+Inc.+For%3A+Apr+06/26277592.html); [Tom's Hardware](https://www.tomshardware.com/tech-industry/broadcom-expands-anthropic-deal-to-3-5gw-of-google-tpu-capacity-from-2027)(検索結果で確認)
- Google(2025-10-23): 最大100万個の TPU、2026年に1GW超、数百億ドル規模 — [CNBC, 2025-10-23](https://www.cnbc.com/2025/10/23/anthropic-google-cloud-deal-tpu.html)(検索結果で確認)
- S-1 関連(EDGAR 索引で確認): Anthropic, PBC は S-1 を 2026-10-26、S-1/A を 2026-11-02 と 2026-11-10 に提出(file no. 333-299633) — [SEC EDGAR](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0002130357&type=S-1&dateb=&owner=include&count=40)(一次・開封)
- S-1/A(2026-11-02)の数値(二次経由): 購入コミットメント・リース総額 約 $895.4B(うち2030年末までに $447.5B、解約権・条件付きが $213.8B)。Amazon に最低 $110.0B(2026年5月〜2036年4月)、Google に最低約 $121.3B(2026年4月〜2033年7月)、Broadcom および金融主体との5年マスター機器リース 約 $161.2B(TPUベースの計算資源)、Microsoft に最低 $44.9B(2026年11月〜2033年6月)。固定額のない取り決めとして $150B〜$175B、うち追加の Google TPU に $125B〜$150B(2028〜2031年納入) — [Unite.AI, 2026-11-02](https://www.unite.ai/anthropic-details-long-term-compute-commitments-in-amended-ipo-filing/)(二次・開封)。原典: [S-1/A](https://www.sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm)(容量超過で未開封)
- 上場前の報道(Reuters が機密目論見書を閲覧、2026-10-01 時点): 総額 $518B、Google $111.1B、Amazon $110B、Microsoft $31.4B、Broadcom リース約 $161.2B。約80%が解約不能 — [Cloud Computing News, 2026-10-01](https://www.cloudcomputing-news.net/news/anthropic-ai-infrastructure-518-billion/)(二次・開封)
- 機密提出段階の DRS/A(2026-07-10)にも「our multi-chip compute architecture across AWS Trainium, Google TPUs, and NVIDIA GPUs」の記述 — [SEC DRS/A](https://www.sec.gov/Archives/edgar/data/0002130357/000162827926000861/filename1.htm)(一次・冒頭10万字のみ開封)

### Inferences
- Anthropic のシリコン支出の受け皿は Broadcom(TPUの設計・供給+リース)と Amazon(Trainium)で、自社設計チップは「第5の選択肢」にすぎない。AI企業が自社設計を強めても、少なくとも2027〜2031年は Broadcom・Google・Amazon に巨額の確定支払いが流れる構造。

### Gaps
- S-1/A 本文を直接開けておらず、$895.4B 等は二次情報。$518B(10/1報道)→$895.4B(11/2 S-1/A)の差の内訳は未照合。
- Trainium と TPU のGW内訳、Trainium3/4 の稼働実績(2026年11月時点)は未確認。
