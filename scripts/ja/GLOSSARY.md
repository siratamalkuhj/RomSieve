# RomSieve 日本語化 用語集・スタイル規則

RomSieve は Linux / Windows 用の ROM 整理ツール（TOSEC / No-Intro / Redump / MAME の DAT で照合し、1G1R でゲームごとに1リリースを選び、出力先にフォルダーを作り直す。書き込む前にシミュレーションで確認できる）。

## 厳守ルール
1. JSON のキーは一切変えない。値だけを訳す。キーの順番も保つ。
2. `{count}` `{path}` などのプレースホルダーは文字列を変えずにすべて残す（順番は日本語の語順に合わせて入れ替えてよい）。
3. HTML タグ（`<b>` `<br>` `<i>` `<code>` など）は数・種類を保つ。`\n` 改行も同じ数だけ保つ。
4. **Shift_JIS で表せる文字だけを使う**。Python の `ch.encode('shift_jis')` が失敗する文字は禁止。
   - 絵文字・記号の置き換え: `•`→`・`、`·`→`・`、`«` `»`→`「` `」`、`⭐`→`★`、`❌`→`×`、`⚠`→`※`、`10⁹`→`10^9`、`🔍`→削除、`🧹` `🔄`→削除。
   - 説明文中で画面上の「⚠ マーク」を指す場合は「警告マーク」と書く。
   - 中国語の簡体字・繁体字の字形（例: 简、为、这、說、檔、設定檔）は使わない。日本語の常用漢字で書く。
   - 「～」(U+FF5E) も「〜」(U+301C) も使わない。範囲は「から」。ダッシュ「–」「—」も使わず「-」か「―」。
5. 固有名詞・技術名はそのまま: RomSieve, DAT, ROM, TOSEC, No-Intro, Redump, MAME, CHD, CRC32, SHA-1, ZIP, 7z, RAR, TorrentZip, IPS/UPS/BPS, FAT32, PAL, NTSC, Batocera, RetroPie, ES-DE, Recalbox, MiSTer, fixdat, Logiqx, ClrMamePro, フォルダー名（`_unmatched` `_purged` など）, コマンドラインのオプション（`--dat` など）, ファイル拡張子。
6. CLI（`cli.*`）の文字列でオプション名・コマンド名・値の例（`copy` `move` など、バッククォートや引用符で囲まれた識別子）は訳さない。

## 文体
- 文（説明・ツールチップ・ダイアログ本文・ログ）は「です・ます」調。
- ボタン・メニュー・ラベル・列見出しは体言止めや短い動詞形（「参照...」「保存」「元に戻す」）。
- 句読点は「、」「。」。コロンは半角「: 」（例: `合計: {count}`）。括弧は全角「（）」でも半角でもよいが、プレースホルダーや英字だけを囲む場合は半角 `()` 推奨。
- 末尾の「...」はそのまま「...」。
- 英語で複数形と単数形が別キー（`xxx` と `xxx_one`）でも、日本語では同じ訳でよい（`_one` は「1 個の〜」のように数字を書いても可）。
- 数字とプレースホルダーの前後に余計なスペースは入れない（例: `{count} 件のファイル` ではなく `ファイル {count} 件` か `{count} 件のファイル` どちらでも可。ただしひとつのチャンク内で統一）。

## 用語
| 英語 | 日本語 |
|---|---|
| sort (動詞/名詞, 本ツールの処理) | 整理 / 整理する |
| simulation, dry run | シミュレーション |
| real sort | 実際の整理 |
| source | ソース |
| destination | 出力先 |
| collection | コレクション |
| selection | 選択 |
| output | 出力 |
| results | 結果 |
| filter(s) | フィルター |
| convention (naming convention) | 命名規則 |
| DAT pack / lot of DATs | DAT パック |
| game | ゲーム |
| release | リリース |
| version / revision | バージョン / リビジョン |
| dump | ダンプ |
| good dump / bad dump | 正常ダンプ / 不良ダンプ |
| alternate dump `[a]` | 別ダンプ |
| cracked / trained / hacked / translated | クラック版 / トレーナー付き / ハック版 / 翻訳版 |
| demo / prototype / beta | デモ / プロトタイプ / ベータ |
| kept | 採用 |
| excluded | 除外 |
| duplicate | 重複 |
| winner (1G1R winner) | 採用版 |
| tiebreak / criteria | 優先基準 |
| priority | 優先順位 |
| country / region / language | 国 / 地域 / 言語 |
| video standard | 映像方式 |
| publisher | 発売元 |
| title | タイトル |
| multi-disk set | マルチディスクのセット |
| disk / disc / side / track | ディスク / ディスク / 面 / トラック |
| media | メディア |
| set (MAME set) | セット |
| parent / clone | 親 / クローン |
| merged / non-merged | マージ / 非マージ |
| software list | ソフトウェアリスト |
| BIOS / device | BIOS / デバイス |
| rating / category (MAME) | 評価 / カテゴリー |
| archive | アーカイブ |
| copy / move | コピー / 移動 |
| hard link / symbolic link | ハードリンク / シンボリックリンク |
| transfer mode | 転送モード |
| conflict | 競合 |
| overwrite / skip / rename | 上書き / スキップ / 名前を変更 |
| directory tree / folder pattern | フォルダー構成 / フォルダーのパターン |
| playlist | プレイリスト |
| frontend | フロントエンド |
| platform | プラットフォーム |
| patch / patched version | パッチ / パッチ適用版 |
| original (ROM) | 元の ROM / オリジナル |
| unmatched | 未照合 |
| purge | パージ |
| quarantine | 隔離 |
| undo | 元に戻す / 取り消し |
| journal / log | 記録 / ログ |
| audit | 監査 |
| miss list | 欠品リスト |
| completion / completeness | 達成率 |
| checksum | チェックサム |
| header (copier header) | ヘッダー（コピアヘッダー） |
| cache | キャッシュ |
| profile / preset | プロファイル / プリセット |
| preferences / settings | 環境設定 / 設定 |
| update check | 更新の確認 |
| browse... | 参照... |
| table | 表 |
| column | 列 |
| status / reason | 状態 / 理由 |
| tooltip | (訳さない、そもそも出てこない) |
| warning / error | 警告 / エラー |
| file / folder | ファイル / フォルダー |
| size | サイズ |
| free space | 空き容量 |
| cancel / stop | キャンセル / 停止 |
| export / import | エクスポート / インポート |
| check (checkbox) / uncheck | チェック / チェックを外す |
| France / Europe / USA / Japan presets | フランス / ヨーロッパ / 米国 / 日本 |
