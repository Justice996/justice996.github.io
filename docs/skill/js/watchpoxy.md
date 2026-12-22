# 怎么查看本地代理转发后的实际地址？

## Vite：在终端查看

重点看 `configure`。代理发出请求时，下面的代码会把请求方法、原始路径和转发后的地址一起打印出来。

```javascript
  proxy: {
        '/aaa': {
          target: '',
          changeOrigin: true,
          rewrite: (path) => path.replace(/^\/aaa/, ''),
          configure: (proxy, options) => {
          proxy.on('proxyReq', (proxyReq, req, res) => {
            const targetHost = proxyReq.getHeader('host');
            const path = proxyReq.path;
            const method = req.method;
            console.log(`[代理请求] ${method} ${req.url} → http://${targetHost}${path}`);
          });
        }
        },
      },
```

## webpack：在浏览器里查看

这段配置把转发后的地址写进了**响应头**。打开浏览器开发者工具，在“网络”面板选中对应的请求，查看响应头里的 `x-real-url1`。

```javascript
"/xx": {
            target: 'http://xxx.xxx.xx.xx:xx',
            changeOrigin: true,
            //浏览器控制台查看
            onProxyRes(proxyRes, req, res) {
            //这里的req.url是经过路径重写后的url
                 const realUrl = new URL(req.url || '', 'http://xxx.xx.xx.xx:xx')?.href || '';
                 proxyRes.headers['x-real-url1'] = realUrl;
            },
            pathRewrite: {
                 '^/xxx': '/bbb'
            }
        }
```
