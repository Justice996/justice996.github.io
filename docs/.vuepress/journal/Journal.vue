<script setup lang="ts">
import { Content, RouteLink, usePageData, usePageFrontmatter } from 'vuepress/client'
import { Layout as HopeLayout } from 'vuepress-theme-hope/client'
import Icon from './Icon.vue'
import RandomRead from './RandomRead.vue'
import './journal.scss'

const front = usePageFrontmatter()
const page = usePageData()
const year = new Date().getFullYear()
</script>

<template>
  <HopeLayout>
    <main id="main-content" class="journal">
      <header v-if="front.home" class="j-hero" :style="{ backgroundImage: 'url(' + front.bgImage + ')' }">
        <div class="j-wrap">
          <h1>{{ front.heroText }}</h1>
          <p>{{ front.tagline }}</p>
          <div class="j-row">
            <RouteLink class="j-btn primary" to="/archive.html">文章时间轴<Icon name="arrow" /></RouteLink>
            <RandomRead />
          </div>
        </div>
      </header>
      <div class="j-wrap j-body">
        <h1 v-if="!front.home">{{ page.title }}</h1>
        <Content :key="page.path" />
      </div>
      <footer class="j-wrap j-foot">
        <span>© {{ year }} Justice</span>
        <RouteLink to="/life/aboutMe.html">关于我</RouteLink>
        <RouteLink to="/friends.html">友情链接</RouteLink>
        <RouteLink to="/guide/">文章目录</RouteLink>
        <a href="/rss.xml" class="j-link"><Icon name="rss" />订阅本站 RSS</a>
      </footer>
    </main>
  </HopeLayout>
</template>
