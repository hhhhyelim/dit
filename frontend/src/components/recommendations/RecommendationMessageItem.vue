<template>
  <div class="message-item" :class="message.sender">

    <!-- 봇 아바타 -->
    <div v-if="message.sender === 'bot'" class="message-avatar">
      <img :src="dittiIcon" alt="Diti" />
    </div>

    <div class="message-content">
      <strong v-if="message.sender === 'bot'" class="message-sender">Diti</strong>
      <div class="message-bubble">
        <p>{{ message.message }}</p>
      </div>
    </div>

  </div>
</template>

<script setup>
import { computed } from 'vue'
import dittiIcon from '@/assets/images/common/diti_icon.png'

const props = defineProps({
  message: {
    type: Object,
    required: true,
  },
})
</script>

<style scoped>
.message-item {
  display: flex;
  gap: 10px;
  margin-bottom: 18px;
}

.message-item.user {
  justify-content: flex-end;
}

.message-item.bot {
  justify-content: flex-start;
}

/* 아바타 */
.message-avatar {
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

.message-avatar img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

/* 콘텐츠 wrapper */
.message-content {
  display: flex;
  flex-direction: column;
  max-width: 70%;
}

.message-item.user .message-content {
  align-items: flex-end;
}

/* 발신자 이름 */
.message-sender {
  margin-bottom: 5px;
  color: #222222;
  font-size: 12px;
  font-weight: 900;
}

/* 말풍선 */
.message-bubble {
  padding: 12px 16px;
  border-radius: 16px;
  line-height: 1.6;
}

.message-item.bot .message-bubble {
  background: #ffffff;
  color: #2b2b35;
  border: 1px solid #eeeef5;
  box-shadow: 0 4px 12px rgba(34, 38, 75, 0.06);
  border-top-left-radius: 4px;
}

.message-item.user .message-bubble {
  background: #6b55d8;
  color: #ffffff;
  box-shadow: 0 4px 12px rgba(107, 85, 216, 0.25);
  border-top-right-radius: 4px;
}

.message-bubble p {
  margin: 0;
  font-size: 13px;
  white-space: pre-line;
}

@media (max-width: 768px) {
  .message-content { max-width: 85%; }
}
</style>