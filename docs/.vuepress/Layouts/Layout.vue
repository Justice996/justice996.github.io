<script setup lang="ts">
import { Layout as HopeLayout } from 'vuepress-theme-hope/client'
import ArticleDirectory from './ArticleDirectory.vue'
</script>

<template>
  <HopeLayout>
    <template #sidebarItems="items">
      <ArticleDirectory v-if="items.length" :items="items" />
    </template>
  </HopeLayout>
</template>
