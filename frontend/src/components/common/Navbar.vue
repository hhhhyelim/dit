<template>
  <nav class="navbar navbar-expand-sm navbar-light bg-white border-bottom sticky-top dit-navbar">
    <div class="container-fluid dit-nav-inner">
      
      <RouterLink :to="{ name: 'home' }" class="navbar-brand py-0 d-flex align-items-center">
        <img 
          :src="logoImg" 
          alt="Dit 로고" 
          style="height: 32px; width: auto; object-fit: contain;" 
        />
      </RouterLink>

      <button 
        class="navbar-toggler" 
        type="button" 
        @click="isMobileMenuOpen = !isMobileMenuOpen"
      >
        <span class="navbar-toggler-icon"></span>
      </button>

      <div 
        class="collapse navbar-collapse" 
        :class="{ 'show': isMobileMenuOpen }"
      >
        <ul class="navbar-nav ms-auto me-4 mb-2 mb-sm-0 gap-3">
          <li class="nav-item">
            <RouterLink 
              :to="{ name: 'dbti-main' }" 
              class="nav-link text-secondary fw-medium" 
              active-class="active text-indigo fw-bold" 
              exact
            >
              DBTI
            </RouterLink>
          </li>
          <li class="nav-item">

            <RouterLink 
              :to="{ name: 'projects' }" 
              class="nav-link text-secondary fw-medium" 
              active-class="active text-indigo fw-bold"
            >
              프로젝트추천
            </RouterLink>

          </li>
          <li class="nav-item">
            <RouterLink 
              :to="{ name: 'community' }" 
              class="nav-link text-secondary fw-medium" 
              active-class="active text-indigo fw-bold"
            >
              커뮤니티
            </RouterLink>
          </li>
        </ul>

        <div class="d-flex align-items-center">
          
          <template v-if="!authStore.isLogin">
            <RouterLink 
              :to="{ name: 'login' }" 
              class="btn btn-outline-secondary rounded-pill px-4"
            >
              로그인
            </RouterLink>
          </template>

          <template v-else>
            <div class="dropdown" ref="dropdownRef">
              <button
                class="btn d-flex align-items-center gap-2 border-0 dropdown-toggle"
                type="button"
                @click="toggleDropdown"
              >
                <!-- <div 
                  class="rounded-circle d-flex align-items-center justify-content-center border border-indigo text-indigo fw-bold"
                  style="width: 36px; height: 36px; background-color: #e0e7ff;"
                >
                  {{ authStore.user?.nickname?.charAt(0) || 'D' }}
                </div> -->
                <div 
                  class="navbar-profile-avatar rounded-circle d-flex align-items-center justify-content-center border border-indigo text-indigo fw-bold"
                >
                  <img
                    v-if="selectedProfileImage"
                    :key="selectedProfileImage"
                    :src="selectedProfileImage"
                    alt="프로필 이미지"
                  >

                  <span v-else>
                    {{ avatarInitial }}
                  </span>
                </div>
                <span
                  v-if="displayNickname"
                  class="d-none d-md-inline text-dark font-medium"
                >
                  {{ displayNickname }}님
                </span>
                <span
                  v-else
                  class="navbar-name-skeleton d-none d-md-inline"
                >
                </span>
              </button>

              <ul 
                class="dropdown-menu dropdown-menu-end shadow border-0 p-2 position-absolute end-0"
                :class="{ 'show': isDropdownOpen }"
                style="border-radius: 1rem; margin-top: 0.5rem;"
              >
                <li>

                  <RouterLink 
                    :to="{ name: 'mypage' }" 
                    class="dropdown-item rounded-3 py-2 text-secondary" 
                    @click="isDropdownOpen = false"
                  >
                    마이페이지
                  </RouterLink>

                </li>
                <li>
                  <hr class="dropdown-divider">
                </li>
                <li>
                  <button 
                    @click="handleLogout"
                    class="dropdown-item rounded-3 py-2 text-danger"
                  >
                    로그아웃
                  </button>
                </li>
              </ul>
            </div>
          </template>

        </div>
      </div>

    </div>
  </nav>
</template>

<script setup>
import { computed, ref, watch, onMounted, onUnmounted } from 'vue'
import logoImg from '@/assets/images/common/Logo.png'
import profile1Img from '@/assets/images/profile/profile1.png'
import profile2Img from '@/assets/images/profile/profile2.png'
import profile3Img from '@/assets/images/profile/profile3.png'
import profile4Img from '@/assets/images/profile/profile4.png'
import { useAuthStore } from '@/stores/auth'
import { RouterLink } from 'vue-router'


const authStore = useAuthStore()

const profileImages = {
  profile1: profile1Img,
  profile2: profile2Img,
  profile3: profile3Img,
  profile4: profile4Img,
}

const displayNickname = computed(() => {
  return authStore.mypage?.nickname || authStore.user?.nickname || ''
})

const avatarInitial = computed(() => {
  return displayNickname.value?.charAt(0) || ''
})

const selectedProfileImage = computed(() => {
  const imageKey =
    authStore.mypage?.profile?.profile_image ||
    authStore.mypage?.profile_image ||
    authStore.mypage?.user?.profile?.profile_image ||
    authStore.mypage?.user?.profile_image

  return profileImages[imageKey] || ''
})

watch(
  () => authStore.isLogin,
  (isLogin) => {
    if (isLogin) {
      authStore.getMyPage()
    }
  },
  { immediate: true }
)

const isDropdownOpen = ref(false)
const isMobileMenuOpen = ref(false)
const dropdownRef = ref(null)

const toggleDropdown = () => {
  isDropdownOpen.value = !isDropdownOpen.value
}

const handleLogout = () => {
  isDropdownOpen.value = false
  authStore.logout()
  alert('로그아웃 되었습니다.')
}

const handleClickOutside = (event) => {
  if (dropdownRef.value && !dropdownRef.value.contains(event.target)) {
    isDropdownOpen.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>

<style scoped>
.dit-navbar {
  height: 64px;
  padding-left: 0;
  padding-right: 0;
}

.dit-nav-inner {
  max-width: 1320px;
  height: 100%;
  margin: 0 auto;
  padding-left: 1.5rem;
  padding-right: 1.5rem;
}

.navbar-brand {
  margin-right: 0;
}

.nav-link {
  font-size: 13px;
  font-weight: 700;
}

.nav-link:hover {
  color: #5c4eff !important;
}

.nav-link.active {
  color: #5c4eff !important;
  font-weight: 900 !important;
}

.btn-outline-secondary:hover {
  background-color: #5c4eff;
  border-color: #5c4eff;
  color: #ffffff;
}

.btn-outline-secondary:active {
  background-color: #4638e8 !important;
  border-color: #4638e8 !important;
  color: #ffffff !important;
}

.text-indigo { color: #5c4eff !important; }
.border-indigo { border-color: #5c4eff !important; }
.navbar-profile-avatar {
  width: 36px;
  height: 36px;
  background-color: #e0e7ff;
  overflow: hidden;
}

.navbar-profile-avatar img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

.navbar-profile-avatar span {
  display: flex;
  align-items: center;
  justify-content: center;
}

.navbar-name-skeleton {
  width: 44px;
  height: 14px;
  border-radius: 999px;
  background: #eef0f6;
}
</style>
