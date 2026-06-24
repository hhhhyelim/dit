<template>
  <div
    v-if="type"
    class="account-policy-modal-backdrop"
    @click.self="$emit('close')"
  >
    <section class="account-policy-modal">
      <header>
        <div>
          <span>{{ content.label }}</span>
          <h2>{{ content.title }}</h2>
        </div>
        <button
          type="button"
          aria-label="닫기"
          @click="$emit('close')"
        >
          ✕
        </button>
      </header>

      <div class="account-policy-modal-body">
        <p>{{ content.description }}</p>

        <ul>
          <li
            v-for="item in content.items"
            :key="item"
          >
            {{ item }}
          </li>
        </ul>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  type: {
    type: String,
    default: '',
  },
})

defineEmits(['close'])

const policyContent = {
  terms: {
    label: 'Terms',
    title: 'Dit 이용 약관',
    description: 'Dit 서비스를 이용할 때 지켜야 하는 기본 약속입니다.',
    items: [
      '타인의 계정을 무단으로 사용하거나 접근해서는 안 됩니다.',
      '서비스를 방해하거나 비정상적인 방법으로 기능을 악용해서는 안 됩니다.',
      'DBTI 결과와 프로젝트 추천은 참고용 정보이며, 최종 판단은 사용자의 선택에 따릅니다.',
      '계정 정보와 활동 내역은 서비스 제공과 사용자 경험 개선을 위해 필요한 범위에서 사용됩니다.',
    ],
  },
  community: {
    label: 'Community',
    title: '커뮤니티 지침',
    description: '서로에게 도움이 되는 커뮤니티를 만들기 위한 기준입니다.',
    items: [
      '비방, 혐오 표현, 괴롭힘, 개인정보 공개 등 타인에게 피해를 주는 활동은 제한될 수 있습니다.',
      '허위 정보, 도배, 부적절한 홍보성 게시글은 숨김 또는 삭제될 수 있습니다.',
      '질문과 답변은 서로 존중하는 말투로 작성해주세요.',
      '프로젝트 홍보는 내용과 목적을 명확히 적고, 반복적인 홍보는 피해주세요.',
    ],
  },
  privacy: {
    label: 'Privacy',
    title: '개인정보처리방침',
    description: 'Dit이 회원님의 개인정보를 어떻게 수집하고 이용하는지 안내합니다.',
    items: [
      '회원가입 시 닉네임, 이메일, 비밀번호 등 서비스 제공에 필요한 최소한의 정보만 수집합니다.',
      'DBTI 검사 결과, 프로필, 저장한 프로젝트, 커뮤니티 활동 내역은 맞춤 추천과 서비스 개선 목적으로만 이용됩니다.',
      '수집한 개인정보는 동의 없이 외부에 제공하지 않으며, 법령에 따른 경우에만 예외적으로 제공될 수 있습니다.',
      '회원님이 계정을 삭제하면 위 정보는 모두 파기되며, 법령에서 보관을 요구하는 경우에만 해당 기간 동안 보관됩니다.',
    ],
  },
}

const content = computed(() => {
  return policyContent[props.type] || {
    label: '',
    title: '',
    description: '',
    items: [],
  }
})
</script>
