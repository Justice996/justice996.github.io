import { onMounted, ref, shallowRef } from 'vue'

// 静态站点没有登录和写入接口。仅本地预览提供编辑器，导出文件经作者确认后可替换同名数据。
export function useDraft<T>(file: string, published: T[]) {
  const items = shallowRef<T[]>(published)
  const local = ref(false)
  const message = ref('')
  const key = 'justice-journal:' + file
  onMounted(() => {
    local.value = ['127.0.0.1', 'localhost', '[::1]'].includes(location.hostname)
    if (!local.value) return
    try {
      const raw = localStorage.getItem(key)
      if (raw) {
        items.value = JSON.parse(raw)
        message.value = '正在预览本机草稿'
      }
    } catch { message.value = '无法读取本机草稿' }
  })
  function save(next: T[]) {
    items.value = next
    try {
      localStorage.setItem(key, JSON.stringify(next))
      message.value = '已存到本机，尚未发布'
    } catch { message.value = '浏览器无法保存，请先导出备份' }
  }
  function download() {
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([JSON.stringify(items.value, null, 2) + '\n'], { type: 'application/json' }))
    a.download = file
    a.click()
    setTimeout(() => URL.revokeObjectURL(a.href), 1000)
  }
  return { items, local, message, save, download }
}
