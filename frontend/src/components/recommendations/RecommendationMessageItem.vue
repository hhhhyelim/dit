<template>
  <div class="message-item" :class="message.sender">

    <!-- 봇 아바타 -->
    <div v-if="message.sender === 'bot'" class="message-avatar">
      <img :src="dittiIcon" alt="Diti" />
    </div>

    <div class="message-content">
      <strong v-if="message.sender === 'bot'" class="message-sender">Diti</strong>
      <div class="message-bubble">
        <template
          v-for="(block, i) in messageBlocks"
          :key="i"
        >
          <p v-if="block.type === 'text'">{{ block.text }}</p>
          <ul
            v-else
            class="message-bullet-list"
          >
            <li
              v-for="(item, j) in block.items"
              :key="j"
            >
              <strong v-if="item.label">{{ item.label }}</strong>{{ item.rest }}
            </li>
          </ul>
        </template>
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

const splitBulletItem = (line) => {
  const text = line.slice(2)
  const colonIndex = text.indexOf(':')

  if (colonIndex === -1) return { label: '', rest: text }

  return {
    label: text.slice(0, colonIndex + 1),
    rest: text.slice(colonIndex + 1),
  }
}

const messageBlocks = computed(() => {
  const lines = props.message.message.split('\n')
  const blocks = []
  let currentList = null

  lines.forEach((line) => {
    if (!line.trim()) {
      currentList = null
      return
    }

    if (line.startsWith('• ')) {
      if (!currentList) {
        currentList = { type: 'list', items: [] }
        blocks.push(currentList)
      }
      currentList.items.push(splitBulletItem(line))
    } else {
      currentList = null
      blocks.push({ type: 'text', text: line })
    }
  })

  return blocks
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
  margin: 0 0 10px;
  font-size: 14px;
  font-weight: 500;
  line-height: 1.7;
  white-space: pre-line;
}

.message-bullet-list {
  margin: 0 0 10px;
  padding-left: 18px;
}

.message-bullet-list li {
  margin-bottom: 5px;
  font-size: 14px;
  font-weight: 500;
  line-height: 1.6;
}

.message-bullet-list li:last-child {
  margin-bottom: 0;
}

.message-bullet-list li strong {
  color: #6b55d8;
  font-weight: 800;
}

.message-bubble > *:last-child {
  margin-bottom: 0;
}

@media (max-width: 768px) {
  .message-content { max-width: 85%; }
}
</style>