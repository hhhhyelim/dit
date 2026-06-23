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
        ⟲ 새로고침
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
          v-for="group in quickOptions"
          :key="group.group"
          class="quick-option-group"
        >
          <span class="quick-option-group-label">{{ group.group }}</span>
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

        <!-- 제출 버튼 -->
        <button
          v-if="allGroupsSelected"
          type="button"
          class="submit-selection-btn"
          @click="submitGroupSelections"
        >
          추천받기 →
        </button>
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
}

// 모든 그룹 선택됐는지
const allGroupsSelected = computed(() => {
  return props.quickOptions.every(
    (group) => selectedGroups.value[group.group]
  )
})

// 선택 제출
const submitGroupSelections = () => {
  const summary = Object.entries(selectedGroups.value)
    .filter(([, opt]) => opt.value !== '__skip__')
    .map(([group, opt]) => `${group}: ${opt.label}`)
    .join(', ')

  selectedGroups.value = {}
  emit('send-message', summary)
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
  font-size: 11px;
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
  font-size: 11px;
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
  display: flex;
  flex-direction: column;
  gap: 14px;
  margin: 8px 0 18px 48px;
}

.quick-option-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.quick-option-group-label {
  font-size: 11px;
  font-weight: 900;
  color: #888888;
}

.quick-option-list {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.quick-option-btn {
  min-width: 80px;
  border: 1px solid #ded6ff;
  border-radius: 12px;
  padding: 8px 14px;
  background-color: #f0eaff;
  color: #6b55d8;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s;
}

.quick-option-btn:hover { background-color: #ded6ff; }

.quick-option-btn.selected {
  background-color: #6b55d8;
  color: #ffffff;
  border-color: #6b55d8;
}

/* 제출 버튼 */
.submit-selection-btn {
  align-self: flex-start;
  margin-top: 4px;
  padding: 10px 24px;
  border: none;
  border-radius: 999px;
  background: #6b55d8;
  color: #ffffff;
  font-size: 13px;
  font-weight: 900;
  cursor: pointer;
  transition: background 0.15s;
}

.submit-selection-btn:hover { background: #5642c0; }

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
  .quick-option-groups { margin-left: 0; }
}
</style>