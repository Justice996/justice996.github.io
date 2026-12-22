# Vue 项目更新后，怎样避免浏览器继续使用旧资源？

我把当时在项目里改过的两处配置记在这里。一处针对入口页面，另一处针对打包后的 JavaScript 文件。

## 入口页面

在 `index.html` 里添加以下标签。页面实际采用的缓存策略还要看服务器返回的 HTTP 响应头。

``` html {4}
<meta http-equiv="Expires" content="0">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Cache-control" content="no-store,no-cache,must-revalidate">
<meta http-equiv="Cache" content="no-cache">
```

## 打包文件

在 `vue.config.js` 中调整输出文件名，带上哈希值和版本号。重新发布时，文件名一变，浏览器就会按新地址请求资源。

``` js
module.exports = {
    configureWebpack: {
      output: { // 输出重构  打包编译后的 文件名称  【模块名称.版本号.时间戳】
           filename: `js/[name].[hash].${version}.js`,
           chunkFilename: `js/[id].[hash].${version}.js`
      },
      }
  },
```

## 参考资料

- [HTTP 缓存机制详解](https://juejin.cn/post/7074924039348699167)
- [RFC 7234：HTTP/1.1 缓存](https://datatracker.ietf.org/doc/html/rfc7234)
- [轻松理解 HTTP 缓存策略](https://segmentfault.com/a/1190000038562294)
- [浏览器的协商缓存与强制缓存](https://www.cnblogs.com/tugenhua0707/p/10807289.html)
