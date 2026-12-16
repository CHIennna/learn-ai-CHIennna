const { createApp } = Vue

async function request(path = '', method = 'GET', body) {
  const response = await fetch('/api/todos' + path, {
    method,
    headers: body ? { 'Content-Type': 'application/json' } : {},
    body: JSON.stringify(body)
  })
  const result = await response.json()
  if (!response.ok) {
    const message = typeof result.detail === 'string' ? result.detail : '请检查输入内容或编号'
    throw new Error(message, { cause: response.status })
  }
  return result
}

createApp({
  data() {
    return {
      date: new Date().toLocaleDateString('zh-CN', {month:'long', day:'numeric', weekday:'long'}),
      scopes: { all: '全部', pending: '待办', done: '已完成' },
      title: '', tag: '', status: 'all', query: '', filterTag: '', applied: {},
      items: [], page: 1, size: 8, total: 0, busy: false, error: '',
      editing: null, draft: ''
    }
  },
  computed: {
    pages() { return Math.max(1, Math.ceil(this.total / this.size)) },
    filtered() { return this.status !== 'all' || this.applied.q || this.applied.tag }
  },
  methods: {
    async refresh(page) {
      const { q, tag } = this.applied
      if (/^#\d+$/.test(q || '')) {
        let row
        try {
          row = await request('/' + q.slice(1))
        } catch (error) {
          if (error.cause !== 404) throw error
        }
        const matches = row && (!tag || row.tag === tag) &&
          (this.status === 'all' || row.done === (this.status === 'done'))
        this.items = matches ? [row] : []
        this.total = this.items.length
        this.page = 1
        return
      }
      const params = new URLSearchParams({ status: this.status, page, size: this.size })
      if (q) params.set('q', q)
      if (tag) params.set('tag', tag)
      const result = await request('?' + params)
      this.total = result.total
      if (page > this.pages) return this.refresh(this.pages)
      this.items = result.items
      this.page = page
    },
    async run(action) {
      if (this.busy) return
      this.busy = true
      this.error = ''
      try {
        await action()
      } catch (error) {
        this.error = error.message + '。请重置筛选以刷新清单。'
      } finally {
        this.busy = false
      }
    },
    load(page) { return this.run(() => this.refresh(page)) },
    search() {
      this.applied = { q: this.query, tag: this.filterTag }
      this.load(1)
    },
    clearFilters() {
      this.status = 'all'
      this.query = this.filterTag = ''
      this.applied = {}
    },
    reset() {
      this.clearFilters()
      this.load(1)
    },
    add() {
      if (!this.title) return
      this.run(async () => {
        await request('', 'POST', { title: this.title, tag: this.tag })
        this.title = this.tag = ''
        this.clearFilters()
        await this.refresh(1)
      })
    },
    mutate(path, method, body) {
      this.run(async () => {
        await request(path, method, body)
        await this.refresh(this.page)
      })
    },
    edit(row) {
      this.editing = row.id
      this.draft = row.tag
      this.$refs.editor.showModal()
    },
    save() {
      this.$refs.editor.close()
      this.mutate('/' + this.editing, 'PATCH', { tag: this.draft })
    },
    remove(row) {
      if (confirm('删除「' + row.title + '」？')) this.mutate('/' + row.id, 'DELETE')
    },
    batch(label, value) {
      this.$refs.batch.close()
      if (!confirm('确定要' + label + '？本次操作覆盖全部页面，忽略搜索和标签条件。')) return
      if (typeof value === 'boolean') this.mutate('', 'PATCH', { done: value })
      else this.mutate('?status=' + value, 'DELETE')
    }
  },
  mounted() { this.load(1) }
}).mount('#app')
