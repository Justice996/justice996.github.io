<script setup lang="ts">
import subscriptions from '../subscriptions.json'

// 将周刊的刊名和期号单独排版，其他文章保留完整标题。
const sources = subscriptions.map(source => ({
  ...source,
  articles: source.articles.map(article => {
    const issue = article.title.match(/^(.+?（第\s*\d+\s*期）)：(.+)$/)
    return { ...article, series: issue?.[1], title: issue?.[2] ?? article.title }
  }),
}))
</script>

<template>
  <section v-for="source in sources" :key="source.feed" class="subscription" :aria-label="source.name">
    <header>
      <a :href="source.site" target="_blank" rel="noopener noreferrer" class="source">
        <svg viewBox="0 0 24 24" aria-hidden="true">
          <circle cx="5" cy="19" r="1.6" fill="currentColor" stroke="none" />
          <path d="M4 11a9 9 0 0 1 9 9M4 4a16 16 0 0 1 16 16" />
        </svg>
        {{ source.name }}
      </a>
      <a :href="source.feed" target="_blank" rel="noopener noreferrer" class="feed">
        RSS 源
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 18 18 6M7 6h11v11" /></svg>
      </a>
    </header>
    <div v-if="!source.articles.length" class="empty">暂无更新，可以点击站名查看原站。</div>
    <a v-for="article in source.articles" :key="article.link" :href="article.link"
      target="_blank" rel="noopener noreferrer" class="story">
      <time :datetime="article.date">{{ article.date }}</time>
      <span class="headline">
        <small v-if="article.series">{{ article.series }}</small>
        {{ article.title }}
      </span>
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6" /></svg>
    </a>
  </section>
</template>

<style scoped lang="scss">
.subscription {
  --green: color-mix(in srgb, var(--vp-c-accent) 75%, var(--vp-c-text));
  margin-bottom: 2rem;

  svg {
    width: 1.1rem;
    height: 1.1rem;
    flex: none;
    fill: none;
    stroke: currentColor;
    stroke-width: 1.8;
    stroke-linecap: round;
    stroke-linejoin: round;
  }

  a {
    color: var(--vp-c-text);
    text-decoration: none;
    &:hover, &:focus-visible { color: var(--green); }
  }

  header, .source, .feed {
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }

  header {
    justify-content: space-between;
    margin-bottom: 0.75rem;
  }

  .source {
    font-size: 1.12rem;
    font-weight: 600;
    svg {
      width: 1.2rem;
      height: 1.2rem;
      padding: 0.55rem;
      color: var(--green);
      background: var(--vp-c-accent-soft);
      border-radius: 0.65rem;
    }
  }

  .feed {
    flex: none;
    gap: 0.2rem;
    padding: 0.5rem 0;
    font-size: 0.86rem;
    color: var(--green);
    &:hover { text-decoration: underline; }
  }

  .story {
    display: grid;
    grid-template-columns: 7rem 1fr auto;
    gap: 1rem;
    align-items: center;
    padding: 1.05rem 0;
    border-bottom: 1px solid var(--vp-c-divider);
    line-height: 1.55;
    &:hover svg { color: var(--green); }
  }

  .headline {
    font-size: 1.06rem;
    font-weight: 600;
    overflow-wrap: anywhere;
  }

  time, small, .story svg, .empty {
    color: var(--vp-c-text-mute);
    font-weight: 400;
    font-size: 0.85rem;
  }
  time { font-variant-numeric: tabular-nums; }
  small { display: block; margin-bottom: 0.15rem; }

  @media (max-width: 560px) {
    .story { grid-template-columns: 1fr auto; gap: 0.2rem 0.7rem; }
    .story svg { grid-area: 1 / 2 / 3; }
    .headline, .source { font-size: 1rem; }
  }
}
</style>
