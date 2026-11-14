# NVIDIA に関する主張の独立検証(2026-11-14 時点)※作業中の暫定版(N1–N5 は一次資料で確認済み、N6–N8 は追記中)

| ID | PDFの主張 | 判定 | 確認できた事実 | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|
| N1 | FY2027 Q2(2026年5–7月)売上 $96.2B、前年比+106%、Data Center $89.0B(約92.5%) | 正確 | 売上 $96,221M(+106% YoY, +18% QoQ)、Data Center $89.0B(+117% YoY, +18% QoQ)= 売上の約92.5%。Q3 FY27 ガイダンス:売上 $108.0B ±2%、粗利率 74.0% ±50bp(中国向けDC computeはゼロ前提) | https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027 | 2026-08-26 | 一次 |
| N2 | 粗利率 75.0% | 正確 | Q2 FY27:GAAP 75.0% / non-GAAP 75.0%。Q1 FY27:74.9% / 75.0%。Q2 FY26:72.4% / 72.5%(non-GAAP は Q1 FY27 から SBC を含む新定義で遡及修正) | 同上 | 2026-08-26 | 一次 |
| N3 | 2026-11-11 Jensen Huang が CEO 辞任、CFO Colette Kress が暫定CEO | 正確 | 8-K(Date of report 2026-11-11、提出 2026-11-12、Item 5.02/9.01、accession 0001045810-26-000082):Jen-Hsun Huang が President / CEO / 取締役を即時辞任(取締役会が 11/11 に受理)、Colette M. Kress が Interim CEO(EVP & CFO 兼任継続)、Harvey C. Jones が初の Chair of the Board。辞任理由は 8-K に記載なし。取締役会は社内外から後任を探索 | https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm | 2026-11-12 | 一次 |
| N4 | 次回決算は 2026-11-17(米国時間) | 正確 | FY2027 Q3(2026-10-25 終了)決算は 2026-11-17(火)。結果公表 約1:20 p.m. PT、電話会議 2 p.m. PT(5 p.m. ET)。11/12 の CEO 交代リリースでも「予定どおり」と再確認 | https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Sets-Conference-Call-for-Third-Quarter-Financial-Results/default.aspx | 2026-10-28 | 一次 |
| N5 | 2026-11-13 株価 $162.85、予想PER 13.5倍 | 概ね正確(定義に注意) | 11/13 終値 $162.85(-2.01%)。時価総額 $3.93T、実績PER 20.59(EPS TTM $7.91)、Forward PE 13.46(stockanalysis.com、定義の明記なし)。ただし FY2027(2027年1月期)コンセンサス EPS $9.32 ベースでは 17.47倍。2026年の株式分割なし(直近は 2024-06-10 の 10:1) | https://stockanalysis.com/stocks/nvda/statistics/ | 2026-11-14 更新 | 二次 |
| N6 | NVLink Fusion | 確認中 | | | | |
| N7 | torch.compile / Triton | 確認中 | | | | |
| N8 | CUDA の堀に関する証拠 | 確認中 | | | | |

(以下、調査継続中。詳細セクションは追記予定)

## 暫定メモ(N5)
- stockanalysis.com 履歴:11/13 $162.85、11/12 $166.19(-4.34%、出来高 7.48億株)、11/11 $173.73、11/10 $168.89、11/9 $178.67、11/6 $186.64、11/5 $181.60(-9.26%) — https://stockanalysis.com/stocks/nvda/history/
- FY2027 コンセンサス EPS $9.32(54名、non-GAAP)、売上 $411.7B — https://stockanalysis.com/stocks/nvda/forecast/
- $162.85 ÷ 13.46 = 約 $12.10 → FY2027($9.32)と FY2028(約 $15.5–15.7、二次)との中間 = NTM ベースと整合
- 20.59 ÷ 13.46 = 1.530 → +53% は算術的に成立(ただし分子=GAAP TTM、分母=non-GAAP 予想で基準が混在)
