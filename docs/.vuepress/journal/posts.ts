import data from '@temp/journal.json'

export type Post = { title: string, path: string, date: string, category: string, topic: string }
export const posts: Post[] = data
export const years = [...new Set(posts.map(post => post.date.slice(0, 4)))]
