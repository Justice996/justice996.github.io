# PHP 常用代码片段

## 获取主机名

```php
<?php
// 获取并输出主机名
$hostname = php_uname('n');
echo "Hostname: $hostname";
?>
```

## 计算代码执行时间

调试性能时，可以分别记录一段代码开始和结束的时间，再计算两者的差值。

```php
$stime=microtime(true);
// 在这里放入要计时的代码
$etime=microtime(true);
$total=$etime-$stime;
echo "<br />当前页面执行时间为：{$total} 秒";
```

## 用 cURL 调用接口

```php
$url = "http://www.php100.com/logo.gif";
$ch = curl_init();
curl_setopt ($ch, CURLOPT_URL, $url);
curl_setopt ($ch, CURLOPT_RETURNTRANSFER, 1);
curl_setopt ($ch, CURLOPT_CONNECTTIMEOUT,10);
$img = curl_exec($ch);
```

- [PHP 调用接口示例（一）](https://blog.xiaohuwei.cn/amp/279.html)
- [PHP 调用接口示例（二）](https://www.jb51.net/article/72552.htm)

## 获取时间戳

[今天、昨天、上周和本月的起止时间戳](https://www.cnblogs.com/rainblack/p/4924581.html)

## 生成 32 位字符串

```php
$token=md5(time().mt_rand(0,1000));
```

## 获取客户端 IP 地址

```php
$ip=get_client_ip();
```

## 判断请求使用的是 HTTP 还是 HTTPS

```php
$http_type = ((isset($_SERVER['HTTPS']) && $_SERVER['HTTPS'] == 'on') || (isset($_SERVER['HTTP_X_FORWARDED_PROTO']) 
&& $_SERVER['HTTP_X_FORWARDED_PROTO'] == 'https')) ? 'https://' : 'http://';
halt($http);
```

## 获取新增记录的 ID

```php
Db::name('user')->insert($data);
$userId = Db::name('user')->getLastInsID();
```

## FastAdmin 页面访问流程

1. 控制器先执行 `if ($this->request->isAjax())` 分支之外的代码。
2. 页面加载 JavaScript，渲染视图。
3. 前端发起 Ajax 请求，控制器执行对应分支里的代码。
4. 页面根据返回的数据更新视图。
