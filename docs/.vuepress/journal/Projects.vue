<script setup lang="ts">
import { RouteLink } from 'vuepress/client'
import Icon from './Icon.vue'

const projects = [
  { name: '腹式呼吸', icon: 'air', path: '/breathing.html', detail: '跟着湖面上的圆圈吸气、呼气。可以切换节奏和练习时长。' },
  { name: '今天吃什么', icon: 'food', path: '/howtoeat.html', detail: '拿不定主意的时候，随机抽一道菜，帮下一顿饭做个决定。' },
  { name: '贪吃蛇', icon: 'game', path: '/snake.html', detail: '用一局经典的贪吃蛇，给写代码的间隙换换节奏。' },
  { name: '我的订阅', icon: 'rss', path: '/subscribe.html', detail: '把常读的博客、周刊和 Hacker News 双语标题汇到一页，每天早上更新。' },
] as const
</script>

<template>
  <div class="j-projects">
    <RouteLink v-for="project in projects" :key="project.path" :to="project.path">
      <div class="j-heading"><Icon :name="project.icon" /><Icon name="arrow" /></div>
      <h2>{{ project.name }}</h2>
      <p>{{ project.detail }}</p>
    </RouteLink>
  </div>
</template>
