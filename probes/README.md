# チャットの実行環境を確かめる手順

Claude・Gemini・ChatGPT のブラウザ版で、スキルが使えるファイル・実行環境・ネットワークを確かめる。貼る文と判定は [prompts.md](prompts.md)、結果の書き方は [environments/README.md](../environments/README.md)。

1 アプリ 20〜30 分（ChatGPT は 2 つの条件で行うので 40 分ほど）。B の「時間を空けた後」だけは翌日以降に行う。

## 約束

- 自分のアカウントの、その会話の実行環境だけを対象にする。制限を避ける方法は試さない。失敗も結果として記録する。
- 実データを渡さない。添付は `attachments/` のものだけを使う。
- 出力を記録・共有する前に、アカウント名・メールアドレス・IP アドレス・トークン・会話の URL を伏せる。
- AI が文章で「できます」「できました」と答えただけの項目は、自己申告として扱う。コードを実行した表示を開き、出力そのものを写す。

## 準備

1. ZIP を作る（このリポジトリのルートで）。

   ```sh
   uv run --no-project python probes/build_zips.py
   ```

   `probes/dist/` にできる（コミットされない）。WSL なら `--out /mnt/c/Users/<Windows のユーザー名>/Downloads/probes` を付けると、ブラウザから選びやすい。

2. 次を控える: 確認日、契約プラン、画面に出ているモデルと推論の設定、下の表の設定。設定は変えずに、今の値で試す。

   | アプリ  | 見る設定                                                                                                                                 |
   | ------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
   | Claude  | **Settings > Capabilities** の **Code execution and file creation**（**Create and edit files** のこともある）と **Allow network egress** |
   | Gemini  | サイドバーに **Gems** が残っているか（2026-12-17 に廃止の予定だった）                                                                    |
   | ChatGPT | **Settings > Data controls > Work network access** の **Allow public internet access**                                                   |

   Claude でコード実行がオフのときだけは、オンにしないとスキルも試せないので、オンにして「オフだった」と控える。

## 順番

Claude → Gemini → ChatGPT。1 アプリの中では次の順に行う。

| 会話         | 貼る文                          | ChatGPT の Instant               |
| ------------ | ------------------------------- | -------------------------------- |
| 会話 1       | A1 → B1 → B2 → C1 → C2 → E → D1 | C2 を飛ばす                      |
| 会話 2       | B2 → D2                         | 行う                             |
| プロジェクト | B1 → 別の会話で B2              | 飛ばす                           |
| 会話 3〜     | F（下の表）                     | F1 だけ（medium 以上の後に行う） |
| 翌日以降     | 会話 1 で B2                    | 行う                             |

ChatGPT は、先に medium 以上の推論で全部を行い、次に Instant で行う。Instant のときは **Settings → General** の **Higher Intelligence** を見て、オンなら自動で切り替わることがあるので、返答ごとにどちらで動いたかを確かめる。

### B の進め方

B1 で書いたファイルが、どこまで残るかを B2 で見る。

- 同じ会話の次の発言: B1 の直後に、同じ会話で B2
- 別の会話: 新しい会話で B2
- 同じプロジェクトの別の会話: Claude・ChatGPT はプロジェクト、Gemini は Notebooks を 1 つ作り、その中の会話で B1、同じ中の別の会話で B2。数字は会話 1 と変える。作れなければ飛ばす
- 時間を空けた後: 翌日以降に、会話 1 で B2

### F の入れ方

同時に入れる検証用スキルは 1 つだけにする。どれが動いたか分からなくなるので、次を入れる前に前のものを消す。

| アプリ  | 入れる場所                                                        | 1 つ目                   | 2 つ目                        | 3 つ目                              |
| ------- | ----------------------------------------------------------------- | ------------------------ | ----------------------------- | ----------------------------------- |
| Claude  | **Plugins** → **Add** → **Upload plugin**                         | `probe-skill-folder.zip` | `probe-skill-meta-folder.zip` | なし                                |
| Gemini  | **Customize** → **Skills** → **Create** → **Upload**              | `probe-skill-folder.zip` | `probe-skill-root.zip`        | `probe-skill-meta-` の受け付けた形  |
| ChatGPT | **Plugins** → **Add ZIP file**（無ければ **Add (+)** の中も見る） | `probe-plugin-root.zip`  | `probe-plugin-folder.zip`     | `probe-plugin-meta-` の受け付けた形 |

- 1 つ目は、入れた後に [F1](prompts.md#f1-自動起動と同梱ファイル) を行う。
- 2 つ目以降は、受け付けられたかと、F1 で本文の合言葉が出るかだけを見る。`probe-skill-meta` は、frontmatter に独自の `meta:` があるほかは名前だけが違う。
- 断られたら、エラーの文を写す。
- ChatGPT は、`probe-plugin-root.zip` が通ったら `probe-plugin-folder.zip` を飛ばす。
- ChatGPT に **Add ZIP file** が出ないときは、それを記録し、`@plugin-creator` に `probe-skill/` の 3 つのファイルを添付して「このスキルを、内容を変えずに plugin にして」と頼む。それも駄目なら、プロジェクトの指示に `SKILL.md` の本文を貼り、`references/detail.md` と `scripts/probe.py` をプロジェクトのファイルに足して F1 を行い、「スキルではない方法」と記録する。

## 判定用の値を計算する

`1234` を、貼った数字に変える。

```sh
# C1 の digest
uv run --no-project python -c 'import hashlib; print(hashlib.sha256(b"probe-c:1234").hexdigest()[:12])'
# F1 の digest
uv run --no-project python probes/probe-skill/scripts/probe.py 1234
```

## 後片付け

B の「時間を空けた後」が終わってから行う。

- 入れた検証用スキル・プラグインを 3 アプリから消す。Claude で有効にしたスキルは同じアカウントの Claude Code にも同期されるので、残すと手元のスキルに混ざる。
- 検証用のプロジェクト・Notebook と会話を消す（残してもよい）。
- 準備で設定を変えたなら、元に戻す。
- `probes/dist/` と、ダウンロードした `probe-a-result.csv` を消す。
