<template>
  <section class="chat-section">
    <div class="chat-header">
      <div class="chat-header-left">
        <img :src="dittiIcon" alt="Diti" class="chat-header-avatar" />
        <div class="chat-header-info">
          <strong>Diti</strong>
          <span><i class="online-dot"></i>AI 프로젝트 추천 어시스턴트</span>
        </div>
      </div>

      <button
        type="button"
        class="chat-reset-btn"
        title="대화 다시 시작하기"
        @click="emit('reset-session')"
      >
        ⟲ 대화 초기화
      </button>
    </div>

    <div class="message-list" ref="messageListRef">
      <RecommendationMessageItem
        v-for="message in messages"
        :key="message.id"
        :message="message"
      />

      <!-- 그룹 선택 UI -->
      <div v-if="quickOptions.length && !isLoading" class="quick-option-groups">
        <div
          v-for="(group, idx) in quickOptions"
          :key="group.group"
          class="quick-option-group"
          :class="{ 'has-divider': idx > 0 }"
        >
          <span class="quick-option-group-label">
            <span class="quick-option-group-icon">{{ groupIcon(group.group) }}</span>
            {{ group.group }}
          </span>
          <div class="quick-option-list">
            <button
              v-for="option in groupOptionsWithSkip(group)"
              :key="option.value"
              type="button"
              class="quick-option-btn"
              :class="{ selected: isSelected(group.group, option.value) }"
              @click="selectGroupOption(group.group, option)"
            >
              {{ option.label }}
            </button>
          </div>
        </div>
      </div>

      <div v-if="isLoading" class="loading-row">
        <div class="loading-avatar">
          <img :src="dittiIcon" alt="Diti" />
        </div>
        <div class="loading-bubble">
          <span class="loading-name">Diti</span>
          <div class="loading-dots">
            <span></span><span></span><span></span>
          </div>
        </div>
      </div>
    </div>

    <form class="chat-input-area" @submit.prevent="emitSendMessage">
      <input
        v-model="inputMessage"
        type="text"
        placeholder="만들고 싶은 프로젝트 아이디어를 자유롭게 입력해보세요"
        :disabled="isLoading"
      />
      <button type="submit" :disabled="isLoading">보내기</button>
    </form>
  </section>
</template>

<script setup>
import { ref, computed } from 'vue'
import RecommendationMessageItem from '@/components/recommendations/RecommendationMessageItem.vue'
import dittiIcon from '@/assets/images/common/diti_icon.png'

const props = defineProps({
  messages: { type: Array, required: true },
  isLoading: { type: Boolean, required: true },
  quickOptions: { type: Array, default: () => [] },
})

const emit = defineEmits(['send-message', 'select-option', 'reset-session'])

const inputMessage = ref('')
const selectedGroups = ref({}) // { '프로젝트 종류': { label: '웹앱', value: '웹앱' } }

const GROUP_ICONS = {
  '프로젝트 종류': '📱',
  '예상 기간': '⏱',
  '목적': '🎯',
  '난이도': '🔥',
}

const groupIcon = (groupName) => GROUP_ICONS[groupName] || '✨'

// 각 그룹에 '선택 안함' 추가
const groupOptionsWithSkip = (group) => [
  ...group.options,
  { label: '선택 안함', value: '__skip__' },
]

// 선택 여부 확인
const isSelected = (groupName, value) => {
  return selectedGroups.value[groupName]?.value === value
}

// 그룹 옵션 선택
const selectGroupOption = (groupName, option) => {
  selectedGroups.value = {
    ...selectedGroups.value,
    [groupName]: option,
  }

  if (allGroupsSelected.value) {
    inputMessage.value = buildSelectionSummary()
  }
}

// 모든 그룹 선택됐는지
const allGroupsSelected = computed(() => {
  return props.quickOptions.every(
    (group) => selectedGroups.value[group.group]
  )
})

// 선택된 조건을 입력창에 채울 문구로 변환
const buildSelectionSummary = () => {
  return Object.entries(selectedGroups.value)
    .filter(([, opt]) => opt.value !== '__skip__')
    .map(([group, opt]) => `${group}: ${opt.label}`)
    .join(', ')
}

const emitSendMessage = () => {
  const trimmed = inputMessage.value.trim()
  if (!trimmed) return
  emit('send-message', trimmed)
  inputMessage.value = ''
}
</script>

<style scoped>
.chat-section {
  width: 100%;
  min-height: 520px;
  display: flex;
  flex-direction: column;
  border: 1px solid #eeeef5;
  border-radius: 26px;
  padding: 24px;
  background-color: #ffffff;
  box-shadow: 0 14px 28px rgba(34, 38, 75, 0.1);
}

.chat-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 16px;
  padding-bottom: 16px;
  border-bottom: 1px solid #f0eeff;
}

.chat-header-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.chat-reset-btn {
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  height: 30px;
  padding: 0 12px;
  border: 1px solid #eeeef5;
  border-radius: 999px;
  background: #ffffff;
  color: #999999;
  font-size: 12px;
  font-weight: 800;
  cursor: pointer;
  transition: background 0.15s ease, color 0.15s ease, border-color 0.15s ease;
}

.chat-reset-btn:hover {
  background: #f5f1ff;
  color: #6b55d8;
  border-color: #ded6ff;
}

.chat-header-avatar {
  width: 42px;
  height: 42px;
  padding: 4px;
  border-radius: 16px;
  background: #f0eaff;
  object-fit: contain;
  box-sizing: border-box;
  flex-shrink: 0;
}

.chat-header-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.chat-header-info strong {
  font-size: 14px;
  font-weight: 900;
  color: #222222;
}

.chat-header-info span {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 700;
  color: #999999;
}

.online-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #4caf6e;
}

.message-list {
  flex: 1;
  min-height: 420px;
  max-height: 520px;
  overflow-y: auto;
  padding: 20px;
  border-radius: 20px;
  background-color: #f5f3fb;
  margin-bottom: 18px;
}

.message-list::-webkit-scrollbar { width: 6px; }
.message-list::-webkit-scrollbar-thumb {
  background-color: #cfc3fc;
  border-radius: 999px;
}

.message-item { display: flex; margin-bottom: 14px; }
.message-item.bot { justify-content: flex-start; }

.message-bubble {
  max-width: 72%;
  padding: 14px 16px;
  border-radius: 16px;
  line-height: 1.6;
  background-color: #ffffff;
  color: #111827;
  border: 1px solid #eeeef5;
}

.message-bubble strong {
  display: block;
  margin-bottom: 6px;
  font-size: 14px;
  color: #6b55d8;
}

.message-bubble p { margin: 0; white-space: pre-line; }

/* 그룹 선택 */
.quick-option-groups {
  margin: 8px 0 18px 48px;
  max-width: 70%;
  padding: 16px 18px;
  border-radius: 16px;
  background: #ffffff;
  border: 1px solid #eeeef5;
  box-shadow: 0 4px 14px rgba(34, 38, 75, 0.05);
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.quick-option-group {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.quick-option-group.has-divider {
  padding-top: 14px;
  border-top: 1px solid #f2f0fa;
}

.quick-option-group-label {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  font-weight: 800;
  color: #888888;
}

.quick-option-group-icon {
  font-size: 14px;
}

.quick-option-list {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.quick-option-btn {
  min-width: 0;
  border: 1px solid #e5e5ec;
  border-radius: 999px;
  padding: 9px 16px;
  background-color: #ffffff;
  color: #555555;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s;
}

.quick-option-btn:hover {
  background-color: #f8f6ff;
  border-color: #ded6ff;
  color: #6b55d8;
}

.quick-option-btn.selected {
  background-color: #6b55d8;
  color: #ffffff;
  border-color: #6b55d8;
  box-shadow: 0 4px 10px rgba(107, 85, 216, 0.3);
}

/* 로딩 */
.loading-row {
  display: flex;
  gap: 10px;
  margin-bottom: 18px;
  align-items: flex-start;
}

.loading-avatar {
  width: 38px;
  height: 38px;
  border-radius: 15px;
  background: #ffffff;
  border: 1px solid #eeeef5;
  box-shadow: 0 4px 10px rgba(34, 38, 75, 0.08);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  overflow: hidden;
}

.loading-avatar img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

.loading-bubble {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.loading-name {
  font-size: 12px;
  font-weight: 900;
  color: #222222;
}

.loading-dots {
  display: flex;
  gap: 5px;
  padding: 12px 16px;
  background: #ffffff;
  border: 1px solid #eeeef5;
  box-shadow: 0 4px 12px rgba(34, 38, 75, 0.06);
  border-radius: 16px;
  border-top-left-radius: 4px;
}

.loading-dots span {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #cfc3fc;
  animation: bounce 1.2s infinite;
}

.loading-dots span:nth-child(2) { animation-delay: 0.2s; }
.loading-dots span:nth-child(3) { animation-delay: 0.4s; }

@keyframes bounce {
  0%, 80%, 100% { transform: translateY(0); opacity: 0.5; }
  40% { transform: translateY(-6px); opacity: 1; }
}

/* INPUT */
.chat-input-area {
  height: 46px;
  padding: 0 6px 0 18px;
  border-radius: 999px;
  background: #ffffff;
  border: 1px solid #ded6ff;
  display: flex;
  align-items: center;
  gap: 10px;
}

.chat-input-area input {
  flex: 1;
  border: none;
  outline: none;
  color: #222222;
  font-size: 13px;
  background: transparent;
}

.chat-input-area input:disabled {
  cursor: not-allowed;
  opacity: 0.5;
}

.chat-input-area button {
  height: 34px;
  padding: 0 18px;
  border: none;
  border-radius: 999px;
  background: #6b55d8;
  color: #ffffff;
  font-size: 12px;
  font-weight: 900;
  white-space: nowrap;
  cursor: pointer;
  flex-shrink: 0;
}

.chat-input-area button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .chat-section { padding: 18px; }
  .chat-input-area { height: auto; border-radius: 16px; padding: 10px 14px; }
  .message-bubble { max-width: 90%; }
  .quick-option-groups { margin-left: 0; max-width: 100%; }
}
</style>