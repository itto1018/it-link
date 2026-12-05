#!/bin/sh
# PreToolUse(Bash) ガード: main への直接 commit / push を止める。
# ルールの正本は AGENTS.md。終了コード 2 でツール呼び出しをブロックし、stderr を Claude に返す。

input=$(cat)

# git commit / git push 以外は素通し
case "$input" in
  *"git commit"*|*"git push"*) ;;
  *) exit 0 ;;
esac

deny() {
  echo "BLOCKED: $1" >&2
  echo "AGENTS.md の方針: main へ直接 commit / push しない。feature/<内容> ブランチで作業し、PR 経由で main にマージする。" >&2
  exit 2
}

branch=$(git branch --show-current 2>/dev/null)

# main 上での commit / push
if [ "$branch" = "main" ]; then
  deny "main ブランチ上での git commit / git push は禁止です。"
fi

# 別ブランチからでも main を宛先にした push（origin main / HEAD:main など）
#（&& ; | で連結された別コマンドの main は対象外にする）
if printf '%s' "$input" | grep -Eq 'git push[^"&;|]*[ :]main([ "\\&;|]|$)'; then
  deny "main を対象にした git push は禁止です。"
fi

exit 0
