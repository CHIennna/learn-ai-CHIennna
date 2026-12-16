const { createApp, ref, reactive, computed, onMounted } = Vue;

const API = "/api/todos";

createApp({
  setup() {
    const tags = ["学习", "生活", "工作", "紧急"];

    const form = reactive({ title: "", description: "", tag: "" });
    const filter = reactive({ status: "", keyword: "", tag: "" });

    const todos = ref([]);
    const total = ref(0);
    const page = ref(1);
    const size = ref(5);
    const pages = ref(0);

    const toast = ref("");
    const toastError = ref(false);

    let toastTimer = null;
    function showToast(msg, isError = false) {
      toast.value = msg;
      toastError.value = isError;
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => (toast.value = ""), 2200);
    }

    async function api(path, options = {}) {
      const res = await fetch(API + path, {
        headers: { "Content-Type": "application/json" },
        ...options,
      });
      const body = await res.json();
      if (!res.ok || body.code !== 0) {
        throw new Error(body.message || `请求失败(${res.status})`);
      }
      return body.data;
    }

    async function load() {
      const params = new URLSearchParams({ page: page.value, size: size.value });
      if (filter.status) params.set("status", filter.status);
      if (filter.keyword.trim()) params.set("keyword", filter.keyword.trim());
      if (filter.tag) params.set("tag", filter.tag);
      const data = await api("?" + params.toString());
      todos.value = data.items;
      total.value = data.total;
      pages.value = data.pages;
    }

    async function reload() {
      page.value = 1;
      try {
        await load();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    function setStatus(s) {
      filter.status = s;
      reload();
    }

    function goPage(p) {
      page.value = p;
      load().catch((e) => showToast(e.message, true));
    }

    async function addTodo() {
      if (!form.title.trim()) return;
      try {
        await api("", {
          method: "POST",
          body: JSON.stringify({
            title: form.title.trim(),
            description: form.description.trim() || null,
            tag: form.tag || null,
          }),
        });
        form.title = "";
        form.description = "";
        showToast("添加成功");
        reload();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    async function setDone(t) {
      try {
        await api(`/${t.id}/complete`, { method: "PUT" });
        showToast("已设为已完成");
        load();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    async function setPending(t) {
      try {
        await api(`/${t.id}/pending`, { method: "PUT" });
        showToast("已设为待办");
        load();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    async function updateTag(t) {
      try {
        await api(`/${t.id}/tag`, {
          method: "PUT",
          body: JSON.stringify({ tag: t.tag || "" }),
        });
        showToast("标签已更新");
      } catch (e) {
        showToast(e.message, true);
        load();
      }
    }

    async function removeTodo(t) {
      if (!confirm(`确定删除「${t.title}」吗？`)) return;
      try {
        await api(`/${t.id}`, { method: "DELETE" });
        showToast("删除成功");
        load();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    async function completeAll() {
      if (!confirm("将所有待办事项设为已完成？")) return;
      try {
        const d = await api("/all/complete", { method: "PUT" });
        showToast(`已将 ${d.updated} 条设为已完成`);
        load();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    async function pendingAll() {
      if (!confirm("将所有已完成事项设为待办？")) return;
      try {
        const d = await api("/all/pending", { method: "PUT" });
        showToast(`已将 ${d.updated} 条设为待办`);
        load();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    async function deleteAllCompleted() {
      if (!confirm("确定删除所有已完成事项？")) return;
      try {
        const d = await api("/all/completed", { method: "DELETE" });
        showToast(`已删除 ${d.deleted} 条已完成事项`);
        load();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    async function deleteAllPending() {
      if (!confirm("确定删除所有待办事项？")) return;
      try {
        const d = await api("/all/pending", { method: "DELETE" });
        showToast(`已删除 ${d.deleted} 条待办事项`);
        load();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    async function deleteAll() {
      if (!confirm("确定删除所有事项？此操作不可恢复！")) return;
      try {
        const d = await api("/all", { method: "DELETE" });
        showToast(`已删除 ${d.deleted} 条事项`);
        load();
      } catch (e) {
        showToast(e.message, true);
      }
    }

    function fmt(iso) {
      if (!iso) return "-";
      const d = new Date(iso);
      const p = (n) => String(n).padStart(2, "0");
      return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`;
    }

    onMounted(() => load().catch((e) => showToast(e.message, true)));

    return {
      tags,
      form,
      filter,
      todos,
      total,
      page,
      pages,
      toast,
      toastError,
      addTodo,
      setStatus,
      reload,
      goPage,
      setDone,
      setPending,
      updateTag,
      removeTodo,
      completeAll,
      pendingAll,
      deleteAllCompleted,
      deleteAllPending,
      deleteAll,
      fmt,
    };
  },
}).mount("#app");
