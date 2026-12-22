<script setup lang="ts">
import { RouteLink } from 'vuepress/client'
import type { Post } from './posts'
defineProps<{ items: Post[], compact?: boolean }>()
</script>

<template>
  <ul class="j-list">
    <li v-for="item in items" :key="item.path">
      <RouteLink :to="item.path">
        <time :datetime="item.date">{{ compact ? item.date.slice(5) : item.date }}</time>
        <span>{{ item.title }}</span>
        <small :class="{ reading: item.category === '阅读', life: item.category === '生活' }">
          {{ item.topic || item.category }}
        </small>
      </RouteLink>
    </li>
  </ul>
</template>
