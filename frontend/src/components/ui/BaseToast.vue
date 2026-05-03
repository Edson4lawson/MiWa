<template>
  <Teleport to="body">
    <div class="fixed bottom-6 right-6 z-[200] flex flex-col gap-3 pointer-events-none">
      <TransitionGroup name="toast">
        <div
          v-for="toast in toasts"
          :key="toast.id"
          class="pointer-events-auto bg-[var(--surface-overlay)] border border-[var(--border-default)] rounded-xl px-5 py-4 shadow-xl flex items-start gap-4 min-w-[340px] max-w-[420px]"
          style="animation: slideUp 0.25s ease"
        >
          <component :is="iconMap[toast.type]" :size="18" :class="colorMap[toast.type]" class="shrink-0 mt-0.5" />
          <div class="flex-1 min-w-0">
            <p class="text-sm font-medium text-[var(--neutral-200)]">{{ toast.message }}</p>
            <p v-if="toast.description" class="text-xs text-[var(--neutral-500)] mt-0.5">{{ toast.description }}</p>
          </div>
          <button @click="removeToast(toast.id)" class="text-[var(--neutral-600)] hover:text-[var(--neutral-200)] transition-colors shrink-0">
            <X :size="14" />
          </button>
        </div>
      </TransitionGroup>
    </div>
  </Teleport>
</template>

<script setup>
import { CheckCircle, AlertCircle, AlertTriangle, Info, X } from 'lucide-vue-next';
import { useToast } from '../../composables/useToast';

const { toasts, removeToast } = useToast();

const iconMap = { success: CheckCircle, error: AlertCircle, warning: AlertTriangle, info: Info };
const colorMap = {
  success: 'text-[var(--success)]',
  error: 'text-[var(--error)]',
  warning: 'text-[var(--warning)]',
  info: 'text-[var(--info)]',
};
</script>

<style>
.toast-enter-active { transition: all 0.3s ease; }
.toast-leave-active { transition: all 0.2s ease; }
.toast-enter-from { opacity: 0; transform: translateY(16px) scale(0.95); }
.toast-leave-to { opacity: 0; transform: translateX(100px); }
</style>
