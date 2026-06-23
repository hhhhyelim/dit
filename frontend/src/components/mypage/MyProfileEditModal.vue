<template>
  <div class="profile-modal-backdrop">
    <section class="profile-edit-modal">
      <div class="profile-modal-header">
        <div>
          <h2>프로필 설정</h2>
          <p>내 정보를 입력하고 Dit에서 나에게 맞는 추천을 받아보세요</p>
        </div>

        <button type="button" class="profile-modal-close-btn" @click="$emit('close')">
          ×
        </button>
      </div>

      <div class="profile-modal-content">
        <div class="edit-form">
          <div class="form-row">
            <label>프로필 이미지</label>

            <div class="profile-image-editor">
              <div class="profile-image-main">
                <img
                  v-if="selectedProfileImage"
                  :src="selectedProfileImage"
                  alt="선택한 프로필 이미지"
                >

                <span v-else>
                  {{ previewInitial }}
                </span>

                <button
                  type="button"
                  class="camera-btn"
                  @click="toggleImageMenu"
                >
                  📷
                </button>
              </div>

              <div
                v-if="isImageMenuOpen"
                class="profile-image-menu"
              >
                <button type="button" @click="onUploadClick">
                  사진 올리기
                </button>

                <button type="button" @click="openDefaultImagePicker">
                  기본 이미지 선택하기
                </button>
              </div>
            </div>

            <p class="profile-image-guide">
              권장 사이즈 : 400 × 400px
            </p>

            <div
              v-if="isDefaultPickerOpen"
              class="default-image-picker"
            >
              <p>기본 이미지 선택</p>

              <div class="default-image-list">
                <button
                  v-for="image in profileImages"
                  :key="image.id"
                  type="button"
                  class="default-image-option"
                  :class="{ selected: form.profile_image === image.id }"
                  @click="selectDefaultImage(image.id)"
                >
                  <img
                    :src="image.src"
                    :alt="image.alt"
                  >
                </button>
              </div>
            </div>
          </div>

          <div class="form-row">
            <label for="nickname">닉네임</label>
            <input
              id="nickname"
              v-model.trim="form.nickname"
              type="text"
              maxlength="20"
              placeholder="닉네임"
            >
            <span class="input-count">{{ form.nickname.length }}/20</span>
          </div>

          <div class="form-row">
            <label for="email">이메일</label>
            <input
              id="email"
              :value="mypage?.email"
              type="email"
              disabled
            >
          </div>

          <div class="form-grid">
            <div class="form-row">
              <label for="major">전공</label>
              <input
                id="major"
                v-model.trim="form.major"
                type="text"
                maxlength="50"
                placeholder="예: 컴퓨터공학과"
              >
            </div>

            <div class="form-row">
              <label for="desiredJob">희망 분야</label>
              <input
                id="desiredJob"
                v-model.trim="form.desired_job"
                type="text"
                maxlength="50"
                placeholder="예: 백엔드 개발"
              >
            </div>
          </div>

          <div class="form-row">
            <label>
              사용 기술 <span class="sub-label">최대 5개 선택</span>
            </label>

            <div class="skill-select-list">
              <label
                v-for="skill in skillOptions"
                :key="skill"
                class="skill-chip"
                :class="{ selected: form.skills.includes(skill) }"
              >
                <input
                  v-model="form.skills"
                  type="checkbox"
                  :value="skill"
                  :disabled="!form.skills.includes(skill) && form.skills.length >= 5"
                >
                {{ skill }}
              </label>
            </div>
          </div>

          <div class="form-row">
            <label for="bio">한 줄 소개</label>
            <textarea
              id="bio"
              v-model.trim="form.bio"
              maxlength="150"
              placeholder="나를 소개하는 문장을 입력하세요"
            ></textarea>
            <span class="input-count">{{ form.bio.length }}/150</span>
          </div>

          <button type="button" class="save-btn" @click="onSave">
            저장하기
          </button>
        </div>

        <aside class="profile-preview">
          <h3>프로필 미리보기</h3>

          <div class="preview-card">
            <div class="preview-avatar">
              <img
                v-if="selectedProfileImage"
                :src="selectedProfileImage"
                alt="선택한 프로필 이미지"
              >

              <span v-else>
                {{ previewInitial }}
              </span>
            </div>

            <strong>{{ form.nickname || '닉네임' }}</strong>
            <p>{{ form.major || '전공' }}</p>
            <p>{{ form.desired_job || '희망 분야' }}</p>

            <div class="preview-skills">
              <span
                v-for="skill in form.skills"
                :key="skill"
              >
                {{ skill }}
              </span>

              <p v-if="form.skills.length === 0">
                선택한 기술이 없습니다.
              </p>
            </div>
          </div>

          <div class="preview-bio">
            <h4>한 줄 소개</h4>
            <p>{{ form.bio || '아직 소개가 없습니다.' }}</p>
          </div>
        </aside>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed, reactive, ref, watch } from 'vue'

import profile1Img from '@/assets/images/profile/profile1.png'
import profile2Img from '@/assets/images/profile/profile2.png'
import profile3Img from '@/assets/images/profile/profile3.png'
import profile4Img from '@/assets/images/profile/profile4.png'


const props = defineProps({
  mypage: {
    type: Object,
    default: null,
  },
})

const emit = defineEmits(['close', 'save'])

const isImageMenuOpen = ref(false)
const isDefaultPickerOpen = ref(false)

const profileImages = [
  {
    id: 'profile1',
    src: profile1Img,
    alt: '기본 프로필 1',
  },
  {
    id: 'profile2',
    src: profile2Img,
    alt: '기본 프로필 2',
  },
    {
    id: 'profile3',
    src: profile3Img,
    alt: '기본 프로필 3',
  },
    {
    id: 'profile4',
    src: profile4Img,
    alt: '기본 프로필 4',
  },
]

const skillOptions = [
  'Python',
  'Java',
  'JavaScript',
  'Vue',
  'React',
  'Django',
  'Spring',
  'SQL',
  'HTML/CSS',
  'Git',
]

const form = reactive({
  nickname: '',
  profile_image: '',
  major: '',
  desired_job: '',
  skills: [],
  bio: '',
})

watch(
  () => props.mypage,
  (newValue) => {
    if (!newValue) return

    form.nickname = newValue.nickname || ''
    form.profile_image = newValue.profile?.profile_image || ''
    form.major = newValue.profile?.major || ''
    form.desired_job = newValue.profile?.desired_job || ''
    form.skills = newValue.profile?.skills
      ? newValue.profile.skills.split(',').filter((skill) => skill)
      : []
    form.bio = newValue.profile?.bio || ''
  },
  { immediate: true }
)

const previewInitial = computed(() => {
  return form.nickname?.slice(0, 1) || 'D'
})

const selectedProfileImage = computed(() => {
  const selected = profileImages.find((image) => {
    return image.id === form.profile_image
  })

  return selected?.src || ''
})

const toggleImageMenu = function () {
  isImageMenuOpen.value = !isImageMenuOpen.value
}

const openDefaultImagePicker = function () {
  isDefaultPickerOpen.value = true
  isImageMenuOpen.value = false
}

const selectDefaultImage = function (imageId) {
  form.profile_image = imageId
  isDefaultPickerOpen.value = false
}

const onUploadClick = function () {
  alert('사진 업로드 기능은 추후 지원 예정입니다.')
  isImageMenuOpen.value = false
}

const onSave = function () {
  if (!form.nickname) {
    alert('닉네임을 입력해주세요.')
    return
  }

  emit('save', {
    nickname: form.nickname,
    profile: {
      profile_image: form.profile_image,
      major: form.major,
      desired_job: form.desired_job,
      skills: form.skills.join(','),
      bio: form.bio,
    },
  })
}
</script>