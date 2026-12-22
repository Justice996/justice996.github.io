<script setup lang="ts">
import { RouteLink } from 'vuepress/client'
import Icon from './Icon.vue'
import PostList from './PostList.vue'
import { posts } from './posts'
import { useDraft } from './drafts'
import thoughts from './thoughts.json'

const { items } = useDraft('thoughts.json', thoughts)
const picks = [
  { path: '/skill/java/javaBackend02.html', title: '四个测试都通过了，代码为什么还有错？', label: 'Java 后端复习笔记', intro: '搜索框里输入一个百分号，精确匹配竟然查出了整张表。' },
  { path: '/skill/recursive/recursiveLog.html', title: '第一次独立写出递归', label: '递归学习日志', intro: '从数组求和与阶乘开始，记下写错的地方和读懂报错的过程。' },
  { path: '/life/thinkMyself.html', title: '我真的只能做八个引体向上吗？', label: '生活随笔', intro: '从一次锻炼说起，聊聊面对新知识时给自己设下的限制。' },
]
</script>

<template>
  <div class="j-overview">
    <section>
      <div class="j-heading">
        <h2><Icon name="clock" />最近文章</h2>
        <RouteLink to="/archive.html">全部文章<Icon name="arrow" /></RouteLink>
      </div>
      <PostList :items="posts.slice(0, 5)" />
    </section>
    <aside>
      <RouteLink v-if="items.length" class="j-memo" to="/thoughts.html">
        <div class="j-heading">
          <h2><Icon name="note" />碎碎念</h2>
          <Icon name="arrow" />
        </div>
        <p>{{ items[0].text }}</p>
        <time>{{ items[0].date }}</time>
      </RouteLink>
      <RouteLink class="j-shelf-link" to="/books.html">
        <Icon name="books" />个人书架
        <span class="j-spines" aria-hidden="true"><i v-for="n in 8" :key="n" /></span>
        <Icon name="arrow" />
      </RouteLink>
    </aside>
  </div>
  <section class="j-picks">
    <h2><Icon name="star" />精选文章</h2>
    <div>
      <RouteLink v-for="pick in picks" :key="pick.path" :to="pick.path">
        <small>{{ pick.label }}</small>
        <h3>{{ pick.title }}</h3>
        <p>{{ pick.intro }}</p>
      </RouteLink>
    </div>
  </section>
</template>
