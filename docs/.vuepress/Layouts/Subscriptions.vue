<script setup lang="ts">
import { ref } from 'vue'
import subscriptions from '../subscriptions.json'

interface Article {
  title: string
  titleZh?: string
  link: string
  comments?: string
  date: string
}

const selected = ref('')

// 将周刊的刊名和期号单独排版，其他文章保留完整标题。
const sources = subscriptions.map(source => ({
  ...source,
  articles: source.articles.map((article: Article) => {
    const issue = article.title.match(/^(.+?（第\s*\d+\s*期）)\s*[:：]\s*(.+)$/)
    return { ...article, series: issue?.[1], title: issue?.[2] ?? article.title }
  }),
}))
</script>

<template>
  <div class="source-filter" role="group" aria-label="筛选订阅源">
    <button type="button" :aria-pressed="!selected" @click="selected = ''">全部</button>
    <button v-for="source in sources" :key="source.feed" type="button"
      :aria-pressed="selected === source.feed" @click="selected = source.feed">
      {{ source.label }} <small>{{ source.articles.length }}</small>
    </button>
  </div>
  <section v-for="source in sources" :key="source.feed" :id="source.id"
    v-show="!selected || selected === source.feed" class="subscription" :aria-label="source.name">
    <header>
      <a :href="source.site" target="_blank" rel="noopener noreferrer" class="source">
        <svg viewBox="0 0 24 24" aria-hidden="true">
          <circle cx="5" cy="19" r="1.6" fill="currentColor" stroke="none" />
          <path d="M4 11a9 9 0 0 1 9 9M4 4a16 16 0 0 1 16 16" />
        </svg>
        {{ source.name }}
        <small v-if="source.id === 'hacker-news'">首页热门</small>
      </a>
      <a :href="source.feed" target="_blank" rel="noopener noreferrer" class="feed">
        RSS 源
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 18 18 6M7 6h11v11" /></svg>
      </a>
    </header>
    <div v-if="!source.articles.length" class="empty">暂无更新，可以点击站名查看原站。</div>
    <div v-for="article in source.articles" :key="article.link" class="story">
      <time :datetime="article.date">{{ article.date }}</time>
      <a :href="article.link" class="headline" target="_blank" rel="noopener noreferrer">
        <small v-if="article.series">{{ article.series }}</small>
        {{ article.titleZh || article.title }}
        <small v-if="article.titleZh" lang="en" class="original">{{ article.title }}</small>
      </a>
      <a v-if="article.comments" class="discussion" :href="article.comments"
        :aria-label="'查看讨论：' + article.title" target="_blank" rel="noopener noreferrer">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16a1 1 0 0 1 1 1v12H9l-6 4V5a1 1 0 0 1 1-1Z" /></svg>
        讨论
      </a>
      <svg v-else viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6" /></svg>
    </div>
  </section>
</template>

<style scoped lang="scss">
.subscription, .source-filter {
  --green: color-mix(in srgb, var(--vp-c-accent) 75%, var(--vp-c-text));
}

.source-filter {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem;
  margin: 1rem 0 1.75rem;

  button {
    padding: 0.55rem 0.75rem;
    border: 0;
    border-radius: 0.55rem;
    background: var(--vp-c-control);
    color: var(--vp-c-text);
    font: inherit;
    font-size: 0.9rem;
    cursor: pointer;
    &:hover { background: var(--vp-c-control-hover); }
    &[aria-pressed="true"] {
      color: var(--green);
      background: var(--vp-c-accent-soft);
      font-weight: 600;
    }
  }

  small { margin-left: 0.2rem; }
  @media (max-width: 420px) {
    button { padding-inline: 0.5rem; font-size: 0.83rem; }
  }
}

.subscription {
  scroll-margin-top: calc(var(--navbar-height) + 1rem);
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

  header, .source, .feed, .discussion {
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

  .feed, .discussion {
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
    border-bottom: 1px solid var(--vp-c-divider);
    line-height: 1.55;
    &:hover > svg, .discussion:hover svg { color: var(--green); }
  }

  .headline {
    padding: 1.05rem 0;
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
  .original { margin: 0.25rem 0 0; font-size: 0.92rem; }
  .source small { margin: 0; }
  .discussion, .discussion svg { color: var(--vp-c-text-mute); }
  .discussion svg { width: 1rem; }

  @media (max-width: 560px) {
    .story { grid-template-columns: 1fr auto; gap: 0 0.7rem; padding-top: 0.6rem; }
    .story > svg, .discussion { grid-area: 1 / 2; }
    .headline { grid-column: 1 / -1; padding: 0.25rem 0 0.95rem; }
    .headline, .source { font-size: 1rem; }
  }

  @media (max-width: 369px) {
    .source {
      display: grid;
      grid-template-columns: auto 1fr;
      row-gap: 0;
      svg { grid-row: span 2; }
      small { margin: 0; }
    }
  }
}
</style>
