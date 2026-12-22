<script setup lang="ts">
import { ref } from 'vue'
import { RouteLink } from 'vuepress/client'
import thoughts from './thoughts.json'
import { useDraft } from './drafts'
import Editor from './Editor.vue'

const { items, local, message, save, download } = useDraft('thoughts.json', thoughts)
const date = ref('')
const text = ref('')
function add() {
  if (!text.value.trim()) return
  const today = new Date().toLocaleDateString('sv-SE')
  save([{ date: date.value || today, text: text.value.trim(), path: '' }, ...items.value]
    .sort((a, b) => b.date.localeCompare(a.date)))
  text.value = date.value = ''
}
</script>

<template>
  <Editor v-if="local" label="写一条" :message="message" @download="download">
    <form @submit.prevent="add">
      <textarea v-model="text" rows="3" aria-label="碎碎念内容" placeholder="记下此刻的想法…" required />
      <input v-model="date" type="date" aria-label="记录日期">
      <button class="j-btn primary" :disabled="!text.trim()">保存到本机</button>
    </form>
  </Editor>
  <div class="j-notes">
    <article v-for="(item, i) in items" :key="i">
      <time>{{ item.date }}</time>
      <p>{{ item.text }}</p>
      <RouteLink v-if="item.path" :to="item.path">读原文 ↗</RouteLink>
    </article>
  </div>
</template>
