# 如何查看 ThinkPHP 的版本号？

我记下了两种查看方式。

1. 打开 `thinkphp\base.php`，在文件开头查找版本信息。
2. 在框架加载后，用 `echo THINK_VERSION;` 输出版本号。
