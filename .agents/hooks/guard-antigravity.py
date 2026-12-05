"""Antigravity 用 PreToolUse ガード。ルールの正本は AGENTS.md。

拒否は {"decision":"deny"}、確認は {"decision":"force_ask"} を出力する。
異論がないときは何も出力しない（{} は拒否扱い、allow は権限確認を飛ばすため）。
判定するのは toolCall.args.CommandLine だけ。
"""
import json
import shlex
import subprocess
import sys

PROTECTED = {"main", "production"}


def current_branch(cwd):
    try:
        return subprocess.run(
            ["git", "branch", "--show-current"],
            cwd=cwd or None, capture_output=True, text=True, timeout=5,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def split_commands(line):
    lex = shlex.shlex(line.replace("\n", " ; "), posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    command = []
    for token in lex:
        if token and set(token) <= set("();&|"):
            yield command
            command = []
        else:
            command.append(token)
    yield command


def judge(tokens, cwd):
    """1 コマンド分を判定して (decision, reason) か None を返す。"""
    if "gh" in tokens:
        rest = tokens[tokens.index("gh") + 1:]
        if rest[:2] == ["repo", "delete"]:
            return "deny", "リポジトリの削除は禁止です。"
        if rest[:2] == ["pr", "merge"] or (rest[:1] == ["api"] and "DELETE" in rest):
            return "force_ask", "PR のマージと削除操作はユーザーの確認が必要です。"
    if "git" not in tokens:
        return None
    args = tokens[tokens.index("git") + 1:]
    # git -C <dir> -c <k=v> <subcommand> の形に対応する
    while args and args[0].startswith("-"):
        if args[0] == "-C" and len(args) > 1:
            cwd = args[1] if args[1].startswith("/") else f"{cwd or '.'}/{args[1]}"
        args = args[2:] if args[0] in ("-C", "-c") else args[1:]
    if not args:
        return None
    sub, rest = args[0], args[1:]
    short = "".join(a[1:] for a in rest if a.startswith("-") and not a.startswith("--"))

    if sub in ("commit", "push") and "--no-verify" in rest:
        return "deny", "--no-verify でのフック回避は禁止です。"
    if sub == "commit":
        if "n" in short.split("m")[0]:
            return "deny", "git commit -n（--no-verify）は禁止です。"
        if current_branch(cwd) == "main":
            return "deny", "main への直接 commit は禁止です。feature/<内容> ブランチで作業してください。"
    if sub == "push":
        if "f" in short or any(a.startswith(("--force", "+")) or a == "--mirror" for a in rest):
            return "deny", "force push は禁止です。"
        targets = {a.split(":")[-1].replace("refs/heads/", "") for a in rest}
        if targets & PROTECTED or current_branch(cwd) == "main":
            return "deny", "main / production への push は禁止です。feature ブランチから PR を作成してください。"
        if "--delete" in rest or "d" in short or any(a.startswith(":") for a in rest):
            return "force_ask", "リモートブランチの削除はユーザーの確認が必要です。"
    if sub == "reset" and "--hard" in rest:
        return "deny", "git reset --hard は禁止です。"
    if sub == "clean":
        return "deny", "git clean は禁止です。"
    if sub == "branch" and ("d" in short.lower() or "--delete" in rest):
        return "force_ask", "ブランチの削除はユーザーの確認が必要です。"
    return None


def main():
    payload = json.load(sys.stdin)
    call = payload.get("toolCall") or {}
    args = call.get("args") or {}
    line = args.get("CommandLine") or ""
    cwd = args.get("Cwd") or payload.get("cwd")
    try:
        results = [r for r in (judge(c, cwd) for c in split_commands(line)) if r]
    except ValueError:
        results = [("force_ask", "コマンドを解析できないため確認が必要です。")]
    if results:
        # deny を force_ask より優先する
        decision, reason = sorted(results, key=lambda r: r[0] != "deny")[0]
        print(json.dumps({"decision": decision, "reason": reason}, ensure_ascii=False))


if __name__ == "__main__":
    main()
