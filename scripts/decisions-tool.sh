#!/usr/bin/env bash
# decisions-tool.sh — 決定の記録を機械で読む小さな道具（案・未承認）
# LLM もネットワークも使わない。bash と awk（POSIX。mawk でも動く書き方）だけ。
#
# 使い方:
#   decisions-tool.sh latest <decisions.md>
#       置き換え済みでない決定だけを標準出力に出す。
#       終了コード 0=成功 / 1=入力が無い・形式不正 / 2=使い方の誤り
#   decisions-tool.sh stale <decisions.md> <active-context.md>
#       active-context.md が、置き換え済みの決定の識別子または決めた日時を
#       引いている行に印を付ける。
#       終了コード 0=該当なし / 1=該当あり、または入力が無い・形式不正 / 2=使い方の誤り
#
# 決定の書式（rule-draft.md の「見本」を参照）:
#   ## DEC-YYYYMMDD-NNN 見出し
#   - decided_at: YYYY-MM-DD HH:MM JST      （必須。決めた日時）
#   - supersedes: DEC-YYYYMMDD-NNN          （任意。置き換える先＝古い決定）
#   - superseded_by: DEC-YYYYMMDD-NNN       （置き換え済みの印。新しい識別子）
#
# エラー本文には行番号と識別子だけを書き、入力の本文は貼らない。

set -u
LC_ALL=C
export LC_ALL

usage() {
  echo "使い方: $0 latest <decisions.md> | stale <decisions.md> <active-context.md>" >&2
  exit 2
}

need_file() {
  if [ ! -f "$1" ] || [ ! -r "$1" ]; then
    echo "エラー: 入力ファイルが無いか読めません: $1" >&2
    exit 1
  fi
  if [ ! -s "$1" ]; then
    echo "エラー: 入力ファイルが空です: $1" >&2
    exit 1
  fi
}

# 共通の読み取り部分。mode=latest は有効な決定の本文を出す。
# mode=table は「識別子<TAB>決めた日時<TAB>状態」を出す（状態は active / superseded）。
PARSE_AWK='
function is_id(s) {
  return s ~ /^DEC-[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]-[0-9][0-9][0-9]$/
}
function trim(s) { sub(/^[ \t]+/, "", s); sub(/[ \t]+$/, "", s); return s }
function fail(msg) { print "形式不正: " msg > "/dev/stderr"; bad = 1 }
{
  sub(/\r$/, "")
  line[NR] = $0
}
/^#/ {
  # 見出しが来たら、前の決定のかたまりは終わり
  if (cur != "") { blk_end[cur] = NR - 1; cur = "" }
}
/^## DEC-/ {
  id = $2
  if (!is_id(id)) { fail(NR "行目: 識別子の書式が DEC-YYYYMMDD-NNN ではありません"); next }
  if (id in blk_start) { fail(NR "行目: 識別子 " id " が重複しています"); next }
  n++; order[n] = id
  blk_start[id] = NR
  cur = id
  next
}
cur != "" && /^- [a-z_]+:/ {
  key = $0; sub(/^- /, "", key); sub(/:.*/, "", key)
  val = $0; sub(/^- [a-z_]+:/, "", val); val = trim(val)
  if (key == "decided_at") {
    if (val !~ /^[0-9][0-9][0-9][0-9]-[0-1][0-9]-[0-3][0-9] [0-2][0-9]:[0-5][0-9] JST$/) {
      fail(NR "行目: " cur " の decided_at が YYYY-MM-DD HH:MM JST ではありません")
    } else {
      dt[cur] = substr(val, 1, 16)
    }
  } else if (key == "supersedes" || key == "superseded_by") {
    if (!is_id(val)) { fail(NR "行目: " cur " の " key " が識別子の書式ではありません") }
    else if (key == "supersedes") { sup[cur] = val } else { supby[cur] = val }
  }
}
END {
  if (cur != "") blk_end[cur] = NR
  if (n == 0) { print "形式不正: 決定（## DEC-...）が1件もありません" > "/dev/stderr"; exit 1 }
  for (i = 1; i <= n; i++) {
    id = order[i]
    if (!(id in dt)) { fail(blk_start[id] "行目: " id " に decided_at がありません"); continue }
    # 識別子の日付と決めた日時の日付が合うか
    d = dt[id]; gsub(/-/, "", d); d = substr(d, 1, 8)
    if (substr(id, 5, 8) != d) fail(blk_start[id] "行目: " id " の日付と decided_at の日付が違います")
    if ((id in sup) && !(sup[id] in blk_start)) fail(blk_start[id] "行目: " id " の supersedes が存在しない識別子を指しています")
    if ((id in supby) && !(supby[id] in blk_start)) fail(blk_start[id] "行目: " id " の superseded_by が存在しない識別子を指しています")
    if ((id in sup) && sup[id] == id) fail(blk_start[id] "行目: " id " が自分自身を置き換えています")
  }
  if (bad) exit 1
  # 置き換え済み = superseded_by がある、または他の決定の supersedes から指されている
  for (i = 1; i <= n; i++) {
    id = order[i]
    if (id in supby) gone[id] = 1
    if (id in sup) gone[sup[id]] = 1
  }
  for (i = 1; i <= n; i++) {
    id = order[i]
    if (mode == "table") {
      printf "%s\t%s\t%s\n", id, dt[id], ((id in gone) ? "superseded" : "active")
    } else if (!(id in gone)) {
      for (k = blk_start[id]; k <= blk_end[id]; k++) print line[k]
    }
  }
}
'

cmd="${1:-}"
case "$cmd" in
  latest)
    [ $# -eq 2 ] || usage
    need_file "$2"
    awk -v mode=latest "$PARSE_AWK" "$2"
    exit $?
    ;;
  stale)
    [ $# -eq 3 ] || usage
    need_file "$2"
    need_file "$3"
    table="$(awk -v mode=table "$PARSE_AWK" "$2")" || exit 1
    # 置き換え済みの識別子と決めた日時を、active-context.md の各行と固定文字列で照合する。
    # 意味の食い違いは判定しない（人、または既存の点検に任せる）。
    printf '%s\n' "$table" | awk -F '\t' '
      NR == FNR { if ($3 == "superseded") { n++; sid[n] = $1; sdt[n] = $2 } ; next }
      {
        sub(/\r$/, "")
        for (i = 1; i <= n; i++) {
          if (index($0, sid[i]) > 0) { printf "印: active-context %d行目: 置き換え済みの識別子 %s を引いています\n", FNR, sid[i]; hit = 1 }
          else if (index($0, sdt[i]) > 0) { printf "印: active-context %d行目: 置き換え済みの決定（%s）の決めた日時 %s を引いています\n", FNR, sid[i], sdt[i]; hit = 1 }
        }
      }
      END { exit (hit ? 1 : 0) }
    ' - "$3"
    exit $?
    ;;
  *)
    usage
    ;;
esac
