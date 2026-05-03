import { ref } from 'vue';

const toasts = ref([]);
let nextId = 0;

export function useToast() {
  const addToast = (message, { type = 'info', description = '', duration = 4000 } = {}) => {
    const id = nextId++;
    toasts.value.push({ id, message, description, type });
    if (duration > 0) {
      setTimeout(() => removeToast(id), duration);
    }
  };

  const removeToast = (id) => {
    toasts.value = toasts.value.filter(t => t.id !== id);
  };

  const success = (msg, opts) => addToast(msg, { ...opts, type: 'success' });
  const error = (msg, opts) => addToast(msg, { ...opts, type: 'error' });
  const warning = (msg, opts) => addToast(msg, { ...opts, type: 'warning' });
  const info = (msg, opts) => addToast(msg, { ...opts, type: 'info' });

  return { toasts, addToast, removeToast, success, error, warning, info };
}
