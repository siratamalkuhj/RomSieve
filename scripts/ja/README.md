# 日本語化の保守手順

日本語の UI 文字列は `src/RomSieve.Core/Resources/i18n/ja.json` にあります。
`en-snapshot.json` は、各項目を訳したときの英語原文の控えです（本家で英語が変わった項目を見つけるのに使います）。

## 本家の更新に追従する

```bash
git fetch upstream
git rebase upstream/main
python3 scripts/ja/ja_sync.py report
```

`report` が追加・変更・削除された項目を表示します。訳す項目がある場合:

```bash
python3 scripts/ja/ja_sync.py todo todo.json
```

`todo.json` の各項目（英語・フランス語・今の日本語つき）を、`scripts/ja/GLOSSARY.md` の用語とルールに従って訳して `{ "キー": "訳文" }` の形で `done.json` に書き、

```bash
python3 scripts/ja/ja_sync.py apply done.json
```

で `ja.json` に取り込みます（削除された項目もここで消えます）。最後に確認:

```bash
python3 scripts/ja/ja_sync.py check
dotnet test tests/RomSieve.Core.Tests --filter LocalizationServiceTests
```

## 文字の制限

訳文は Shift_JIS（JIS X 0208）で表せて、Windows の CP932 でも同じ文字に戻る文字だけを使います（「〜」は CP932 では「～」に化けるので使いません）。`check` とテスト
`JapaneseLocale_ShouldTranslateAndUseOnlyCharactersOfShiftJis` がこれを確かめます。
