### justice的博客

**如果觉得不错，点个star吧 😃**
[博客传送门->](https://justice996.github.io/)

#### 运行项目

##### 安装pnpm(如果没有安装的话)
> npm install -g pnpm

##### 安装依赖
> pnpm install

##### 本地预览

运行 `pnpm docs:dev`。需要核对静态产物时，使用独立目录，避免覆盖仓库中已有的构建文件。

```powershell
pnpm docs:build --dest .cache/justice-site --temp .cache/justice-verify-temp
python -m http.server 4173 --bind 127.0.0.1 --directory .cache/justice-site
```

#### 维护博客

- 时间轴、随机阅读和 `/rss.xml` 共用文章清单。新文章放入 `docs/.vuepress/sidebar.ts` 后重新构建。建议在 Markdown 文件头写 `date: 2026-01-01` 这样的发布日期。未填写时优先采用 Git 首次提交日期，克隆仓库时需要完整历史。还没提交的新文章请先填写日期。
- 设置 `article: false` 或 `draft: true` 可从上述清单移除页面，单独设置 `rss: false` 只从 RSS 移除。公开目录里的文件仍可通过原网址访问，私密内容请勿放进 `docs`。
- 本站 RSS 输出最新 30 篇文章的标题、分类、时间和原文链接，与「我的订阅」里的外部来源分开。
- 碎碎念、年度总结、书架分别使用 `docs/.vuepress/journal/` 里的 `thoughts.json`、`years.json` 和 `books.json`。原文链接使用站内路径。书的 `status` 可填「在读」「已读」「想读」，`rating` 可填 1 到 5，未确认时留空。
- 在 localhost 或 127.0.0.1 下可以展开各页编辑器，改动仅存于当前浏览器和端口。要保留到项目，请在对应编辑器中点「导出 JSON」，检查内容后替换同名文件并重新构建。已有本机草稿会优先显示，可用无痕窗口查看仓库版本。
- 作品集条目在 `docs/.vuepress/journal/Projects.vue`，首页选读在 `Overview.vue`。原有雪景使用 `/bgImg/bg.png`。

#### 本地检查

安装 Python Playwright 和 Chrome 后，运行 `python -B scripts/test_journal.py .cache/justice-site` 与 `python -B scripts/test_breathing.py .cache/justice-site`。测试使用临时浏览器环境。
