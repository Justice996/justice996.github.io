// @ts-ignore
import { defineUserConfig } from 'vuepress'
// @ts-ignore
import { hopeTheme } from "vuepress-theme-hope";
// @ts-ignore
import { viteBundler } from '@vuepress/bundler-vite'
import { sidebar } from './sidebar'
import { journal, origin } from './journal'

const archive = journal()

export default defineUserConfig({
    lang: 'zh-CN',
    title: 'Justice的博客',
    description: '我在感觉良好的状态下进行改变，效果最佳。',
    head: [
        ['link', { rel: 'icon', href: '/images/favicon.ico' }],
        ['link', { rel: 'alternate', type: 'application/rss+xml', title: 'Justice的博客', href: '/rss.xml' }],
    ],
    plugins: [archive.plugin],
    bundler: viteBundler({
        viteOptions: {
            css: { preprocessorMaxWorkers: 0 },
            build: { rollupOptions: { maxParallelFileOps: 16 } },
            plugins: [{
                name: 'justice-rss-dev',
                configureServer(server) {
                    server.middlewares.use('/rss.xml', (_req, res) => {
                        res.setHeader('Content-Type', 'application/rss+xml; charset=utf-8')
                        res.end(archive.getFeed())
                    })
                },
            }],
        },
        vuePluginOptions: {},
      }),
    theme: hopeTheme({
        hostname: origin + '/',
        // 全局禁用编辑链接
        editLink: false,
        // 确保导航栏显示
        navbar: [
            { text: '文章目录', link: '/guide/' },
            { text: '时间轴', link: '/archive.md' },
            { text: '碎碎念', link: '/thoughts.md' },
            { text: '年度总结', link: '/years.md' },
            { text: '书架', link: '/books.md' },
            { text: '作品集', link: '/projects.md' },
            { text: '我的订阅', link: '/subscribe.md' },
            { text: '工具箱', children: [
                { text: '贪吃蛇', link: '/snake.md' },
                { text: '今天吃什么', link: '/howtoeat.md' },
                { text: '腹式呼吸', link: '/breathing.md' },
            ] },
        ],
        // 明确设置导航栏显示
        navbarLayout: {
            start: ["Brand"],
            center: [],
            end: ["Links", "Search", "Outlook", "Repo"],
        },
        sidebar: sidebar,
        markdown: {
            component: true,
          },     
        plugins: {
            // 站内图标均使用本地 SVG，避免每次打开页面都请求外部字体脚本。
            icon: { assets: [] },
            blog: {
                excerptLength: 0,
              },
            comment: {
              // 选择一个评论服务
              provider: "Giscus",
              repo: "Justice996/justice996.github.io",
              repoId: "R_kgDOJ1ivvQ",
              category: "Announcements",
              categoryId: "DIC_kwDOJ1ivvc4CZHRk",
            },
            docsearch:{
                appId: 'JP2DLPFM6S',
                apiKey: '8ff7660a6e94d8542475bf886be9bc39',
                indexName: 'justice996io',
            }
          },
    }),

})
