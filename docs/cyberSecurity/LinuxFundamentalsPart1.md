# Linux 基础知识（一）

Linux 这个名字既指内核，也常用来指基于它构建的一系列类 UNIX 操作系统。林纳斯·托瓦兹在 1991 年发布了早期版本的 Linux 内核。不同的发行版适合不同的使用场景，这组笔记以 Ubuntu 为例。

> 课程里提到，当时的 Ubuntu Server 在只有 512 MB 内存的机器上也能运行。

## 我在哪儿，用的是哪个账号？

| 命令 | 作用 |
| --- | --- |
| `whoami` | 查看当前用户名 |
| `pwd` | 查看当前工作目录的完整路径 |
| `hostname` | 查看主机名 |
| `uname -r` | 查看 Linux 内核版本 |

## 浏览目录和文件

- `ls` 列出当前目录的内容。想看其他目录，可以直接写出目录名，比如 `ls Pictures`。
- `cd` 是 change directory 的缩写，用来切换工作目录。
- `cat` 可以把一个或多个文件的内容依次输出到终端。
- `echo` 可以输出一段文字。

## 查找文件、搜索内容、统计行数

| 要做的事 | 示例 |
| --- | --- |
| 在当前目录及其子目录中按文件名查找 | `find -name passwords.txt` |
| 找出所有以 `.txt` 结尾的文件 | `find -name '*.txt'` |
| 在访问日志中查找包含指定 IP 地址的行 | `grep "81.143.211.90" access.log` |
| 统计访问日志的行数 | `wc -l access.log` |

`find` 查找文件，`grep` 搜索文件里的内容。`wc` 可以统计行数、单词数和字节数，上面的 `-l` 表示只统计行数。

## Shell 运算符

- `&` 让命令在后台运行。比如复制大文件时，可以继续在终端里做别的事。
- `&&` 用来依次执行命令。写成 `command1 && command2` 时，只有 `command1` 成功，才会执行 `command2`。
- `>` 把输出写入文件。比如 `echo hey > welcome` 会把 `hey` 写进 `welcome`。**如果文件已经存在，原来的内容会被覆盖。**
- `>>` 把输出追加到文件末尾，保留原来的内容。

## 启动 Web 服务

`python3 -m http.server 4444`

## curl 命令

> curl -X POST http://10.10.7.7/challenges//chall1.php -d 'method=GET&file=/etc/flag1'

> curl -X POST http://10.10.189.219/challenges//chall3.php -d 'method=POST&file=../../../../etc/flag3%00' --output -
