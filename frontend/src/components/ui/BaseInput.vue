<template>
  <div>
    <label v-if="label" :for="id" class="block text-sm text-[var(--neutral-400)] font-medium mb-2">
      {{ label }}
      <span v-if="required" class="text-[var(--error)] ml-0.5">*</span>
    </label>
    <div class="relative">
      <div v-if="$slots['icon-left']" class="absolute left-3.5 top-1/2 -translate-y-1/2 text-[var(--neutral-500)]">
        <slot name="icon-left" />
      </div>
      <input
        :id="id"
        :type="type"
        :value="modelValue"
        :placeholder="placeholder"
        :disabled="disabled"
        :required="required"
        @input="$emit('update:modelValue', $event.target.value)"
        class="w-full bg-[var(--surface-base)] border border-[var(--border-default)] rounded-lg text-sm text-[var(--neutral-200)] placeholder-[var(--neutral-600)] focus:outline-none focus:border-[var(--border-focus)] focus:ring-1 focus:ring-[var(--miwa-500)]/20 transition-all duration-150 disabled:opacity-50 disabled:cursor-not-allowed"
        :class="[sizeClasses[size], $slots['icon-left'] ? 'pl-11' : 'px-4', $slots['icon-right'] ? 'pr-11' : 'pr-4', error ? 'border-[var(--error)]/50 focus:border-[var(--error)] focus:ring-[var(--error)]/20' : '']"
      />
      <div v-if="$slots['icon-right']" class="absolute right-3.5 top-1/2 -translate-y-1/2 text-[var(--neutral-500)]">
        <slot name="icon-right" />
      </div>
    </div>
    <p v-if="error" class="mt-1.5 text-xs text-[var(--error)]">{{ error }}</p>
    <p v-else-if="hint" class="mt-1.5 text-xs text-[var(--neutral-500)]">{{ hint }}</p>
  </div>
</template>

<script setup>
defineProps({
  modelValue: { type: [String, Number], default: '' },
  label: String,
  placeholder: String,
  type: { type: String, default: 'text' },
  id: String,
  disabled: Boolean,
  required: Boolean,
  error: String,
  hint: String,
  size: { type: String, default: 'md', validator: v => ['sm', 'md', 'lg'].includes(v) },
});

defineEmits(['update:modelValue']);

const sizeClasses = { sm: 'h-8 text-[13px]', md: 'h-10 text-[14px]', lg: 'h-12 text-[15px]' };
</script>
