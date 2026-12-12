# Grok Bot の会話の要約に気づいたら、記憶点検を自分で1回起動する（全Bot共通）

- 配布先（予定）：5co-hub/template `docs/agents/rules/2026-12-02_summary-audit-launch.md`
- 起案：Claude opus-5-5 xhigh（CLI）。依頼元：汐見 遼@tw0（KR-1B AI組織図）
- 作成日：2026-12-02 JST
- 根拠：若松さん決定 2026-12-02 12:48〜12:50 JST（汐見の取り次ぎ）。決定 7-7（2026-12-02 01:39 JST）

## 0. この文書の状態

- 状態：起動方式・時刻の扱い・全Bot一斉の試運転は決定済み。全Botへの配布は若松さんの確認のあとで、配布するのは Template（榊）。
- 若松さんが決めたこと（2026-12-02 12:48〜12:50 JST）
  - 汐見の取り次ぎです。起案者は若松さんの言葉を直接確かめていません。
  - 出典は汐見が受けた若松さんの決定の伝言（2026-12-02 12:48〜12:50 JST）です。`memory/decisions.md` への記録はこの文書の作成時点でまだありません。
  - 決めた3つ：
    1. 方式は案(d)。Grok Bot の会話が要約されたことに気づいたBotが、自分で Shell から記憶点検を1回起動する。
    2. セッション台帳に進行中の行があって progress.md が読めないときは、点検を起動した時刻を基準に点検する。`scripts/memory-audit.py` に反映済み（#70）。
    3. 試運転は全Bot一斉で行う。
- 上の3つ以外はこの文書の案で、若松さんはまだ承認していません。たとえば第2節④の「成功なら報告しない」、第3節のコマンドの形、第4節、第5節の登録の進め方です。
- 決定2の直しの状況
  - bot-orchestration の PR #70（60849b1）はマージ済み。第5.2節の右端の列を参照する。
- この決まりで変えない既存の決定
  - 7-7：要約に気づいたら SUMMARY を1行書く（01:39 JST）。
  - 7-12：機密の記録は自動の点検から外す（01:47 JST）。
  - Claude Code の圧縮後の自動実行（11:13 JST 承認。README「圧縮後の自動実行」）。
  - no-silent-stall（2026-11-16 20:59 JST 承認）。

## 1. 目的

Grok Bot の会話が要約された直後に起きる記憶のずれを、記憶点検で拾う。点検そのものは Claude と Codex の CLI が行う。Grok の使用量はなるべく増やさない。増えるのは、要約1回につき Shell 1本と、完了通知で起きる1ターンの見込みで、量は未計測。

## 2. 守ること

要約（圧縮）に気づいたら、次の①〜④をこの順で1回だけ行う。

① memory/active-context.md を読み直す（今までどおり）。

② 作業フォルダの progress.md に SUMMARY 行を1行書く（決定 7-7）。
- 書く先：セッション台帳の自分の行で、`progress_md` に書いてある progress.md。
- 形：`HH:MM JST | SUMMARY | 一言`
  - 行は時刻から始める。前に何も付けない。
  - 一言は第3節のコマンドの決まり文句のままにする。作業の中身・数字・名前は書かない。
- 書かないとき：progress.md が無いとき。機密の作業のとき（台帳の `progress_md` を空にする作業。session-ledger README 194–196行）。どちらのときも、その progress.md を点検の材料にもしない。
- 第3節のコマンドが、点検を始める前にこの1行を書く。手で別に書かない（二重になる）。

③ Shell を1本、追跡付きバックグラウンド（Shell ツールの `block_until_ms 0`）で起動し、記憶点検を1回動かす（第3節）。起動したら、完了を待たずに元の作業に戻る。

④ 完了通知が来たら、出力（終了コードの1行と、ログの末尾3行）だけを読む。
- 終了コードが 0 なら、会話では何も報告しない。
- 0 以外なら、1行だけ報告する。例：`記憶点検の起動に失敗（exit=1、ログ <パス>）`
- ログや結果のファイルを全文で読まない。

②の注意（コードで確かめた事実）：
- 点検が読む progress.md は、台帳の行の `progress_md` に書かれたものだけ（memory-audit.py 296–307行）。台帳に載っていない progress.md に SUMMARY 行を書いても、点検の時刻には使われない。
- SUMMARY 行の日付は、次のどちらかから取る（329–343行）。
  - progress.md のパスに入っている日付（例：`handoff/2026-12-02_…/`）
  - その行より上にある日付の行（`#`・`日付`・`最終更新`・年のどれかで始まり、日付を含む行）
- どちらも無いと、その SUMMARY 行は使われない。
  - progress.md が読めるかぎり、起動時刻でも点検されない。結果は「SUMMARY は未入手…」で、終了コードは0（532–535行・544–546行）。
  - 決定2の直しのあとも同じ。直しで起動時刻を使うのは「読める progress.md が1つも無い」ときだけだから。

## 3. そのまま使うコマンド

**置き場所と探す順**
- box：`/workspace/bot-orchestration/scripts/memory-audit-on-compact.sh`
- Rutzbo：`~/work/bot-orchestration/scripts/memory-audit-on-compact.sh`
- 探す順は Claude Code の hook と同じ（bot-orchestration の `.claude/scripts/session-context.sh` 48–51行）。
  1. 環境変数 `MEMORY_AUDIT_REPO` が設定されていれば、その下の `scripts/`
  2. box
  3. Rutzbo
- 実行できるファイル（`-x`）だけを使う。

**Bot識別子**
- ローマ字の姓＋自分のアカウント（`@tw0` または `@tw1`）。表記は、セッション台帳のファイル名（`registry/session-ledger/sessions/<識別子>.yaml`）と、`registry/memory-audit/config.yaml` の `id` と同じ。
- 漢字の姓は使わない。config に無いので「設定にないBot」で止まる。
- 登録済みの @tw1 も対象。要約後の起動には bot-orchestration #82 の修正を含む checkout が必要。
- `MEMORY_AUDIT_BOT` には必ず自分の識別子を入れる。空だと、スクリプトは環境変数 `ACTIVE_CONTEXT_USER` を使う（memory-audit-on-compact.sh 20–26行）。環境に別の値が残っていると、別のBotを点検してしまうおそれがある。

Shell ツールで、`block_until_ms 0` を付けて1本起動する：

    BOT='<台帳に登録した自分の識別子>'
    P='<台帳の progress_md の絶対パス。書かない作業は空のまま>'
    [ -n "$P" ] && [ -f "$P" ] && printf '%s JST | SUMMARY | %s\n' "$(TZ=Asia/Tokyo date +%H:%M)" '会話の要約に気づいた' >> "$P"
    S=""
    for c in ${MEMORY_AUDIT_REPO:+"$MEMORY_AUDIT_REPO/scripts/memory-audit-on-compact.sh"} \
        /workspace/bot-orchestration/scripts/memory-audit-on-compact.sh \
        "$HOME/work/bot-orchestration/scripts/memory-audit-on-compact.sh"; do
      if [ -x "$c" ]; then S=$c; break; fi
    done
    if [ -z "$S" ]; then echo "memory-audit: スクリプトが見つからない"; exit 127; fi
    D="$(dirname "$S")/../handoff/memory-audit-summary/logs"
    T=$(TZ=Asia/Tokyo date +%Y%m%d-%H%M%S)
    MEMORY_AUDIT_BOT="$BOT" timeout 1500 "$S"; code=$?
    L=$(ls -t "$D"/*-"$BOT".log 2>/dev/null | head -1)
    if [ -z "$L" ] || [ "$(basename "$L")" \< "$T" ]; then
      echo "memory-audit: 今回のログが無い"; L=""; [ "$code" -eq 0 ] && code=1
    fi
    echo "exit=$code log=${L:-なし}"
    if [ -n "$L" ]; then tail -3 "$L"; fi
    exit "$code"

**このコマンドがすること**（スクリプトの行番号は `memory-audit-on-compact.sh` と `memory-audit.py`）

1. 最初の3行で、②の SUMMARY 行を書く。progress.md があるときだけ書き、ファイルは作らない。
2. スクリプトを上の順で探す。見つからなければ何もせず、1行出して終了コード127で終わる。127 はこの案で決めた値。④で1行報告になる。
3. スクリプト本体の動き
   - bot-orchestration のルートに移り、AGENTS.md があるかを確かめる（8–12行）。
   - `memory-audit.py run --bot <識別子> --trigger summary --live --no-issue --summary-at <起動時刻> --out handoff/memory-audit-summary/runs` を回す（37・47行）。
   - 「AGENTS.md のある場所で CLI を起動する」決まりは、スクリプトの側で守られる。根拠は on-compact 8–12行と、memory-audit.py 422行の `cwd=ROOT`。
4. 点検はLLM 2本で行う
   - tw0 の設定（config 51行 `pr42299_confirmed: false`）では、`t3` の道具は使わない。CLI の claude と codex を並べて動かす（memory-audit.py 405–407行・566–572行）。
   - Grok は使わない。
5. 同時に動くのは1本だけ
   - ロックは全Botで1つ：`handoff/memory-audit-summary/memory-audit.lock` に `flock -n` をかける（17・41–45行）。
   - Claude Code の圧縮後の点検も、同じスクリプトと同じロックを使う。
   - ほかの点検が動いていると、ログに `skip: already running` と書き、点検しないで終了コード0で終わる。
6. `timeout 1500` にした理由
   - memory-audit.py が CLI 1本に付ける上限は600秒（422行）。
   - `t3` を使う設定になると、1本ごとに `t3` → CLI の2段になり、最長1200秒（572–579行）。それより長くした。
   - 今の CLI だけの設定でかかる時間は未計測。計測方法は、ログの start 行と end 行の時刻の差。
7. 終了コード（コードで確かめた値）

   | 値 | 意味 | 根拠 |
   |---|---|---|
   | 0 | 点検が完了した。または点検しないで終わった（下の「0 でも点検されていない場合」） | — |
   | 1 | 引数の誤り、または「設定にないBot」 | memory-audit.py 681行・729–730行 |
   | 2 | 設定・台帳が読めない、AGENTS.md が無い など | 172・248・563・776行 |
   | 3 | claude も codex も失敗 | 596–598行 |
   | 4 | 片方の結果が読めない | 592–593行 |
   | 127 | スクリプトが見つからない（この案で決めた値） | — |

   `timeout` で打ち切られたときの値は、公式の説明で確かめていない（未確認）。0 以外はどれも④で1行報告する。
8. 「今回のログが無い」のとき
   - 次の場合、スクリプトはログを残さず終了コード0で終わる（10–12・18・27–32行）。
     - 識別子が空
     - AGENTS.md か memory-audit.py が無い
     - フォルダを作れない
   - このコマンドは、その場合を失敗（1）に変えて、④で報告させる。

**0 でも点検されていない場合**（会話では報告されない。試運転は第6節で確かめる）
- ロックで捨てられた回。ログに `skip: already running` が出る。
- 「SUMMARY は未入手・時点未確認または点検済み」で終わった回（memory-audit.py 544–546行）。原因は次のどれか。
  - 台帳が無い
  - progress.md は読めるが、日付の取れる SUMMARY 行が無い
  - 決定2の直しの前で、台帳に進行中の行があり `progress_md` が空
  - 前回の点検より古い時刻
- この文言は結果の JSON の中に出るので、ログの末尾3行には出ない。

**切り離さない**
- `nohup`・`setsid`・`disown`・末尾の `&` で切り離さない（no-silent-stall §2）。
- Claude Code の hook（session-context.sh 59–63行）は setsid か nohup で切り離している。これは hook が待たないための作りで、Grok Bot には当てはまらない。Grok Bot は完了通知で起きる必要がある。

## 4. やってはいけないこと

- **同じ要約で2回起動しない。**
  - ロック（`flock -n`）が防ぐのは「同時に2本」だけで、続けて2回呼ぶことは防げない。
  - SUMMARY 行の時刻で点検した場合は、2回目は「点検済み」で止まる（538–546行）。
  - 起動時刻で点検した場合は、呼ぶたびに時刻が新しくなるので、2回とも点検される（on-compact 37行）。
  - 起動したかどうか迷ったら、ログフォルダ（第3節の `D`）に、要約に気づいた時刻よりあとの自分のログがあるかを1回だけ見る：`ls -t <D>/*-<識別子>.log | head -1`
- **点検の結果を書き換えない・消さない。**
  - 対象：runs の result.json・prompt.md・生の出力、ログ。
  - 指摘を見て記憶を直すのは、自分で確かめてから。指摘には誤りが混ざる（memory-audit.py 514–516行の手順と同じ）。
- **GitHub issue を立てない。**
  - 使うのは `--no-issue` 付きで呼ぶ memory-audit-on-compact.sh だけ。
  - memory-audit.py を `--live` で直接呼ばない。config 68行が `enabled: true` なので、指摘があると issue が立つ（607–608行）。
- **機密の作業の progress.md を材料にしない。** 台帳の `progress_md` は空にし、SUMMARY 行も書かない。
- **渡さないもの**：顧客の実データ、人事データ、Shelpha のデータそのもの、秘密の値。SUMMARY 行の一言、台帳の `progress_md`、config の `targets` のどれにも入れない。
- **機械と仕組みを変えない。** Rutzbo・Tailscale・ポートを変えない。box の定時実行や常駐の見張りを新しく作らない。
- **ロックに手を出さない。** ロックファイルを消さない。ほかのBotの点検を止めない。
- **登録まわりを自分で書き換えない。** config.yaml・台帳・スクリプトを、この決まりを理由に書き換えない。登録は第5.3節の手順で PR にし、main へのマージは若松さんの確認のあと。

## 5. 全Bot一斉のときの前提（配布前に決めること）

### 5.1 確かめた事実（コード）

- 点検されるのは、`registry/memory-audit/config.yaml` の `bots` に登録されたBotだけ。
- **未登録の識別子を渡したとき**
  - memory-audit.py は標準エラーに「設定にないBot」と出し、終了コード1で止まる（725–730行・772–774行）。
  - on-compact も同じ終了コードで終わり、ログに「設定にないBot」と `end exit=1` が残る（47–50行）。
  - **つまり、未登録のBotはこの決まりを読んで起動しても点検されない。** さらに④により、要約のたびに失敗の報告が1行出る。
- **@tw1 のとき**
  - bot-orchestration #68（3b88fb7）で点検本体の tw1 除外を解除し、#69（cbb4ffc）で機械点検を追加した。どちらも main にマージ済み。
  - 要約後の起動スクリプトに残った早期終了は [#82](https://github.com/5co-hub/bot-orchestration/pull/82) で修正する。T3 が使えず CLI への切り替えも許可されていない場合は「T3待ち」になる。
- **登録済みでも、box で次が見つからないと点検されない**
  - 記憶の場所（roots）がどれも無い：材料が「材料未入手」になる（269–271行）。
  - 台帳ファイルが無い：「台帳未入手」になり、起動時刻も使われない（283–285行・534行）。「SUMMARY は未入手…」で終了コード0（544–546行）。
  - 決定2の直しのあとも、「台帳未入手」なら起動時刻を使わない条件は残る（直しの依頼文 task_code.md）。

### 5.2 登録の状況（box。2026-12-02 12:5x JST に読んだ値）

| 識別子 | config の登録 | box で使われる記憶の場所 | box の台帳 | 調査時点（直し前） | 決定2の直しのあと |
|---|---|---|---|---|---|
| example-bot@tw0 | あり（架空のサンプル） | — | 雛形 | 実在しない。使わない | 同じ |
| shiomi@tw0 | あり | `/workspace/mllm/ai-agent-architecture-comparison`（roots の3番目。box に `/home/box/work` は無い） | あり。12:52 JST 時点で進行中の行が1つ、`progress_md` なし | 点検されず終了コード0（`has_sessions` が真なので起動時刻を使わない。532–535行） | 起動時刻で点検される。progress_md を書いて SUMMARY 行を書けば、その時刻で点検される |
| sudo@tw0 | あり | `/workspace/shelpha-memory`（2026-12-02 11:24 JST 承認。config 26行） | あり。`sessions: []` | 起動時刻で点検される | 同じ |
| kasuga@tw0 | あり | 無し（roots は `~/work/travel-memory-audit-daily` だけ） | 無し（config 35行のとおり） | 点検されず終了コード0（台帳未入手） | 同じ |
| ほかの @tw0（例：box に台帳ファイルがある makino@tw0・fujimura@tw0・manabe@tw0） | なし | — | 台帳はある | 「設定にないBot」で終了コード1 | 同じ |
| @tw1 | Bot ごとに登録 | 登録した roots | 各Botの台帳 | 当時の起動スクリプトでは早期終了 | #82 の反映後は登録・台帳・T3 の条件に従う |

tw0 の全Botの一覧の正本は、この案を作るときに確かめていない（未確認）。

### 5.3 未登録のBotを点検に入れるとき、Botごとに足すもの

PR で出し、main へのマージは若松さんの確認のあと。

1. `config.yaml` の `bots` に1件足す。
   - `id`：ローマ字の姓に @tw0 または @tw1 を付ける。台帳のファイル名と同じ表記。
   - `roots`：box の記憶の場所の絶対パス。Rutzbo の毎朝の点検もする Bot は、その checkout を先に書く。上から見て最初に存在する場所が使われる（memory-audit.py 197–206行）。
   - `ledger`：`registry/session-ledger/sessions/<識別子>.yaml`（bot-orchestration のルートから）。
   - `targets`：roots からの相対パスで、方針と決定の md だけを書く。例：`memory/active-context.md`、`memory/decisions.md`、`AGENTS.md` か `CLAUDE.md`。顧客の実データ・人事・Shelpha のデータそのものを含むファイルは入れない。
   - 機密の記録しかないBotは登録しない。`exclude.bots` に入れて、そのBotが自分で点検する（7-12）。
2. box の checkout に台帳ファイル `registry/session-ledger/sessions/<識別子>.yaml` を置く。無いと「台帳未入手」で点検されない。
3. 材料の機密は人が確かめる。README 40–41行「実際の除外範囲と材料の機密確認…は投入前に人が確認する」。

### 5.4 配布前に若松さんに決めてもらうこと

**1. 「全Bot一斉」をどう始めるか**
- (a) 登録済みで、box で点検できるBotにだけ配る（今は sudo@tw0。直しのあとは shiomi@tw0 も）。
- (b) 全Botに配り、未登録のBotから要約のたびに失敗報告が1行来ることを受け入れる。
- (c) 先に config への登録（5.3）を済ませてから、全Botに配る。
- **推奨：(c)**
  - (b) では、点検されないまま Grok の使用量と報告だけが増える。
  - (a) は「全Bot一斉」の決定と合わない。

**2. 決定2の直しの反映確認**
- 配布先の checkout が #70 を含むことを確認する。

**3. 要約が重なったときのロックの扱い**
- 今は、後から来た点検を捨てる。全Bot一斉だと重なりやすくなる見込み（推測）。
- 選択肢は次の3つ（レポートの「次の段階」と同じ）。
  - `flock -w`：決めた秒数まで待つ
  - Botごとに別のロックにする
  - 今のまま捨てる

**4. SUMMARY 行に日付を付けた形を許すか**
- 形：`YYYY-MM-DD HH:MM JST | SUMMARY | 一言`。memory-audit.py 337行で読める。
- 許すと防げること（329–348行）：
  - パスに日付の無い progress.md で、SUMMARY 行が使われないこと
  - 日付をまたぐ作業で、時刻が前の日として扱われること
- 7-7 の形を変えることになるので、若松さんが判断する。

**5. 指摘の知らせ方**
- `--no-issue` なので、指摘は runs の result.json に残るだけで、Bot にも人にも届かない。
- issue は 7-4 で「直すところがあるときだけ」立てると決まっている。ただ、要約後の点検は 11:13 JST の承認で issue を立てない形になっている。
- 誰がいつ結果を見るかは未決。

**6. 点検そのもの（Claude・Codex）の使用量**
- 全Botで、要約のたびに2本動く。
- 1回あたりの量は 7-8（01:44 JST 決定）で実測すると決まっている。全Bot分は未計測（測り方は第6節の5）。

## 6. 試運転の確かめ方

結果は未計測。ここに書くのは測り方だけ。Botごとに、要約が1回あったあとで次を見る。

1. **Shell の出力**
   - `exit=0` と、ログの末尾3行。
   - 点検が完了したときの末尾3行（コードから読んだ形。実際の出力では未確認。memory-audit.py 762–770行、on-compact 49行）：
     - 指摘が0件：`}`、`直すところなし`、`==== … end exit=0 ====`
     - 指摘がある：`"complete": true`、`}`、`==== … end exit=0 ====`
2. **ログ全体**（試運転のときだけ、汐見か各Botが1回見る）
   - 場所：`handoff/memory-audit-summary/logs/<時刻>-<識別子>.log`
   - あるべき行：`lock acquired`、`end exit=0`
   - 無いはずの行：`skip: already running`、`SUMMARY は未入手・時点未確認または点検済み`（`grep -c` で数える）
3. **結果のファイル**
   - `handoff/memory-audit-summary/runs/live/<識別子>/` の中で、いちばん新しいフォルダの `result.json` を見る。
     - `"trigger": "summary"`
     - `"summary"`：使われた時刻（SUMMARY 行の時刻か、起動時刻）
     - `"complete": true`
     - `"routes"` の claude と codex の `status` が 0
   - 同じフォルダの `progress.md` の最終行が `DONE`。
   - 点検しなかった回は、新しいフォルダができない。544–546行で終わり、フォルダを作る547–548行まで進まないため。
4. **Grok の使用量**：未計測。
   - 計測方法：Cursor アカウントの「Grok Bot usage」を「By Bot」で表示し、試運転の前と後で同じ長さの期間を取り、各Botの分を比べる。
   - 表示の名前はレポートが引いた公式の記述による。起案者は画面を見ていない。
   - 要約の回数は、progress.md の SUMMARY 行を `summary-intervals --all-bots` で数える（README 11・26行）。
5. **点検そのもの（Claude・Codex）の使用量**：未計測。
   - 計測方法：`measure-usage --live --bot <識別子>`（README 38行）。
   - これは点検をもう1回動かすので、Claude と Codex の使用量がかかる。7-8 の実測とまとめて行うかは汐見が決める。
6. **Bot が要約に気づけたか**
   - 試運転の期間で、Botごとに progress.md の SUMMARY 行の数とログの数を比べる。
   - どちらも0のBotは、気づけていない疑いがある。ただし、要約が実際に何回あったかは Bot の外から数えられない（未確認）。

## 7. 未確認・推測（事実と分けて書く）

- 【未確認】Bot が自分の会話の要約に気づけるか。
  - 公式に、要約を Bot に知らせるという記述は無い（レポート「推測・未確認」）。
  - 気づけないBotは、この決まりを読んでも黙って動かない。
  - `/workspace` の `progress*.md` の SUMMARY 行は、12:40台 JST に0件だった（レポート d）。ただし 7-7 がまだ配布前なので、この数からは判断できない。
- 【未計測】要約の頻度と、Grok の使用量の増え方。増えるのは要約1回につき Shell 1本と1ターンという見込みは、コマンドの形からの推測。
- 【推測】毎朝の点検（Rutzbo）は box の SUMMARY 行を見ない（レポート c）。理由：
  - 台帳の `progress_md` が box のパスで書かれている。
  - 点検済みかの判定が、毎朝の点検（daily）と要約後の点検（summary）で別々の `--out` を見ている。
  - Rutzbo 側の台帳の中身は未確認。
- 【推測】全Bot一斉だと要約が重なりやすく、ロックで捨てられる回が増える。
- 【未確認】box の `/workspace/bot-orchestration` がどの枝か、最新の main か。この案は、今の作業ツリーにあるファイルを読んで書いた。
- 【未確認】box で動く Bot の `$HOME` が `/home/box` か。Rutzbo 用の候補パスの解決にかかわる。box に `/home/box/work` が無いことは確かめた。
- 【未確認】`timeout` で打ち切ったときの終了コードの値と、打ち切ったあとも memory-audit.py が動き続けるか。
- 【未確認】全Botの Shell ツールで `block_until_ms 0` が使えるか。no-silent-stall §2 の承認済みの決まりに拠っていて、Botごとには試していない。
- 【未確認】ログの末尾3行の実際の形。コードから読んだだけ。

## 8. 関係する正本

- 7-7（SUMMARY の1行）：aac `memory/decisions.md` 453行（2026-12-02 01:39 JST）
  - 関連する決定：441行（2026-12-01 18:38 JST）、463行（7-12、01:47 JST）、465行（7-11 の置き換え、08:02 JST）
- 追跡付きバックグラウンド：`/workspace/knowledge/agents/rules/2026-11-16_no-silent-stall.md` §2（2026-11-16 20:59 JST 承認）
- AGENTS.md のある場所で起動する：`/workspace/knowledge/agents/rules/2026-11-17_launch-in-agents-md-dir.md`
- 記憶点検（5co-hub/bot-orchestration）
  - `registry/memory-audit/README.md`（「圧縮後の自動実行」は 2026-12-02 11:13 JST 承認）
  - `registry/memory-audit/config.yaml`
  - `scripts/memory-audit-on-compact.sh`、`scripts/memory-audit.py`
- セッション台帳：bot-orchestration `registry/session-ledger/README.md`（任意列 `progress_md` は 194–202行）
- 出典のレポート：5co-hub/ai-agent-architecture-comparison の `handoff/2026-12-02_grok-summary-audit/report.md`
- 用語を作らない：`/workspace/knowledge/agents/rules/2026-11-22_no-invented-terms.md`

## 9. 用語一覧

| 言葉 | 意味 | 出典 |
|---|---|---|
| 記憶点検（社内の造語） | Bot の記憶ファイルと台帳を、Claude と Codex の CLI で点検する仕組み | bot-orchestration `registry/memory-audit/README.md` |
| SUMMARY 行（社内の造語） | 要約に気づいたBotが progress.md に書く1行。`HH:MM JST \| SUMMARY \| 一言` | aac `memory/decisions.md` 453行（7-7） |
| セッション台帳（社内の造語） | Botごとの進行中の作業を書く台帳。`registry/session-ledger/sessions/<識別子>.yaml` | bot-orchestration `registry/session-ledger/README.md` |
| progress_md | 台帳の任意列。progress.md のパスを書く。機密の作業では空にする | 同 README 194–202行 |
| progress.md | 作業の区切りごとに1行書く進捗ファイル | `/workspace/knowledge/agents/rules/2026-11-16_codex-progress-file.md` |
| 追跡付きバックグラウンド（`block_until_ms 0`） | Shell ツールのバックグラウンドで起動し、完了通知で Bot が起きる起動のしかた | `/workspace/knowledge/agents/rules/2026-11-16_no-silent-stall.md` §2 |
| Bot識別子 | ローマ字の姓＋`@tw0` など。台帳のファイル名や config の `id` に使う | session-ledger README 189行、config.yaml |
| tw0／tw1 | Bot識別子の末尾。どのアカウントのBotかを表す（社内の呼び方） | session-ledger README 186–192行、bot-orchestration `registry/workforce-agents/README.md` 7・17行 |
| box／Rutzbo | 社内の呼び方。box は Bot と CLI が動く共有の機械、Rutzbo は毎朝の点検を動かす別の機械 | config.yaml 14行、README 43–55行 |
| 記憶の場所（roots）／材料（targets） | config の `roots` は記憶ファイルがある場所の候補。`targets` は点検に渡すファイル | README 21–22行、config.yaml 9・14行 |
| `t3`（config の項目） | config.yaml の `t3.command` で呼ぶ道具。`pr42299_confirmed: false` のあいだは使わず、CLI で点検する | config.yaml 49–53行、memory-audit.py 405–407行 |
| 要約（圧縮） | Grok Bot が長い会話について書く要約。公式の表現は「the summaries Grok Bot writes of long conversations」 | https://docs.grok.com/grok-bot/inference-hooks （レポートが開いて確かめたURL。起案者は開いていない） |
| Grok Bot usage（By Bot） | Cursor アカウントで見る使用量の表示。Botごとに分けて見られる | https://docs.grok.com/grok-bot/settings-and-notifications （同上） |
| flock（-n） | シェルからロックを扱うコマンド。-n は待たずにすぐあきらめる | https://man7.org/linux/man-pages/man1/flock.1.html （同上）、memory-audit-on-compact.sh 41–45行 |
