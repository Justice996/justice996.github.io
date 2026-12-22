# 用 Windows 自带的工具校验文件完整性

用 `certutil` 可以计算文件的哈希值。下面先写命令格式，再以 `word.txt` 和 SHA-256 为例。

```bash
  $ certutil -hashfile  <文件名>  <hash类型>
  //举例
  $ certutil -hashfile  word.txt  sha256 
```

计算完成后，把结果和文件发布方提供的同类型校验值逐位核对。

参考资料：[在 Windows 中查看文件的 MD5 和 SHA-256 值](https://blog.csdn.net/qq_42936379/article/details/134022001)
