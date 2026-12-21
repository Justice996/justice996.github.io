import type { SidebarItem } from 'vuepress-theme-hope/client'

// 窄屏使用短名称，原分类名仍可用于搜索。新分类默认使用文件夹图标。
const categories: Record<string, { label?: string, icon: string }> = {
  技术: { icon: 'm7 7-5 5 5 5m10-10 5 5-5 5M14 4l-4 16' },
  vibecoding提示词合集: { label: '提示词', icon: 'M10 4c1 6 2 7 8 8-6 1-7 2-8 8-1-6-2-7-8-8 6-1 7-2 8-8Zm9-2v6m-3-3h6m-3 12v4m-2-2h4' },
  windows相关: { label: 'Windows', icon: 'M3 5l18-3v20L3 19ZM3 12h18M11 4v16' },
  系统架构: { icon: 'M9 3h6v5H9zM3 16h6v5H3zm12 0h6v5h-6zM12 8v4m-6 4v-4h12v4' },
  ai回答问题: { label: 'AI 问答', icon: 'M5 4h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-6 4V6a2 2 0 0 1 2-2Zm3 5h8m-8 4h5' },
  网络安全: { icon: 'M12 2 3.5 6v6q.5 6 8.5 10 8-4 8.5-10V6ZM8 12l3 3 5-6' },
  生活: { icon: 'M3 8h14v6a6 6 0 0 1-6 6H9a6 6 0 0 1-6-6Zm14 1h1a3 3 0 0 1 0 6h-1M6 3v2m4-2v2m4-2v2' },
  学英语: { icon: 'M2 18 8 5l6 13M4 14h8m4-4c5-2 6 1 6 3v5m0-5c-9-1-7 9 0 4' },
  阅读: { icon: 'M12 6Q8 3 2 4v15q6-1 10 2 4-3 10-2V4q-6-1-10 2Zm0 0v15' },
  娱乐: { icon: 'M7 6h10c3 0 4 3 5 11q0 5-6-1H8q-6 6-6 1C3 9 4 6 7 6Zm-2 5h5m-2.5-2.5v5M16 12h.1M18 10h.1' },
  树莓派: { icon: 'M5 5h14v14H5zM9 9h6v6H9zM9 2v3m6-3v3M9 19v3m6-3v3M2 9h3m-3 6h3m14-6h3m-3 6h3' },
  厨艺入门: { icon: 'M6 15a5 5 0 0 1 1-10 6 6 0 0 1 10 0 5 5 0 0 1 1 10v6H6Zm0 2h12' },
}

interface Entry {
  text: string
  link: string
  category: string
  topic: string
  overview: boolean
}

// 带链接的分组本身也是文章，例如「数据结构和算法」。
function collect(items: SidebarItem[], category: string, topic = ''): Entry[] {
  const entries: Entry[] = []
  for (const item of items) {
    const children = 'children' in item ? item.children : []
    const overview = children.length > 0
    const section = overview ? item.text : topic
    if (item.link) {
      entries.push({ text: item.text, link: item.link, category, topic: section, overview })
    }
    if (overview) entries.push(...collect(children, category, section))
  }
  return entries
}

export function buildDirectory(items: SidebarItem[]) {
  return items.map(item => {
    const { text } = item
    const label = categories[text]?.label ?? text
    const icon = categories[text]?.icon ?? 'M2 5h8l2 3h10v12H2z'
    const entries = 'children' in item ? collect(item.children, text) : collect([item], text)
    const topics = [...new Set(entries.map(entry => entry.topic).filter(Boolean))]
    return { text, label, icon, entries, topics }
  })
}
