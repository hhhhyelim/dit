<template>
  <main class="mypage-page">
    <section
      v-if="authStore.mypage"
      class="mypage-layout"
    >
      <MyPageSidebar />

      <section class="mypage-main">
        <section class="account-settings-card">
          <div class="account-settings-header">
            <div>
              <h2>계정 설정</h2>
              <p>로그인 정보와 계정 상태를 확인하세요.</p>
            </div>
          </div>

          <div class="account-tabs">
            <button
              type="button"
              :class="{ active: activeTab === 'security' }"
              @click="activeTab = 'security'"
            >
              보안
            </button>
            <button
              type="button"
              :class="{ active: activeTab === 'status' }"
              @click="activeTab = 'status'"
            >
              상태
            </button>
          </div>

          <div
            v-if="activeTab === 'security'"
            class="account-panel"
          >
            <article class="account-section">
              <div>
                <span class="account-section-label">계정 정보</span>
                <h3>프로필과 연락처</h3>
                <p>Dit에서 사용하는 기본 계정 정보입니다.</p>
              </div>

              <div class="account-info-list">
                <div>
                  <span>닉네임</span>
                  <strong>{{ authStore.mypage.nickname }}</strong>
                </div>
                <div>
                  <span>이메일</span>
                  <strong>{{ authStore.mypage.email }}</strong>
                </div>
              </div>
            </article>

            <article class="account-section">
              <div>
                <span class="account-section-label">로그인 방법</span>
                <h3>비밀번호</h3>
                <p>계정 보호를 위해 주기적으로 비밀번호를 변경해주세요.</p>
              </div>

              <button
                type="button"
                class="account-action-btn"
                @click="togglePasswordForm"
              >
                {{ isPasswordFormOpen ? '닫기' : '비밀번호 변경' }}
              </button>
            </article>

            <form
              v-if="isPasswordFormOpen"
              class="password-change-form"
              @submit.prevent="submitPasswordChange"
            >
              <div class="account-form-row">
                <label for="currentPassword">현재 비밀번호</label>
                <input
                  id="currentPassword"
                  v-model.trim="passwordForm.current_password"
                  type="password"
                  placeholder="현재 비밀번호를 입력하세요"
                >
                <p v-if="passwordErrors.current_password" class="account-form-error">
                  {{ passwordErrors.current_password }}
                </p>
              </div>

              <div class="account-form-grid">
                <div class="account-form-row">
                  <label for="newPassword">새 비밀번호</label>
                  <input
                    id="newPassword"
                    v-model.trim="passwordForm.new_password"
                    type="password"
                    placeholder="새 비밀번호"
                  >
                  <p v-if="passwordErrors.new_password" class="account-form-error">
                    {{ passwordErrors.new_password }}
                  </p>
                </div>

                <div class="account-form-row">
                  <label for="newPasswordConfirm">새 비밀번호 확인</label>
                  <input
                    id="newPasswordConfirm"
                    v-model.trim="passwordForm.new_password_confirm"
                    type="password"
                    placeholder="새 비밀번호 확인"
                  >
                  <p v-if="passwordErrors.new_password_confirm" class="account-form-error">
                    {{ passwordErrors.new_password_confirm }}
                  </p>
                </div>
              </div>

              <p v-if="passwordMessage" class="account-form-message">
                {{ passwordMessage }}
              </p>

              <div class="account-form-actions">
                <button
                  type="button"
                  class="account-form-cancel-btn"
                  :disabled="isPasswordSubmitting"
                  @click="closePasswordForm"
                >
                  취소
                </button>
                <button
                  type="submit"
                  class="account-form-submit-btn"
                  :disabled="isPasswordSubmitting"
                >
                  {{ isPasswordSubmitting ? '변경 중' : '변경하기' }}
                </button>
              </div>
            </form>

            <article class="account-section danger">
              <div>
                <span class="account-section-label">계정 관리</span>
                <h3>계정 삭제</h3>
                <p>계정을 삭제하면 DBTI 검사 기록, 저장 프로젝트, 커뮤니티 활동 내역이 삭제될 수 있어요.</p>
              </div>

              <button
                type="button"
                class="account-danger-btn"
                @click="toggleDeleteForm"
              >
                {{ isDeleteFormOpen ? '닫기' : '계정 삭제' }}
              </button>
            </article>

            <form
              v-if="isDeleteFormOpen"
              class="account-delete-form"
              @submit.prevent="submitAccountDelete"
            >
              <div class="account-delete-warning">
                <strong>삭제 전 확인해주세요</strong>
                <p>
                  계정을 삭제하면 프로필, DBTI 검사 기록, 저장 프로젝트, 커뮤니티 활동 내역을 되돌릴 수 없어요.
                </p>
              </div>

              <div class="account-form-grid">
                <div class="account-form-row">
                  <label for="deletePassword">현재 비밀번호</label>
                  <input
                    id="deletePassword"
                    v-model.trim="deleteForm.current_password"
                    type="password"
                    placeholder="현재 비밀번호"
                  >
                  <p v-if="deleteErrors.current_password" class="account-form-error">
                    {{ deleteErrors.current_password }}
                  </p>
                </div>

                <div class="account-form-row">
                  <label for="deleteConfirmText">확인 문구</label>
                  <input
                    id="deleteConfirmText"
                    v-model.trim="deleteForm.confirm_text"
                    type="text"
                    placeholder="계정 삭제"
                  >
                  <p v-if="deleteErrors.confirm_text" class="account-form-error">
                    {{ deleteErrors.confirm_text }}
                  </p>
                </div>
              </div>

              <p v-if="deleteMessage" class="account-form-error">
                {{ deleteMessage }}
              </p>

              <div class="account-form-actions">
                <button
                  type="button"
                  class="account-form-cancel-btn"
                  :disabled="isDeleteSubmitting"
                  @click="closeDeleteForm"
                >
                  취소
                </button>
                <button
                  type="submit"
                  class="account-form-danger-submit-btn"
                  :disabled="isDeleteSubmitting"
                >
                  {{ isDeleteSubmitting ? '삭제 중' : '계정 삭제하기' }}
                </button>
              </div>
            </form>
          </div>

          <div
            v-else
            class="account-panel"
          >
            <article class="account-status-hero">
              <div class="account-status-icon">
                ✓
              </div>
              <div>
                <h3>회원님의 계정은 양호해요</h3>
                <p>
                  <button
                    type="button"
                    class="account-inline-link"
                    @click="openPolicyModal('terms')"
                  >
                    Dit 이용 약관
                  </button>
                  및
                  <button
                    type="button"
                    class="account-inline-link"
                    @click="openPolicyModal('community')"
                  >
                    커뮤니티 지침
                  </button>
                  을 잘 지켜주셔서 감사합니다.
                  앞으로도 서로에게 도움이 되는 활동을 이어가 주세요.
                </p>
              </div>
            </article>

            <div class="account-status-grid">
              <article>
                <span>커뮤니티 활동 상태</span>
                <strong>정상</strong>
              </article>
              <article>
                <span>계정 보안 상태</span>
                <strong>정상</strong>
              </article>
              <article>
                <span>제한 내역</span>
                <strong>없음</strong>
              </article>
            </div>

            <article class="account-policy-note">
              <h3>계정 이용 안내</h3>
              <p>
                타인을 불쾌하게 하는 게시글, 부적절한 홍보, 허위 정보 공유 등 커뮤니티 지침을 위반하면
                게시글 숨김, 커뮤니티 이용 제한, 계정 제한 조치가 적용될 수 있어요.
              </p>
            </article>
          </div>
        </section>
      </section>
    </section>

    <section
      v-else
      class="mypage-loading"
    >
      마이페이지 정보를 불러오는 중입니다...
    </section>

    <div
      v-if="policyModalType"
      class="account-policy-modal-backdrop"
      @click.self="closePolicyModal"
    >
      <section class="account-policy-modal">
        <header>
          <div>
            <span>{{ policyModalContent.label }}</span>
            <h2>{{ policyModalContent.title }}</h2>
          </div>
          <button
            type="button"
            aria-label="닫기"
            @click="closePolicyModal"
          >
            ✕
          </button>
        </header>

        <div class="account-policy-modal-body">
          <p>{{ policyModalContent.description }}</p>

          <ul>
            <li
              v-for="item in policyModalContent.items"
              :key="item"
            >
              {{ item }}
            </li>
          </ul>
        </div>
      </section>
    </div>
  </main>
</template>

<script setup>
import { computed, reactive, onMounted, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

import MyPageSidebar from '@/components/mypage/MyPageSidebar.vue'

const authStore = useAuthStore()
const activeTab = ref('security')
const policyModalType = ref('')
const isPasswordFormOpen = ref(false)
const isPasswordSubmitting = ref(false)
const isDeleteFormOpen = ref(false)
const isDeleteSubmitting = ref(false)
const passwordMessage = ref('')
const deleteMessage = ref('')
const passwordErrors = reactive({
  current_password: '',
  new_password: '',
  new_password_confirm: '',
})
const deleteErrors = reactive({
  current_password: '',
  confirm_text: '',
})
const passwordForm = reactive({
  current_password: '',
  new_password: '',
  new_password_confirm: '',
})
const deleteForm = reactive({
  current_password: '',
  confirm_text: '',
})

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
}

const policyModalContent = computed(() => {
  return policyContent[policyModalType.value] || {
    label: '',
    title: '',
    description: '',
    items: [],
  }
})

const openPolicyModal = function (type) {
  policyModalType.value = type
}

const closePolicyModal = function () {
  policyModalType.value = ''
}

const resetPasswordErrors = function () {
  passwordErrors.current_password = ''
  passwordErrors.new_password = ''
  passwordErrors.new_password_confirm = ''
  passwordMessage.value = ''
}

const resetPasswordForm = function () {
  passwordForm.current_password = ''
  passwordForm.new_password = ''
  passwordForm.new_password_confirm = ''
  resetPasswordErrors()
}

const togglePasswordForm = function () {
  isPasswordFormOpen.value = !isPasswordFormOpen.value

  if (!isPasswordFormOpen.value) {
    resetPasswordForm()
  }
}

const closePasswordForm = function () {
  isPasswordFormOpen.value = false
  resetPasswordForm()
}

const resetDeleteErrors = function () {
  deleteErrors.current_password = ''
  deleteErrors.confirm_text = ''
  deleteMessage.value = ''
}

const resetDeleteForm = function () {
  deleteForm.current_password = ''
  deleteForm.confirm_text = ''
  resetDeleteErrors()
}

const toggleDeleteForm = function () {
  isDeleteFormOpen.value = !isDeleteFormOpen.value

  if (!isDeleteFormOpen.value) {
    resetDeleteForm()
  }
}

const closeDeleteForm = function () {
  isDeleteFormOpen.value = false
  resetDeleteForm()
}

const isStrongPassword = function (value) {
  return /^(?=.*[A-Za-z])(?=.*\d)(?=.*[^A-Za-z\d]).{8,}$/.test(value)
}

const validatePasswordForm = function () {
  resetPasswordErrors()

  if (!passwordForm.current_password) {
    passwordErrors.current_password = '현재 비밀번호를 입력해주세요.'
  }

  if (!passwordForm.new_password) {
    passwordErrors.new_password = '새 비밀번호를 입력해주세요.'
  } else if (!isStrongPassword(passwordForm.new_password)) {
    passwordErrors.new_password = '8자 이상, 영문/숫자/특수문자를 포함해주세요.'
  }

  if (!passwordForm.new_password_confirm) {
    passwordErrors.new_password_confirm = '새 비밀번호 확인을 입력해주세요.'
  } else if (passwordForm.new_password !== passwordForm.new_password_confirm) {
    passwordErrors.new_password_confirm = '새 비밀번호가 일치하지 않습니다.'
  }

  return !passwordErrors.current_password &&
    !passwordErrors.new_password &&
    !passwordErrors.new_password_confirm
}

const applyServerErrors = function (errors) {
  if (!errors || typeof errors !== 'object') return

  Object.entries(errors).forEach(([key, value]) => {
    const message = Array.isArray(value) ? value[0] : value

    if (key in passwordErrors) {
      passwordErrors[key] = message
    } else if (!passwordMessage.value) {
      passwordMessage.value = message
    }
  })
}

const applyDeleteServerErrors = function (errors) {
  if (!errors || typeof errors !== 'object') return

  Object.entries(errors).forEach(([key, value]) => {
    const message = Array.isArray(value) ? value[0] : value

    if (key in deleteErrors) {
      deleteErrors[key] = message
    } else if (!deleteMessage.value) {
      deleteMessage.value = message
    }
  })
}

const submitPasswordChange = async function () {
  if (!validatePasswordForm()) return

  isPasswordSubmitting.value = true

  const result = await authStore.changePassword({
    current_password: passwordForm.current_password,
    new_password: passwordForm.new_password,
    new_password_confirm: passwordForm.new_password_confirm,
  })

  isPasswordSubmitting.value = false

  if (result.success) {
    alert(result.message)
    closePasswordForm()
    return
  }

  applyServerErrors(result.errors)

  if (!passwordMessage.value) {
    passwordMessage.value = result.message
  }
}

const validateDeleteForm = function () {
  resetDeleteErrors()

  if (!deleteForm.current_password) {
    deleteErrors.current_password = '현재 비밀번호를 입력해주세요.'
  }

  if (deleteForm.confirm_text !== '계정 삭제') {
    deleteErrors.confirm_text = '"계정 삭제"를 정확히 입력해주세요.'
  }

  return !deleteErrors.current_password && !deleteErrors.confirm_text
}

const submitAccountDelete = async function () {
  if (!validateDeleteForm()) return

  const confirmed = window.confirm('정말 계정을 삭제할까요? 이 작업은 되돌릴 수 없습니다.')
  if (!confirmed) return

  isDeleteSubmitting.value = true

  const result = await authStore.deleteAccount({
    current_password: deleteForm.current_password,
  })

  isDeleteSubmitting.value = false

  if (result.success) {
    alert(result.message)
    return
  }

  applyDeleteServerErrors(result.errors)

  if (!deleteMessage.value) {
    deleteMessage.value = result.message
  }
}

onMounted(() => {
  if (authStore.isLogin && !authStore.mypage) {
    authStore.getMyPage()
  }
})
</script>
