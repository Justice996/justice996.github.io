<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { AutoLink, useRoutePath } from 'vuepress/client'
import type { SidebarItem } from 'vuepress-theme-hope/client'
import { buildDirectory } from './directory'

const props = defineProps<{ items: SidebarItem[] }>()
const path = useRoutePath()
const categories = computed(() => buildDirectory(props.items))
const current = computed(() => categories.value.find(group =>
  group.entries.some(entry => entry.link === path.value),
))
const selected = ref('')
const category = computed(() => categories.value.find(group => group.text === selected.value)
  ?? current.value ?? categories.value[0])
const expanded = ref(true)
const topic = ref('')
const query = ref('')
const search = ref<HTMLInputElement>()
const list = ref<HTMLElement>()

const keywords = computed(() => query.value.trim().toLowerCase().split(/\s+/).filter(Boolean))
const searching = computed(() => keywords.value.length > 0)
const results = computed(() => {
  if (!searching.value) {
    return category.value.entries.filter(entry => !topic.value || entry.topic === topic.value)
  }
  return categories.value.flatMap(group => group.entries.filter(entry => {
    const text = [group.text, group.label, entry.topic, entry.text].join(' ').toLowerCase()
    return keywords.value.every(word => text.includes(word))
  }))
})

function chooseCategory(name: string) {
  selected.value = name
  topic.value = ''
}

function clearSearch() {
  query.value = ''
  search.value?.focus()
}

function openFirst(event: KeyboardEvent) {
  if (searching.value && !event.isComposing) list.value?.querySelector('a')?.click()
}

function showCurrent() {
  const active = list.value?.querySelector<HTMLElement>('[aria-current="page"]')
  if (list.value && active) {
    list.value.scrollTop = active.offsetTop - list.value.clientHeight / 2 + active.offsetHeight / 2
  }
}

watch(path, () => {
  selected.value = ''
  query.value = ''
  if (!current.value?.entries.some(entry => entry.link === path.value && entry.topic === topic.value)) {
    topic.value = ''
  }
})
watch([path, selected, topic, query, expanded], () => {
  if (list.value) list.value.scrollTop = 0
  if (!searching.value) showCurrent()
}, { flush: 'post' })
onMounted(showCurrent)
</script>

<template>
  <nav class="directory" aria-label="文章目录">
    <div class="directory-heading">
      <strong>文章目录</strong>
      <button v-if="!searching" type="button" :aria-expanded="expanded"
        aria-controls="directory-categories" @click="expanded = !expanded">
        {{ expanded ? '收起分类' : '展开分类' }}
        <svg viewBox="0 0 24 24" aria-hidden="true"><path :d="expanded ? 'm6 15 6-6 6 6' : 'm6 9 6 6 6-6'" /></svg>
      </button>
      <select v-if="!searching" aria-label="切换分类"
        @change="chooseCategory(($event.target as HTMLSelectElement).value)">
        <option v-for="group in categories" :key="group.text" :value="group.text" :selected="group === category">
          {{ group.label }} ({{ group.entries.length }})
        </option>
      </select>
    </div>
    <div class="directory-search">
      <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="7" /><path d="m16 16 5 5" /></svg>
      <input ref="search" v-model="query" type="search" placeholder="搜索所有标题或分类"
        aria-label="搜索所有标题或分类" @keydown.esc.stop="clearSearch" @keydown.enter="openFirst">
      <button v-if="query" type="button" aria-label="清空搜索" @click="clearSearch">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M6 18 18 6" /></svg>
      </button>
    </div>
    <div v-show="expanded && !searching" id="directory-categories">
      <button v-for="group in categories" :key="group.text" type="button"
        :aria-pressed="group === category" :title="group.text"
        @click="chooseCategory(group.text)">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path :d="group.icon" /></svg>
        {{ group.label }}
        <small>{{ group.entries.length }}</small>
      </button>
    </div>
    <div class="directory-summary">
      <strong aria-live="polite">{{ searching ? '搜索结果' : category.label }} <small>{{ results.length }}</small></strong>
      <select v-if="!searching && category.topics.length > 1" v-model="topic" aria-label="筛选专题">
        <option value="">全部专题</option>
        <option v-for="name in category.topics" :key="name" :value="name">{{ name }}</option>
      </select>
    </div>
    <div ref="list" class="directory-list">
      <template v-for="(entry, i) in results" :key="entry.link">
        <div v-if="searching && entry.category !== results[i - 1]?.category" class="directory-group">
          {{ entry.category }}
        </div>
        <div v-if="!searching && !topic && entry.topic && !entry.overview && entry.topic !== results[i - 1]?.topic"
          class="directory-group">{{ entry.topic }}</div>
        <AutoLink :config="{ text: entry.text, link: entry.link, exact: true }"
          :aria-current="path === entry.link ? 'page' : undefined"
          :class="{ overview: entry.overview && !searching }">
          {{ entry.text }}
          <svg v-if="entry.overview && !searching" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M4 12h16m-6-6 6 6-6 6" />
          </svg>
        </AutoLink>
      </template>
      <div v-if="!results.length" class="directory-empty">
        没有找到匹配的文章
        <button type="button" @click="clearSearch">清空搜索</button>
      </div>
    </div>
  </nav>
</template>

<style scoped lang="scss" src="./directory.scss"></style>
