[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) &nbsp; · &nbsp; [v2.1.0](CHANGELOG.md)

<p>
<img src="assets/readme/wordmark.svg" width="100%" align="top" alt="OpticalModeler">
<img src="assets/readme/formal-optics-detail.jpg" width="100%" align="top" alt="保存した Blender シーンからカメラで描画したリレー光学系、マウントと光路。">
</p>

**光路図や実験写真から、編集できる Blender の光学系を作る。** OpticalModeler はコーディングエージェント向けのスキルです。光が実際の開口を通るか、マウントが定盤までどのように固定されるかを調べ、実験室で追加測定する項目を整理します。

[日本語ガイド](i18n/ja/SKILL.md) · [入力図](examples/g1g2/input/fig_s17_componentlibrary_g1g2.png) · [3D の結果](examples/g1g2/output/v18_nature_hero_graphite_final_4k_preview.jpg) · [注釈付き俯瞰図](examples/g1g2/output/v18_nature_complete_top_annotated_final_4k_preview.jpg) · [六つの事例](examples/v2.0/README.md)

<sub>表紙には別の保存済みモデルを使用し、装置の形状と光路を保持しています。[画像の出所](assets/readme/MANIFEST.json) · PARTIAL_SCOPED</sub>

## 実験の依頼から始める

Blender を実行してファイルを編集できるエージェントと、手元の図面、シーン、使用許可のある CAD を用意します。スキルには作業手順と検証記録を管理する Python スクリプトが含まれます。対応するインストーラーでは次のコマンドを使えます。

```sh
npx skills add k-telux/OpticalModeler
```

手動の場合は[スキルのフォルダー全体](skills/thorlabs-blender-optical-path)をエージェントのスキル用ディレクトリにコピーします。`SKILL.md` と同じ階層に `references/` と `scripts/` を残してください。光路図とマウントの写真を添え、次のように依頼できます。

> `$thorlabs-blender-optical-path` を使って添付したポンプ・プローブ光学系を復元してください。分光器の位置は固定します。ポンプ光とプローブ光を試料まで、戻り光を検出器まで追跡し、推定した高さを明記してください。編集可能な .blend、俯瞰図、斜視図、実験室で測る項目の一覧をください。

**納品物の目安** · モデルと各画像は同じ改訂に対応します。ガイドには確認済みの部品、代替候補、未検証の接合部を記載します。焦点距離が不明なら現場の確認リストに残します。

## 目的に応じて選ぶ

| 目的 | 用意するもの | 確認すること |
|---|---|---|
| [新しい実験を設計する](skills/thorlabs-blender-optical-path/references/fresh-design-and-rendering.md) | 光源、試料との相互作用、検出端 | 新規の配置ですべての分岐を網羅したか |
| [写真から復元する](examples/v2.0/WALKTHROUGHS.md#b-photograph-reconstruction-with-unknown-hardware-details) | 写真、注釈、指定した基準モデル | 実機、推定、設置予定を区別したか |
| [一つの光路を移動する](examples/v2.0/WALKTHROUGHS.md#c-a-compact-layout-request-that-must-survive-user-rejection) | 固定点、移動可能な範囲、注釈図 | 相対間隔、支持構造、占有範囲、隣接部品 |
| [保存済みシーンを監査する](skills/thorlabs-blender-optical-path/references/evidence-contract.md) | 対象ファイル、動作状態、判定条件 | 変更を加えずに作用面と最初の交点を測定したか |
| [図を見やすくする](examples/v2.0/WALKTHROUGHS.md#d-darker-enclosures-and-readable-beams-without-geometry-drift) | 承認済みシーン、視点、出力サイズ | 表示用の複製でも光学系を保持したか |

## 光線の向きが合っていても位置がずれる理由

厚さ 2 mm の平板に 45° で入射する例を考えます。表面の反射膜を板の中央面に置き換えると、90° 曲がる反射光は正しい方向を向いたまま、横に約 **1.41 mm** ずれます。保存したモデルを開き直し、反射面の交点と次の開口を調べると、この誤差を検出できます。

[計算の手順](skills/thorlabs-blender-optical-path/references/interface-checks.md) · [シャッターと二つの出力](examples/v2.0/WALKTHROUGHS.md#e-a-proposed-detector-two-selected-exits-and-an-entrance-shutter) · [取り付けの判定基準](skills/thorlabs-blender-optical-path/references/physical-gates.md)

```sh
python skills/thorlabs-blender-optical-path/scripts/reflection_check.py --demo
```

リポジトリのルートから Python 3.10 以降で実行します。この例では受光側の開口半径が 1 mm なので、中央面で反射した光軸は開口の縁を約 **0.41 mm** 外れます。[手元の座標を入力する方法](skills/thorlabs-blender-optical-path/references/interface-checks.md#try-one-reflection)も参照できます。途中の遮蔽と有限ビームの欠けは別に確認します。

## Blender なしで台帳を試す

リポジトリのルートから Python 3.10 以降で実行します。標準ライブラリだけで公開例を読み取れます。メーカーのファイルをダウンロードする必要はありません。

```sh
python skills/thorlabs-blender-optical-path/scripts/workflow_ledger.py validate --run-dir examples/end-to-end-workflow/n04-v1.0.1-replay
```

| 出力 | 読み方 |
|---|---|
| `PASS_LEDGER_INTEGRITY` | イベント、ファイル、宣言済みの検査内容が一致しています。 |
| `current_stage = representative_smoke` | 次は代表的な組み立て例を検証します。 |
| `aggregate_status = UNVERIFIED` · `final_or_release = false` | 公開された根拠だけでは装置全体を判定できません。 |

自分の作業を始めるときは、**まだ存在しない非公開ディレクトリ**を指定します。次のコマンドは検証計画の下書きと空のフォルダーを作ります。必要な証拠を確認してから初期化してください。

```sh
python skills/thorlabs-blender-optical-path/scripts/workflow_ledger.py scaffold --run-dir ../bench-review --writer-id builder
```

[初期化と判定の記録](skills/thorlabs-blender-optical-path/references/end-to-end-workflow.md) · [監査に失敗した場合の対処](examples/v2.0/WALKTHROUGHS.md#f-audit-failure-and-ledger-rejection-still-produce-an-honest-result)

<details>
<summary><strong>確認結果の読み方</strong></summary>

`PASS` は対象範囲の適用項目に最新の根拠があることを示します。`PARTIAL_SCOPED` は検証済みの部分に限定されます。`UNVERIFIED` は根拠不足、`BLOCKED` は既知の要件違反を示します。`READY_FOR_USER_REVIEW` はユーザーが確認できる段階です。実機の型番、保持力、光学性能、安全性は別途確認します。

[公開の復元例](examples/g1g2/README.md)には圧縮した画像と当時の判定を収録しています。[複数実行の結果](examples/end-to-end-workflow/qualification-v1.1.0/README.md)には干渉検査の失敗が残っています。[干渉計のプレビュー](examples/fresh-design/mzi-preview/README.md)では、画像全体の統計だけで各光路の連続性を判断できない理由を説明します。[初期の独立試験](examples/forward-tests/README.md)は個別の記録です。

</details>

<details>
<summary><strong>検証と貢献</strong></summary>

ルートから `python scripts/validate_repository.py` を実行すると、三言語のガイド、リンク、公開例のハッシュ、過去の判定とソフトウェアテストを確認できます。[プロジェクト用テンプレート](rules/OPTICAL_PATH_PROJECT_MEMORY_TEMPLATE.md)で対象範囲を記録してください。実験写真、識別子対応表、メーカー CAD、非公開シーンは公開ディレクトリの外で管理します。対話例は教材用に編集しています。

[英語の技術基準](skills/thorlabs-blender-optical-path/SKILL.md) · [貢献ガイド](CONTRIBUTING.md) · [プライバシー](skills/thorlabs-blender-optical-path/references/publication-privacy.md) · [セキュリティ](SECURITY.md) · [简体中文](i18n/zh-CN/SKILL.md)

</details>

---

メンテナー [telux](https://github.com/k-telux) · [MIT ライセンス](LICENSE) · [第三者に関する表記](THIRD_PARTY_NOTICES.md)
