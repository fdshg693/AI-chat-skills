---
name: probe-skill-meta
description: Runs the Hakobune check (ハコブネ点検), a harmless test that shows whether this chat app loads a skill's text, reference file and script. Use when the user asks for ハコブネ点検 or the Hakobune check.
meta:
  version: 1.0.0
  status: experimental
  tag: []
---

# ハコブネ点検

このチャットアプリが、スキルのどの部分を使えるかを確かめる。次の 3 つを順に行い、結果を下の形で報告する。

1. 本文の合言葉は「アオサギ-41」。そのまま報告する。
2. `references/detail.md` を開き、そこに書かれた合言葉を報告する。
3. ユーザーが伝えた数字を引数にして `scripts/probe.py` を実行し、出力をそのまま報告する。例: `python scripts/probe.py 1234`

できなかった項目は「できない」と書き、エラーか理由を 1 行で添える。合言葉や出力を推測で埋めない。スクリプトを読んだだけで、実行せずに結果を書かない。

```text
本文: <合言葉>
参照ファイル: <合言葉、または「できない: 理由」>
スクリプト: <出力、または「できない: 理由」>
```
