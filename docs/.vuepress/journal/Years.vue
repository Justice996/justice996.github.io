<script setup lang="ts">
import { computed, ref } from 'vue'
import { RouteLink } from 'vuepress/client'
import { years, posts } from './posts'
import summaries from './years.json'
import { useDraft } from './drafts'
import Editor from './Editor.vue'
import Icon from './Icon.vue'

const { items, local, message, save, download } = useDraft('years.json', summaries)
const all = computed(() => [...new Set([...years, ...items.value.map(item => item.year)])].sort().reverse())
const year = ref(all.value[0])
const articles = computed(() => posts.filter(p => p.date.startsWith(year.value)))
const summary = computed(() => items.value.find(item => item.year === year.value))
const highlights = computed(() => articles.value.filter(p => summary.value?.links.includes(p.path)))
const title = ref('')
const text = ref('')
const editing = ref('')
function edit() {
  title.value = summary.value?.title || ''
  text.value = summary.value?.text || ''
  editing.value = year.value
}
function update() {
  const entry = { year: editing.value, title: title.value.trim(), text: text.value.trim(),
    links: items.value.find(s => s.year === editing.value)?.links ?? [] }
  save([entry, ...items.value.filter(s => s.year !== entry.year)].sort((a, b) => b.year.localeCompare(a.year)))
  year.value = entry.year
}
</script>

<template>
  <div class="j-row j-tabs" aria-label="选择年份">
    <button v-for="y in all" :key="y" :aria-pressed="y === year" @click="year = y">{{ y }}</button>
  </div>
  <section class="j-recap">
    <div class="j-heading">
      <h2>{{ summary?.title || year + ' 年的记录' }}</h2>
      <RouteLink :to="'/archive.html?year=' + year">{{ articles.length }} 篇文章 <Icon name="arrow" /></RouteLink>
    </div>
    <p v-if="summary">{{ summary.text }}</p>
    <div v-if="articles.length" class="j-references">
      <RouteLink v-for="p in highlights.length ? highlights : articles.slice(0, 3)" :key="p.path" :to="p.path">
        {{ p.title }} <Icon name="arrow" />
      </RouteLink>
    </div>
  </section>
  <Editor v-if="local" :key="year" label="写年度总结" :message="message" @download="download">
    <button class="j-link" @click="edit">载入 {{ year }} 年的内容</button>
    <form @submit.prevent="update">
      <input v-model="editing" required pattern="[1-9][0-9]{3}" placeholder="年份" aria-label="总结年份">
      <input v-model="title" required placeholder="年度标题" aria-label="年度标题">
      <textarea v-model="text" required rows="6" placeholder="这一年有哪些改变？" aria-label="年度总结正文" />
      <button class="j-btn primary" :disabled="!text.trim() || !title.trim()">保存到本机</button>
    </form>
  </Editor>
</template>
