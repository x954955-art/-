# シナリオ計算の再現手順

- `scenario_inputs.json`: 審査後の最終仮定(起点値、成長率、倍率、希薄化、確率、筋書き、破綻条件、修正記録)
- `scenario_proposals.json`: 審査前に分析担当が提案した仮定
- `scenario_model.py`: 仮定から結果を計算するスクリプト(計算と整形のみ)

再計算: `python3 -I scenario_model.py scenario_inputs.json ../price_data.md ../scenario_model.md`
