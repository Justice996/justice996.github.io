<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref, shallowRef } from 'vue'

const rhythms = [
  { inhale: 4, exhale: 6 },
  { inhale: 3, exhale: 4 },
]
const rhythm = shallowRef(rhythms[0])
const minutes = ref(1)
const cycle = computed(() => rhythm.value.inhale + rhythm.value.exhale)
// 轻松节奏每轮 7 秒，取最接近所选时长的完整轮数。
const rounds = computed(() => Math.round(minutes.value * 60 / cycle.value))
const duration = computed(() => rounds.value * cycle.value)

const state = ref<'ready' | 'running' | 'paused' | 'finished'>('ready')
const active = computed(() => state.value === 'running' || state.value === 'paused')
const elapsed = ref(0)
const remaining = computed(() => {
  const seconds = Math.ceil(duration.value - elapsed.value)
  return [Math.floor(seconds / 60), seconds % 60].map(n => String(n).padStart(2, '0')).join(':')
})
const round = computed(() => Math.floor(elapsed.value / cycle.value) + 1)
const position = computed(() => elapsed.value % cycle.value)
const inhaling = computed(() => position.value < rhythm.value.inhale)
const phaseTime = computed(() => inhaling.value ? position.value : position.value - rhythm.value.inhale)
const expansion = computed(() => inhaling.value
  ? phaseTime.value / rhythm.value.inhale
  : 1 - phaseTime.value / rhythm.value.exhale)
const cue = computed(() => {
  if (state.value === 'ready') return '准备开始'
  if (state.value === 'paused') return '已暂停'
  if (state.value === 'finished') return '练习完成'
  return inhaling.value ? '用鼻吸气' : '用嘴呼气'
})
const action = { ready: '开始练习', running: '暂停', paused: '继续', finished: '再练一次' }

let startTime = 0
let frame = 0

// 每帧按实际用时计算，避免计时器延迟逐轮累积。
function updateTime() {
  elapsed.value = Math.min((performance.now() - startTime) / 1000, duration.value)
  if (elapsed.value >= duration.value) state.value = 'finished'
}

function tick() {
  updateTime()
  if (state.value === 'running') frame = requestAnimationFrame(tick)
}

function pause() {
  cancelAnimationFrame(frame)
  state.value = 'paused'
  updateTime()
}

function toggle() {
  if (state.value === 'running') return pause()
  if (state.value !== 'paused') elapsed.value = 0
  startTime = performance.now() - elapsed.value * 1000
  state.value = 'running'
  frame = requestAnimationFrame(tick)
}

function reset() {
  cancelAnimationFrame(frame)
  state.value = 'ready'
  elapsed.value = 0
}

function pauseWhenHidden() {
  if (document.hidden && state.value === 'running') pause()
}

onMounted(() => document.addEventListener('visibilitychange', pauseWhenHidden))
onUnmounted(() => {
  cancelAnimationFrame(frame)
  document.removeEventListener('visibilitychange', pauseWhenHidden)
})
</script>

<template>
  <section class="breathing" aria-label="腹式呼吸练习">
    <div class="scene">
      <div v-if="active" class="status">
        <span role="timer">剩余 {{ remaining }}</span>
        <span>第 {{ round }} / {{ rounds }} 轮</span>
      </div>
      <div class="dial">
        <div class="halo" :style="{ transform: 'scale(' + (0.74 + 0.26 * expansion) + ')' }"></div>
        <svg v-if="active" class="progress" viewBox="0 0 100 100" aria-hidden="true">
          <circle cx="50" cy="50" r="49" pathLength="1" stroke-dasharray="1"
            :stroke-dashoffset="1 - elapsed / duration" />
        </svg>
        <div class="face">
          <span role="status" :class="{ 'sr-only': state === 'ready' }">{{ cue }}</span>
          <template v-if="state === 'ready'">
            <svg class="wind" viewBox="0 0 32 28" aria-hidden="true">
              <path d="M3 10h13a4 4 0 1 0-4-4M1 15h24a4 4 0 1 0-4-4M6 20h10a3.5 3.5 0 1 1-3.5 3.5" />
            </svg>
            <strong>{{ remaining }}</strong>
            <span>共 {{ rounds }} 轮</span>
          </template>
          <template v-else-if="state === 'running'">
            <strong>{{ Math.floor(phaseTime) + 1 }}</strong>
            <span>{{ inhaling ? '腹部自然鼓起' : '腹部自然回落' }}</span>
          </template>
          <span v-else>回到自然呼吸</span>
        </div>
      </div>
      <div class="actions">
        <button type="button" class="primary" @click="toggle">
          <svg viewBox="0 0 20 20" aria-hidden="true">
            <path v-if="state === 'running'" d="M6 4v12m8-12v12" stroke="currentColor" stroke-width="4" />
            <path v-else d="M5 3.5q0-2 1.8-1L17 9q1.6 1 0 2L6.8 17.5q-1.8 1-1.8-1Z" fill="currentColor" />
          </svg>
          {{ action[state] }}
        </button>
        <button v-if="active" type="button" class="reset" @click="reset">
          <svg viewBox="0 0 20 20" aria-hidden="true">
            <path d="M3 3v5h5M3 8a7 7 0 1 1 .6 6" />
          </svg>
          重置
        </button>
      </div>
    </div>
    <div class="settings">
      <div role="group" aria-label="呼吸节奏">
        <div class="label">呼吸节奏</div>
        <div class="choices">
          <button v-for="item in rhythms" :key="item.inhale" type="button"
            :disabled="active" :aria-pressed="rhythm === item" @click="reset(); rhythm = item">
            吸 {{ item.inhale }} 秒 · 呼 {{ item.exhale }} 秒
          </button>
        </div>
      </div>
      <div role="group" aria-label="练习时长">
        <div class="label">练习时长</div>
        <div class="choices">
          <button v-for="length in [1, 3, 5]" :key="length" type="button"
            :disabled="active" :aria-pressed="minutes === length" @click="reset(); minutes = length">
            {{ 60 % cycle ? '约 ' : '' }}{{ length }} 分钟
          </button>
        </div>
      </div>
    </div>
    <div class="note">
      <svg viewBox="0 0 20 20" aria-hidden="true">
        <circle cx="10" cy="10" r="8" /><path d="M10 9v5m0-8v.2" />
      </svg>
      <span>不用吸满或用力呼尽，也不用屏气。若感到头晕，请立即停下，恢复自然呼吸。</span>
    </div>
  </section>
</template>

<style lang="scss">
.breathing-page {
  .vp-page-title hr { display: none; }
  .vp-page-title h1 { margin-bottom: 0.5rem; }
  #markdown-content > p:first-of-type { margin-top: 0; }

  #markdown-content > details {
    padding: 1rem 0;
    border-top: 1px solid var(--vp-c-divider);

    summary {
      cursor: pointer;
      font-weight: 600;
      &::marker { color: var(--vp-c-accent); }
    }
  }
}
</style>

<style scoped lang="scss">
.breathing {
  --ink: #144e4a;
  --teal: #107869;
  --selected: #e2f5ee;
  --muted: color-mix(in srgb, var(--vp-c-text) 78%, var(--vp-c-bg));
  --glass: rgb(255 255 255 / 85%);
  margin: 1.35rem 0;
  font-variant-numeric: tabular-nums;
  line-height: 1.5;

  button {
    display: flex;
    align-items: center;
    justify-content: center;
    border: 1px solid transparent;
    font: inherit;
    cursor: pointer;
    transition: background-color .2s, border-color .2s;

    &:focus-visible { outline: 3px solid var(--teal); outline-offset: 3px; }
    &:disabled { cursor: default; }
  }

  svg {
    flex: none;
    width: 1.15rem;
    height: 1.15rem;
    fill: none;
    stroke: currentColor;
    stroke-width: 1.65;
    stroke-linecap: round;
    stroke-linejoin: round;
  }
}

.scene {
  --radius: clamp(1.1rem, 3.9vw, 1.875rem);
  position: relative;
  isolation: isolate;
  display: grid;
  justify-items: center;
  gap: 1.25rem;
  padding: 1.65rem 0;
  overflow: hidden;
  border-radius: 1.25rem;
  color: var(--ink);
  background:
    radial-gradient(circle at var(--sun-x, 80%) 26%, var(--sun, #ffdfa4) calc(var(--radius) - 1px), transparent var(--radius)),
    var(--sky, linear-gradient(#d7eeed, #fff9e8 57%));

  &::before {
    content: '';
    position: absolute;
    z-index: -1;
    inset: 0;
    background: url('./breathing-lake.svg') center / max(100%, min(139%, 29rem)) 100% no-repeat;
  }
}

.status {
  position: absolute;
  inset: 1.2rem 1.4rem auto;
  display: flex;
  justify-content: space-between;
  font-size: .92rem;
  font-weight: 600;
}

.dial, .face, .halo {
  display: grid;
  place-content: center;
  border-radius: 50%;
}

.dial {
  position: relative;
  width: 14.5rem;
  aspect-ratio: 1;
  box-shadow: inset 0 0 0 1px rgb(255 255 255 / 90%);
  background: rgb(255 255 255 / 22%);

  .progress {
    position: absolute;
    width: 100%;
    height: 100%;
    transform: rotate(-90deg);
    stroke: var(--teal);
    stroke-width: 1.4;
  }
}

.halo {
  position: absolute;
  inset: 0;
  background: rgb(83 193 166 / 36%);
  box-shadow: 0 0 0 .65rem rgb(94 200 175 / 16%), 0 0 0 1.25rem rgb(136 216 194 / 12%);
}

.face {
  position: relative;
  width: 10.25rem;
  aspect-ratio: 1;
  background: var(--glass);
  box-shadow: 0 4px 30px rgb(58 137 128 / 12%);
  justify-items: center;
  gap: .35rem;
  font-size: .92rem;

  .wind { width: 2rem; height: 1.75rem; color: var(--teal); }
  strong { font: 500 3rem/1.1 system-ui, sans-serif; letter-spacing: -.04em; }
  [role="status"] { font-size: 1.3rem; font-weight: 600; }
  .sr-only { position: absolute; clip-path: inset(50%); }
}

.actions {
  position: relative;
  display: flex;
  gap: .65rem;

  button {
    height: 3rem;
    padding: 0 1.4rem;
    gap: .5rem;
    border-radius: 2rem;
    font-weight: 600;
    box-shadow: 0 .35rem 1.15rem rgb(15 74 61 / 15%);
  }

  .primary {
    min-width: 8rem;
    color: white;
    background: #087566;
    &:only-child { min-width: 11rem; }
    &:hover { background: #075e53; }
  }
  .reset {
    color: var(--ink);
    background: var(--glass);
    &:hover { background: var(--selected); }
  }
}

.settings {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
  margin-top: 1.5rem;
}

.label { margin-bottom: .6rem; font-weight: 600; }
.choices {
  display: flex;
  gap: .5rem;

  button {
    flex: 1;
    min-height: 2.75rem;
    border: 1px solid var(--vp-c-divider);
    border-radius: .7rem;
    background: transparent;
    color: var(--vp-c-text);
    font-size: .94rem;
    padding: .4rem .15rem;
    white-space: nowrap;

    &:enabled:hover { border-color: var(--teal); }
    &[aria-pressed="true"] {
      border-color: var(--teal);
      color: var(--teal);
      background: var(--selected);
      font-weight: 600;
    }
    &[aria-pressed="false"]:disabled { opacity: .55; }
  }
}

.note {
  display: flex;
  gap: .5rem;
  align-items: flex-start;
  margin-top: 1.4rem;
  font-size: .91rem;
  color: var(--muted);

  svg { margin-top: .12rem; color: var(--teal); }
}

:global([data-theme="dark"] .breathing) {
  --ink: #e4fff8;
  --teal: #7ad9c5;
  --glass: rgb(14 49 54 / 92%);
  --selected: #173e3d;
  --sun: #e5f1de;
  --sky: linear-gradient(#133449, #4a768d 45%, #1a5662);
}
:global([data-theme="dark"] .breathing .scene::before) {
  mix-blend-mode: luminosity;
  filter: brightness(.58);
}

@media (max-width: 720px) {
  .settings { grid-template-columns: 1fr; gap: 1rem; margin-top: 1rem; }
  .choices button { font-size: .88rem; }
  .scene { --sun-x: 86%; padding: 2.7rem 0 1.4rem; gap: 1rem; }
  .status { inset: .75rem 1rem auto; font-size: .85rem; }
  .dial { width: 12.75rem; }
  .face { width: 9rem; }
  .face strong { font-size: 2.6rem; }
  .actions button { padding-inline: .9rem; }
  .actions .primary { min-width: 7rem; }
}

@media (prefers-reduced-motion: reduce) {
  .halo { transform: none !important; }
}
</style>
