---
type: Plan Step
---

# Step 1: 公式の説明を調べる

> [00-overview.md](00-overview.md) の続き。

## やること

3 アプリの、スキルと実行環境についての公式の説明を集め、「公式に書いてあること」と「試さないと分からないこと」に分ける。ユーザーの契約プランは確認済み（下）。

あわせて、`ai-chat-apps` の機能マップを最新にする。最終確認日が 2026-11-18 で 30 日を過ぎ、その後に ChatGPT の GPTs（2026-12-11）と Gemini の Gems（個人アカウント、2026-12-17）の廃止予定日も過ぎた。

## 調査観点

調べ方は `ai-chat-apps` スキルの手順に従う（機能マップ → 公式ページの本文 → リリースノート）。

- **スキルの取り込み**: 使えるプラン、受け付ける形式（単体の `SKILL.md`・フォルダ・ZIP）、大きさと個数の上限、frontmatter で許される項目、自動で起動する条件
- **ファイル**: 添付の種類と上限、作ったファイルの渡し方、会話・プロジェクトをまたぐ保存
- **実行**: 使える言語、シェルの有無、時間の上限、スキルに同梱したスクリプトを実行できるか
- **パッケージとネットワーク**: 導入の可否、外部通信の既定と設定
- **状態を残せる場所**: メモリ、プロジェクト、作成物（Artifacts・Canvas 等）の保存機能

## 調査結果

2026-12-28 に公式ページの本文で確認した。URL と細かい条件は `ai-chat-apps` の機能マップ、抜粋と判断の理由は [progress/01-research-results.md](progress/01-research-results.md)。

ユーザーの契約（2026-12-28 に回答。公開リポジトリに載せてよいと了承済み）: Claude は個人の Max、Gemini は個人の Pro、ChatGPT は個人の Pro。下の表はこの契約に当たる条件を書く。

### 公式に書いてあること

| 観点                 | Claude（Max）                                                            | Gemini（Pro）                                                      | ChatGPT（Pro）                                                                                          |
| -------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| 自作スキルの入れ方   | Plugins → Add → Upload plugin で ZIP。コード実行の設定がオンであること   | Customize → Skills → Create → Upload で `SKILL.md`・フォルダ・ZIP  | 単体の skill は web では Business 以上。個人は plugin に入れる（Plugin Creator で作るか、Add ZIP file） |
| ZIP の形             | skill のフォルダごと固める。フォルダ名は skill 名と同じ                  | main folder に `SKILL.md`                                          | plugin の形（`plugin.json` と `skills/<name>/SKILL.md`）                                                |
| frontmatter          | 必須は `name`（64 字）と `description`（1024 字）、任意は `dependencies` | `name` は小文字とハイフン、`description` は 1024 字まで            | 必須は `name` と `description`                                                                          |
| 大きさ・個数         | 上限はあるが値は無い                                                     | 合計 100 MB、同時に有効なのは 100 個                               | 記載なし。アップロード時に検査がある                                                                    |
| 自動で起動する条件   | `description` が依頼に合うとき                                           | `name` と `description` だけで判断                                 | 記事どうしで食い違う（`description` か `name` か）                                                      |
| 添付                 | 20 個まで。大きさは記事で違う（500 MB と 30 MB）                         | 1 回 10 個、1 個 100 MB（動画は 2 GB）                             | 文書 512 MB、表は約 50 MB、画像 20 MB。3 時間に 80 個                                                   |
| 作ったファイル       | Excel・PowerPoint・Word・PDF ほか。会話の間ダウンロードできる            | Google ドキュメント等・PDF・Word・Excel・CSV・Markdown ほか        | 作れる（medium 以上の推論）。Library／Space に残せる                                                    |
| コード実行           | Python・JavaScript など。隔離された環境                                  | スキルに `.py`・`.sh`・`.js` を入れられる。実行環境の説明は無い    | Instant は Python（Jupyter）、medium 以上はクラウドの環境でコードとシェル                               |
| 同梱スクリプト       | 実行できる                                                               | 受け付けるが、外部へのアクセスは不可                               | 標準の Chat（Instant を含む）では実行できない                                                           |
| パッケージの導入     | PyPI・npm から可                                                         | 記載なし                                                           | 記載なし                                                                                                |
| 外部通信             | 既定でオン。承認されたドメインだけ                                       | スクリプトからは不可                                               | Python の分析環境は不可。クラウドの環境は設定（Work network access）で決まり、オフなら許可リストだけ    |
| 状態を残せる場所     | メモリ、プロジェクト、artifacts の保存機能（有料）                       | メモリ、Notebooks、Drive                                           | メモリ、プロジェクト、Library／Space                                                                    |
| 併用できない機能など | plugin の hooks・sub-agents・ローカル MCP は chat で動かない             | Canvas・Deep Research・Create video・Create music・Guided learning | 共有プロジェクトと、プロジェクト内だけのメモリのプロジェクトでは使えるツールが減る                      |

### 試さないと分からないこと

Step 2 の検証項目に反映した。

- 3 アプリ共通: `meta:` など独自の frontmatter を受け付けるか。書いたファイルが次の発言・時間を空けた後・別の会話に残るか。実行時間の上限
- Claude: 個人の Max で既定で届くドメイン。導入したパッケージが次の会話に残るか
- Gemini: チャットでスクリプトが実際に動くか、使える言語、パッケージを導入できるか。ZIP は `SKILL.md` を直下に置く必要があるか
- ChatGPT: 個人の Pro に **Add ZIP file** が出るか。同梱スクリプトが medium 以上の推論なら動くか。Instant と medium 以上でファイル・通信がどう違うか。Work network access の既定値

### 廃止予定だった機能

- ChatGPT の GPTs: 2026-12-11 に廃止済み（公式の FAQ が過去形で書いている）
- Gemini の Gems（18 歳以上の個人アカウント）: 2026-12-17 に削除の予定だったが、実施を告げる公式の記述は見つからない。ユーザーの画面で確かめる

## 作業単位

- [x] 3 アプリの公式の説明を調べ、上の表と Step 2 の検証項目に反映する
- [x] `ai-chat-apps` の機能マップ（`chatgpt.md`・`gemini.md`・`claude-ai.md`・`desktop.md`・`comparison.md`）を更新する。GPTs と Gems が予定どおり廃止されたかを公式ページで確かめ、最終確認日を直す。手順は同スキルの `README.md`

## 進め方

- **実行主体**: メインエージェント。
