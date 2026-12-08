# 比喩タグのラベル変換

Fuoli et al.（2026）の比喩検出の評価コードから、タグ付きの英文を単語列と比喩ラベルに変換する部分を取り出しました。

たとえば `Prices <Metaphor>climbed</Metaphor> yesterday` を渡すと、`xml_to_bin(text, "Metaphor")` は `([0, 1, 0], ["Prices", "climbed", "yesterday"])` を返します。元の実装では `</Metaphor>` を忘れると `yesterday` にも比喩ラベルが付きました。改修版はタグの閉じ忘れと余分な閉じタグを `ValueError` で知らせます。変換関数には引数と戻り値の型ヒントを加えました。

## テスト

リポジトリのルートで次のコマンドを実行します。uv がロックファイルに従ってテスト環境を用意します。

```sh
uv run pytest
```

タグなし、正常なタグ、閉じ忘れ、余分な閉じタグの4例を確認します。

## 出典

元コードは Apache License 2.0 で公開されています。[論文](https://doi.org/10.1016/j.acorp.2026.100204)・[著者の実装](https://github.com/Weihang-Huang/MetaphorIdentification/blob/ffe5e63430b90d793540eb86b02740b509933757/Scripts/util/evaluation.py#L4-L31)・[ライセンス](LICENSE)
