<script setup lang="ts">
const paths = {
  arrow: 'M4 12h16m-6-6 6 6-6 6',
  shuffle: 'M3 6h2c5 0 9 12 14 12h2m-3-3 3 3-3 3M3 18h2q2 0 5-4m4-5q3-3 5-3h2m-3-3 3 3-3 3',
  rss: 'M4 4a16 16 0 0 1 16 16M4 10a10 10 0 0 1 10 10M6 19a1 1 0 1 1-2 0 1 1 0 0 1 2 0',
  clock: 'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 6v6l4 2',
  note: 'M20 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h7m-3 8L19 2l3 3-10 10-4 1Z',
  books: 'M3 4h4v16H3zM7 6h4v14H7zm6 0 4-1 4 14-4 1z',
  star: 'm12 2 3.2 6.5 7 1-5.1 5 1.2 7-6.3-3.3-6.3 3.3 1.2-7-5.1-5 7-1Z',
  food: 'M2 11h20a10 10 0 0 1-20 0ZM7 8c2-2-2-3 0-5m5 5c2-2-2-3 0-5m5 5c2-2-2-3 0-5',
  air: 'M3 8h10a3 3 0 1 0-3-3M2 12h17a3 3 0 1 0-3-3M4 16h10a3 3 0 1 1-3 3',
  game: 'M7 5h10c3 0 4 3 5 11 0 5-4 4-7 0H9c-3 4-7 5-7 0C3 8 4 5 7 5Zm-2 6h5M7.5 8.5v5M15 12h.2m2.8-3h.2',
  search: 'M17 10A7 7 0 1 1 3 10a7 7 0 0 1 14 0Zm-2 5 6 6',
}
defineProps<{ name: keyof typeof paths }>()
</script>

<template>
  <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none"
    stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
    <path :d="paths[name]" />
  </svg>
</template>
