# DeclareSolver

将棋の入玉宣言勝ち（27点法）を証明する「宣言ソルバ」の、仕様書・報告書・実験の記録。

実装は、やねうら王のフォーク [yjbg9201/YaneuraOu](https://github.com/yjbg9201/YaneuraOu) にある。

| ブランチ | 内容 |
|---|---|
| [`claude/nyugyoku-solver`](https://github.com/yjbg9201/YaneuraOu/tree/claude/nyugyoku-solver) | 宣言ソルバと、対局用のUSIエンジン |
| [`claude/prefer-declaration`](https://github.com/yjbg9201/YaneuraOu/tree/claude/prefer-declaration) | 詰みより宣言勝ちを優先する設定を加えた、やねうら王 |

## 主な結果

| 開始局面 | 方針 | 勝ち | うち宣言勝ち |
|---|---|---|---|
| 自然な入玉（341局面） | 方針A | 213 | 14 |
| | 方針B＋改造版 | 213 | 189 |
| 宣言の間際（382局面） | 方針A | 315 | 266 |
| | 方針B＋改造版 | 315 | 312 |

通常エンジンと相手はやねうら王（水匠5、1手5万ノード）。宣言勝ちが増えたのは主に改造版の効果で、宣言ソルバを外しても結果はほとんど変わらない。詳しくは[検討の文書](reports/STUDY-prefer-declaration.md)にある。

## 中身

| 場所 | 内容 |
|---|---|
| [`spec/`](spec/nyugyoku-declaration-solver-spec.md) | 仕様書。初稿は最初のコミットにあり、改訂は履歴の差分で分かる |
| `reports/` | 段階ごとの報告書と、使い方 |
| `data/` | テスト局面、正解データ、対局の開始局面。項目の説明は [reports/README.md](reports/README.md) の「テストデータ」 |
| [`records/`](records/README.md) | 対局の記録、性能の計測、検証のログ、検討で使った試作の差分 |

| 報告書 | 内容 |
|---|---|
| [REPORT.md](reports/REPORT.md) | 段階1・2: 基盤の確認、参照実装と正解データ |
| [REPORT-stage3.md](reports/REPORT-stage3.md) | 段階3: df-pnと置換表 |
| [REPORT-stage4.md](reports/REPORT-stage4.md) | 段階4: 3方式、下限による枝刈り、絞り込み |
| [REPORT-stage5.md](reports/REPORT-stage5.md) | 段階5: 通常エンジンとの連携、方針A/B、実戦の記録 |
| [STUDY-prefer-declaration.md](reports/STUDY-prefer-declaration.md) | 検討: 通常エンジンに、詰みより宣言を選ばせる |
| [REPORT-stage6.md](reports/REPORT-stage6.md) | 段階6: 方針Bで、詰みより宣言を選ぶ |
| [README.md](reports/README.md) | 使い方、設定、ビルドと検証の方法 |

`reports/` と `data/` は、`claude/nyugyoku-solver` の `nyugyoku/` にあるものの写しである。文中の `nyugyoku/…` や `source/…` は、そのブランチの中の場所を指す。
