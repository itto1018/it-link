@AGENTS.md

## Claude Code 固有

- ルール本文は上の `AGENTS.md` が正。ここには Claude Code 固有の事項だけ書く。
- ガードレールは `.claude/settings.json` に定義している。
  - `permissions.deny`: force push、`main` への push、`--no-verify`、`git reset --hard` / `git clean`、`.env` の読み取りなどを拒否
  - `permissions.ask`: PR マージ、ブランチ削除、`gh api` での DELETE を確認制にする
  - `hooks`: `.claude/hooks/guard-git.sh` が、`main` 上での `git commit` / `git push` と `main` 宛ての push を止める
- ガードレールに止められたら回避せず、`feature/<内容>` ブランチに切り替えて作業する。回避が必要だと思ったらユーザーに相談する。
- 個人用の設定は `.claude/settings.local.json`（git 管理外）に書く。
