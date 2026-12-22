# 向 GitHub 推送代码时总是超时怎么办？

如果已经有可用的代理，可以检查 Git 的 HTTP 代理设置。下面的地址和端口是我当时用的，配置时要换成自己的。

## 查看当前设置

```bash
git config --global http.proxy
git config --global https.proxy
```

## 设置代理

```bash
git config --global http.proxy 127.0.0.1:10809
git config --global https.proxy 127.0.0.1:10809
```

## 取消代理

```bash
git config --global --unset http.proxy
git config --global --unset https.proxy
```
