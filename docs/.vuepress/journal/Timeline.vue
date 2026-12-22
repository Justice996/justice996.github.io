<script setup lang="ts">
import { computed, ref } from 'vue'
import { RouteLink, useRoute } from 'vuepress/client'
import RandomRead from './RandomRead.vue'
import Icon from './Icon.vue'
import PostList from './PostList.vue'
import { posts, years } from './posts'

const categories = [...new Set(posts.map(p => p.category))]
const query = ref('')
const selected = String(useRoute().query.year || '')
const year = ref(years.includes(selected) ? selected : '')
const category = ref('')
const results = computed(() => {
  const tokens = query.value.trim().toLowerCase().split(/\s+/)
  return posts.filter(p => p.date.startsWith(year.value)
    && (!category.value || category.value === p.category)
    && tokens.every(word => [p.title, p.category, p.topic].join(' ').toLowerCase().includes(word)))
})
const groups = computed(() => years.map(name => ({
  name, items: results.value.filter(p => p.date.startsWith(name)),
})).filter(group => group.items.length))
function clear() {
  query.value = year.value = category.value = ''
}
</script>

<template>
  <div class="j-row j-tools">
    <label class="j-search">
      <Icon name="search" />
      <input v-model="query" type="search" placeholder="搜索标题、专题或分类" aria-label="搜索文章">
    </label>
    <select v-model="year" aria-label="年份">
      <option value="">全部年份</option>
      <option v-for="name in years" :key="name">{{ name }}</option>
    </select>
    <select v-model="category" aria-label="分类">
      <option value="">全部分类</option>
      <option v-for="name in categories" :key="name">{{ name }}</option>
    </select>
    <RandomRead :pool="results" />
  </div>
  <div class="j-row j-count">
    <span aria-live="polite">{{ results.length ? '共 ' + results.length + ' 篇文章' : '没有匹配的文章' }}</span>
    <button v-if="query || year || category" type="button" @click="clear">清除筛选</button>
    <RouteLink to="/guide/">分类目录 <Icon name="arrow" /></RouteLink>
  </div>
  <section v-for="group in groups" :key="group.name" class="j-year">
    <h2>{{ group.name }} <small>{{ group.items.length }} 篇</small></h2>
    <PostList :items="group.items" compact />
  </section>
</template>
