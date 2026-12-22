# Git 基本操作

## 克隆仓库

```bash
git clone https://gitee.com/用户个性地址/HelloGitee.git
```

## 设置提交者信息

```bash
git config --global user.name "你的名字或昵称"
git config --global user.email "你的邮箱"
```

## 暂存、提交和推送

下面以 `master` 分支为例。先把当前目录下的改动放进暂存区，再创建本地提交，最后推送到远程仓库。

```bash
git add .
git commit -m "my first commit"
git push origin master
```

## 多人协作时遇到推送失败怎么办？

1. 用 `git push origin <branch-name>` 推送当前分支的修改。
2. 如果提示远程分支有本地尚未包含的提交，先用 `git pull` 拉取并整合远程改动。
3. 遇到冲突时，先解决冲突，再完成本地提交。
4. 整合完成后，再执行一次 `git push origin <branch-name>`。

如果 `git pull` 提示 `no tracking information`，可以先为本地分支设置上游分支。

```bash
git branch --set-upstream-to=origin/<branch-name> <branch-name>
```

### 关于强制推送

`git push origin master --force` 和 `git push -u origin master -f` 都会强制更新远程分支。这样做可能覆盖别人的提交。遇到普通的协作冲突时，先按上面的步骤整合改动。

## 给常用命令设置别名

下面这条命令把常用的日志格式保存为别名。配置完成后，输入 `git lg` 就能查看提交记录。

```
git config --global alias.lg "log --color --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit"
```

[Git Cheat Sheet](https://liaoxuefeng.com/books/git/conclusion/git-cheat-sheet.pdf)
