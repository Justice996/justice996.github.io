<script setup lang="ts">
import { computed, ref } from 'vue'
import { RouteLink } from 'vuepress/client'
import books from './books.json'
import { useDraft } from './drafts'
import Editor from './Editor.vue'

type Book = { title: string, author: string, path?: string, status?: string, rating?: number }
const { items, local, message, save, download } = useDraft<Book>('books.json', books)
const statuses = ['在读', '已读', '想读']
const filter = ref('全部')
const filtered = computed(() => items.value.filter(b => filter.value === '全部' || b.status === filter.value))
const title = ref('')
const author = ref('')
const status = ref('想读')
function add() {
  if (!title.value.trim()) return
  save([{ title: title.value.trim(), author: author.value.trim(), status: status.value }, ...items.value])
  title.value = author.value = ''
  filter.value = '全部'
}
function revise(book: Book, patch: Partial<Book>) {
  save(items.value.map(b => b === book ? { ...b, ...patch } : b))
}
</script>

<template>
  <div class="j-row j-tabs" aria-label="阅读状态">
    <button v-for="s in ['全部', ...statuses]" :key="s" :aria-pressed="filter === s" @click="filter = s">{{ s }}</button>
  </div>
  <Editor v-if="local" label="添加书籍" :message="message" @download="download">
    <form @submit.prevent="add">
      <input v-model="title" required placeholder="书名" aria-label="书名">
      <input v-model="author" placeholder="作者" aria-label="作者">
      <select v-model="status" aria-label="新书状态"><option v-for="s in statuses" :key="s">{{ s }}</option></select>
      <button class="j-btn primary" :disabled="!title.trim()">保存到本机</button>
    </form>
  </Editor>
  <p v-if="!filtered.length" class="j-empty">还没有标为「{{ filter }}」的书。<button @click="filter = '全部'">查看全部</button></p>
  <div class="j-books">
    <article v-for="book in filtered" :key="book.title + book.author">
      <div class="j-cover" aria-hidden="true">{{ book.title.split('：')[0] }}</div>
      <div>
        <h2>{{ book.title }}</h2>
        <p>{{ book.author }}</p>
        <div v-if="local" class="j-rating">
          <select :aria-label="book.title + '阅读状态'" :value="book.status || ''"
            @change="revise(book, {status: ($event.target as HTMLSelectElement).value})">
            <option value="">未标记</option>
            <option v-for="s in statuses" :key="s">{{ s }}</option>
          </select>
          <select :aria-label="book.title + '评分'" :value="book.rating || 0"
            @change="revise(book, {rating: Number(($event.target as HTMLSelectElement).value)})">
            <option value="0">未评分</option>
            <option v-for="n in 5" :key="n" :value="n">{{ n }} 星</option>
          </select>
        </div>
        <p v-else>{{ book.status || '有笔记' }} · {{ book.rating ? '★'.repeat(book.rating) : '未评分' }}</p>
        <RouteLink v-if="book.path" :to="book.path">读书笔记 ↗</RouteLink>
      </div>
    </article>
  </div>
</template>
