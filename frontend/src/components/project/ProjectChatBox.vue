<template>
  <section class="project-chat-box">
    <div class="chat-messages">
      <div class="chat-row bot">
        <div class="chat-avatar">
          D
        </div>

        <div class="chat-content">
          <strong>Dit</strong>
          <div class="chat-bubble">
            안녕하세요. {{ nickname }}님!<br>
            저는 Dit이에요. 나의 DBTI와 프로필을 바탕으로 적합한 프로젝트를 찾아드릴게요.
          </div>
        </div>
      </div>

      <div class="chat-row bot">
        <div class="chat-avatar">
          D
        </div>

        <div class="chat-content">
          <strong>Dit</strong>
          <div class="chat-bubble">
            어떤 프로젝트를 만들고 싶으신가요?
          </div>
        </div>
      </div>

      <div
        v-for="message in messages"
        :key="message.id"
        class="chat-row"
        :class="message.type"
      >
        <div
          v-if="message.type === 'bot'"
          class="chat-avatar"
        >
          D
        </div>

        <div class="chat-content">
          <strong v-if="message.type === 'bot'">Dit</strong>
          <div class="chat-bubble">
            {{ message.text }}
          </div>
        </div>
      </div>
    </div>

    <form class="chat-input-area" @submit.prevent="sendMessage">
      <input
        v-model.trim="inputText"
        type="text"
        placeholder="만들고 싶은 아이디어를 자유롭게 입력해보세요"
      >

      <button type="submit">
        ➤
      </button>
    </form>
  </section>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const inputText = ref('')

const messages = ref([
  {
    id: 1,
    type: 'user',
    text: '팀원들과 함께 협업할 수 있는 추천 서비스를 만들고 싶어요.',
  },
  {
    id: 2,
    type: 'bot',
    text: '좋아요! 협업과 추천 요소가 들어간 프로젝트를 중심으로 골라볼게요.',
  },
])

const nickname = computed(() => {
  return authStore.mypage?.nickname || authStore.user?.nickname || '사용자'
})

const sendMessage = function () {
  if (!inputText.value) return

  messages.value.push({
    id: Date.now(),
    type: 'user',
    text: inputText.value,
  })

  inputText.value = ''

  setTimeout(() => {
    messages.value.push({
      id: Date.now() + 1,
      type: 'bot',
      text: '현재는 데모 화면이라 저장된 추천 예시를 보여드리고 있어요. 나중에 AI 기능이 연결되면 입력한 조건에 맞춰 추천 결과가 바뀔 예정입니다.',
    })
  }, 400)
}
</script>