---
title: 在树莓派 4B 上安装 Node.js
---

## 安装和检查版本

下面是当时的安装记录。命令里的 `10.x` 是示例版本，我实际装的是 Node.js 20。

```bash
curl -sL https://deb.nodesource.com/setup_10.x | sudo bash -
sudo apt install nodejs
nodejs -v
```

这里有个坑。我当时用 `node` 启动不了，换成 `nodejs` 才能跑起来，原因还没弄清楚。

## 找不到 npm 怎么办？

先用 `which npm` 查看可执行文件的路径。我这台树莓派上返回的是 `/usr/bin/npm`，于是给它设了个别名。

```bash
alias npm='/usr/bin/npm'
```

这样就能在当前终端里使用 `npm` 了。
