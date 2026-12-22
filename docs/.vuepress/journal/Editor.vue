<script setup lang="ts">
defineProps<{ label: string, message: string }>()
defineEmits<{ download: [] }>()
</script>

<template>
  <div class="j-editor">
    <details>
      <summary>{{ label }} <small>仅本机</small></summary>
      <slot />
      <button type="button" class="j-link" @click="$emit('download')">导出 JSON</button>
    </details>
    <small role="status">{{ message }}</small>
  </div>
</template>
