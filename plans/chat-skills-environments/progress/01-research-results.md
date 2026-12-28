# Step 1 の調査の詳細

2026-12-28 に取得。訳は要約で、引用符の中だけが原文。

## Claude

- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude): アップロードは Plugins → Add → "Upload plugin"。失敗の理由の例は "ZIP file exceeds size limits"、"Skill folder name doesn't match the skill name"、"Missing required skill.md file"、"Invalid characters in skill name or description"。独自の項目が理由になるとは書かれていない
- [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills): "The ZIP should contain the skill folder as its root (not a subfolder)."。必須項目の `name` は "human-friendly name" で、例は "Brand Guidelines"（Gemini の小文字とハイフンの規則とは違う）。3 アプリで使う名前は小文字とハイフンにすれば両方を満たす
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude): Free・Pro・Max・Ultra は "Network access is enabled, allowing Claude to install packages from approved sources"。承認されたドメインの一覧がある。"Limited the duration of tasks ... and the length of time you can use a single sandbox container" とあるが値は無い
- 添付の大きさは [Upload files to Claude](https://support.claude.com/en/articles/8241126-upload-files-to-claude) が 500 MB、12111783 が 30 MB
- リリースノートの記事（12138966）は claude.com/changelog へ転送される。2026-12-15 より前の項目は、サイトマップの見出しから関係するものだけ開いた。見落としがありうる

## Gemini

- [Create & manage skills](https://support.google.com/gemini/answer/17094296?hl=en&co=GENIE.Platform%3DDesktop): "select a folder or `.zip` file that contains a `SKILL.md` file in its main folder"。"Scripts that require access to the internet are not supported."
- [Write effective skills](https://support.google.com/gemini/answer/17102773?hl=en): "Gemini only checks the skill's name and description to determine if a skill is relevant"
- コード実行環境を説明したヘルプは見つからなかった。ウェブ検索 1 回と、本文を取った記事の範囲での結果
- Gems: [移行の記事](https://support.google.com/gemini/answer/18560919?hl=en) は "December 17, 2026: Gems are removed from Gemini Apps." と予定を書いたまま。[Use Gems](https://support.google.com/gemini/answer/15146780?hl=en) も "Gems will soon transition to skills"。リリースノートの 2026-12-14・12-15 に Gems の項目は無い

## ChatGPT

- [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt): "available to eligible ChatGPT Business, Enterprise, Healthcare, and Edu users"
- [Build skills](https://learn.chatgpt.com/docs/build-skills): "Standalone skills are available in the ChatGPT desktop app, Codex CLI, and IDE extension. Skills bundled in plugins are also available in ChatGPT on the web, desktop, and mobile."
- [Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt): "you can upload it in ChatGPT on the web when the upload option is available"。個人の plugin を ZIP で渡す節に "selects **Add ZIP file**" とある。個人プランの名前は出てこない
- [Custom GPT retirement and migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq): "Standard Chat, including Instant, does not currently support running scripts bundled with installed plugins."。2026-12-14 の Chat と Work の統合の後に、medium 以上の推論がこの "Standard Chat" に入るのかは書かれていない
- [Data analysis with ChatGPT](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt): "cannot make external web requests or API calls"
- [Sandboxing（web）](https://learn.chatgpt.com/docs/sandboxing?surface=web): "Settings > Data controls > Work network access" の "Allow public internet access"
- plugin のフォルダ構成は開発者ドキュメントの [Build plugins](https://developers.openai.com/plugins/build/plugins)。ルートの `plugin.json` が標準で、`.codex-plugin/plugin.json` は互換用
