<template>
  <Teleport to="body">
    <Transition name="modal">
      <div v-if="modelValue" class="fixed inset-0 z-[100] flex items-center justify-center p-4" @click.self="closeable && $emit('update:modelValue', false)">
        <!-- Backdrop -->
        <div class="absolute inset-0 bg-black/60 backdrop-blur-sm" />

        <!-- Panel -->
        <div
          class="relative bg-[var(--surface-overlay)] border border-[var(--border-default)] rounded-xl shadow-xl w-full overflow-hidden"
          :class="sizeClasses[size]"
          style="animation: slideUp 0.2s ease"
        >
          <!-- Header -->
          <div v-if="title" class="px-6 py-5 border-b border-[var(--border-default)] flex items-center justify-between">
            <h2 class="text-lg font-semibold text-[var(--neutral-200)]">{{ title }}</h2>
            <button
              v-if="closeable"
              @click="$emit('update:modelValue', false)"
              class="w-8 h-8 rounded-lg flex items-center justify-center text-[var(--neutral-500)] hover:text-[var(--neutral-200)] hover:bg-[rgba(255,255,255,0.06)] transition-colors"
            >
              <X :size="18" />
            </button>
          </div>

          <!-- Body -->
          <div class="p-6 overflow-y-auto" :class="maxBodyHeight">
            <slot />
          </div>

          <!-- Footer -->
          <div v-if="$slots.footer" class="px-6 py-4 border-t border-[var(--border-default)] flex items-center justify-end gap-3">
            <slot name="footer" />
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { X } from 'lucide-vue-next';

defineProps({
  modelValue: Boolean,
  title: String,
  size: { type: String, default: 'md', validator: v => ['sm', 'md', 'lg', 'xl'].includes(v) },
  closeable: { type: Boolean, default: true },
});

defineEmits(['update:modelValue']);

const sizeClasses = { sm: 'max-w-sm', md: 'max-w-lg', lg: 'max-w-2xl', xl: 'max-w-4xl' };
const maxBodyHeight = 'max-h-[60vh]';
</script>

<style>
.modal-enter-active, .modal-leave-active { transition: opacity 0.2s ease; }
.modal-enter-from, .modal-leave-to { opacity: 0; }
</style>
