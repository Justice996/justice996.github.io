# 企业微信自建应用怎么在本地调试？

我们开发的自建应用只有一个认证域名。我用 Charles 做请求映射，这样在本地调试时，企业微信的接口和自己的接口都能用。

## 在 Charles 里设置映射

先在代理菜单里找到 Windows 代理设置。

![Charles 的 Windows Proxy 菜单](https://cdn.jsdelivr.net/gh/Justice996/picx-images-hosting@master/image.4e1ns7bmpu00.webp)

接着打开 `Map Remote`。

![Tools 菜单中的 Map Remote 选项](https://cdn.jsdelivr.net/gh/Justice996/picx-images-hosting@master/image.5zapj3tchvc0.webp)

点击 `Add`，新增一条映射规则。

![Map Remote 的规则列表](https://cdn.jsdelivr.net/gh/Justice996/picx-images-hosting@master/image.6zdcmtd9oyw0.webp)

在上面填写已认证的域名，在下面填写本地服务的地址和端口。

![认证域名与本地服务地址的映射示例](https://cdn.jsdelivr.net/gh/Justice996/picx-images-hosting@master/image.7e6qantlsvg0.webp)

## 在企业微信里调试

保存配置，启动本地服务，再打开电脑端企业微信访问应用。

- [企业微信本地开发配置参考](https://blog.csdn.net/weixin_40816738/article/details/122431390)
