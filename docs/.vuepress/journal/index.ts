import { execFileSync } from 'node:child_process'
import { writeFile } from 'node:fs/promises'
import type { App, Plugin } from 'vuepress'
import { sidebar } from '../sidebar'

export const origin = 'https://justice996.github.io'
type Entry = { text: string, link?: string, children?: Entry[] }
type Post = { title: string, path: string, category: string, topic: string, date: string, feed: boolean }

// 仅收录已放进目录的正文。保留旧日记的原始链接，不在推荐、归档或订阅中重新展示。
const omitted = new Set([
  'life/aboutMe.md', 'life/catpoop.md', 'life/strayCatIshomeCat.md',
  'life/strayCat.md', 'life/strayCat2.md', 'life/strayCat3.md', 'life/strayCat4.md',
  'skill/js/js.md', 'skill/java/javaLog.md', 'skill/php/README.md', 'skill/wecom/README.md',
  'systemStructure/init.md',
])

const labels: Record<string, string> = {
  'vibecoding提示词合集': '提示词', 'windows相关': 'Windows', 'ai回答问题': 'AI 问答',
}
const titles: Record<string, string> = {
  'skill/java/javaBackend01.md': 'Java 后端复习笔记（上）· 语言基础与 Spring 核心',
  'skill/java/javaBackend02.md': 'Java 后端复习笔记（下）· 数据层、事务与分布式一致性',
  'read/manself.md': '《人的自我寻求》读书笔记',
}

function initialDates(source: string) {
  const dates = new Map<string, string>()
  // 一次读取整个目录的新增记录，避免每一页单独启动 git。
  try {
    const history = execFileSync('git', [
      '-c', 'core.quotepath=false', 'log', '--relative', '--reverse', '--find-renames', '--diff-filter=AR',
      '--format=%as', '--name-status', '--', '*.md',
    ], { cwd: source, encoding: 'utf8' })
    let date = ''
    for (const line of history.split(/\r?\n/)) {
      if (/^\d{4}-\d\d-\d\d$/.test(line)) date = line
      else if (line) {
        const [status, file, renamed] = line.split('\t')
        if (status === 'A') dates.set(file, date)
        if (status.startsWith('R')) dates.set(renamed, dates.get(file) ?? date)
      }
    }
  } catch {
    console.warn('未能读取 Git 历史，将使用文章或 VuePress 的日期。')
  }
  return dates
}

function collect(app: App): Post[] {
  const dates = initialDates(app.dir.source())
  const pages = new Map(app.pages.map(page => [page.filePathRelative, page]))
  const posts = new Map<string, Post>()
  function visit(entry: Entry, category: string, topic = '') {
    if (entry.children?.length) {
      for (const child of entry.children) visit(child, category, entry.text)
    }
    if (!entry.link?.startsWith('/')) return
    const file = entry.link.slice(1).replace(/\/$/, '/README.md')
    const page = pages.get(file)
    if (!page || omitted.has(file) || page.frontmatter.article === false || page.frontmatter.draft) return
    const date = page.frontmatter.date ? page.date : dates.get(file) ?? page.date
    if (!date || Number.isNaN(Date.parse(date))) {
      console.warn(`跳过未填写日期且无 Git 记录的文章：${file}`)
      return
    }
    posts.set(page.path, {
      path: page.path,
      title: String(page.frontmatter.title || titles[file] || entry.text).replace(/<</g, '《').replace(/>>/g, '》'),
      category, topic, date: date.slice(0, 10),
      feed: page.frontmatter.rss !== false && category !== 'AI 问答' && file !== 'read/readNote.md',
    })
  }
  for (const group of sidebar) {
    for (const child of group.children) visit(child, labels[group.text] ?? group.text)
  }
  return [...posts.values()].sort((a, b) => b.date.localeCompare(a.date))
}

function xml(value: string) {
  return value.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
}

function rss(posts: Post[]) {
  const items = posts.filter(post => post.feed).slice(0, 30).map(post => {
    const url = xml(new URL(post.path, origin).href)
    return `  <item>
    <title>${xml(post.title)}</title>
    <link>${url}</link>
    <guid isPermaLink="true">${url}</guid>
    <category>${xml(post.category)}</category>
    <pubDate>${new Date(post.date + 'T00:00:00+08:00').toUTCString()}</pubDate>
  </item>`
  })
  return `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Justice的博客</title>
  <link>${origin}/</link>
  <atom:link href="${origin}/rss.xml" rel="self" type="application/rss+xml"/>
  <description>Justice 的技术笔记、阅读和生活随笔</description>
  <language>zh-CN</language>
${items.join('\n')}
</channel>
</rss>
`
}

export function journal() {
  let feed = ''
  const plugin: Plugin = {
    name: 'justice-journal',
    extendsPage(page) {
      if (!page.filePathRelative || page.path === '/404.html') return
      const head = page.frontmatter.head ??= []
      if (!head.some(([tag, attrs]) => tag === 'link' && attrs.rel === 'canonical')) {
        head.push(['link', { rel: 'canonical', href: new URL(page.path, origin).href }])
      }
    },
    async onPrepared(app) {
      const posts = collect(app)
      feed = rss(posts)
      await app.writeTemp('journal.json', JSON.stringify(posts))
    },
    async onGenerated(app) {
      await writeFile(app.dir.dest('rss.xml'), feed)
    },
  }
  return { plugin, getFeed: () => feed }
}
