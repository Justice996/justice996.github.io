<script setup lang="ts">
import { useRouter } from 'vuepress/client'
import { posts, type Post } from './posts'
import Icon from './Icon.vue'

const props = defineProps<{ pool?: Post[] }>()
const router = useRouter()
function read() {
  const choices = props.pool ?? posts
  if (!choices.length) return
  let candidates = choices
  try {
    const last = sessionStorage.getItem('justice-last-pick')
    if (choices.length > 1) candidates = choices.filter(p => p.path !== last)
  } catch { /* 隐私模式仍可随机阅读 */ }
  const post = candidates[Math.floor(Math.random() * candidates.length)]
  try { sessionStorage.setItem('justice-last-pick', post.path) } catch { /* 可选 */ }
  router.push(post.path)
}
</script>

<template>
  <button type="button" class="j-btn" :disabled="pool?.length === 0" @click="read">
    <Icon name="shuffle" />随机阅读
  </button>
</template>
