<template>
  <nav class="navbar navbar-expand-sm navbar-light bg-white border-bottom sticky-top px-3">
    <div class="container-fluid max-w-7xl">
      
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
        <ul class="navbar-nav mx-auto mb-2 mb-sm-0 gap-3">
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
<<<<<<< Updated upstream
            <router-link :to="{ name: 'projects' }" class="nav-link text-secondary fw-medium" active-class="active text-indigo fw-bold">프로젝트추천</router-link>
=======
            <RouterLink 
              :to="{ name: 'home' }" 
              class="nav-link text-secondary fw-medium" 
              active-class="active text-indigo fw-bold"
            >
              프로젝트추천
            </RouterLink>
>>>>>>> Stashed changes
          </li>
          <li class="nav-item">
            <RouterLink 
              :to="{ name: 'home' }" 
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
            <div class="dropdown">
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
                    :src="selectedProfileImage"
                    alt="프로필 이미지"
                  >

                  <span v-else>
                    {{ authStore.user?.nickname?.charAt(0) || 'D' }}
                  </span>
                </div>
                <span class="d-none d-md-inline text-dark font-medium">
                  {{ authStore.user?.nickname }}님
                </span>
              </button>

              <ul 
                class="dropdown-menu dropdown-menu-end shadow border-0 p-2 position-absolute end-0"
                :class="{ 'show': isDropdownOpen }"
                style="border-radius: 1rem; margin-top: 0.5rem;"
              >
                <li>
<<<<<<< Updated upstream
                  <router-link
                    :to="{ name: 'mypage' }"
                    class="dropdown-item rounded-3 py-2 text-secondary"
                    @click="isDropdownOpen = false"
                  >
                    마이페이지
                  </router-link>
=======
                  <RouterLink 
                    :to="{ name: 'home' }" 
                    class="dropdown-item rounded-3 py-2 text-secondary" 
                    @click="isDropdownOpen = false"
                  >
                    마이페이지
                  </RouterLink>
>>>>>>> Stashed changes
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
import { computed, ref } from 'vue'
import logoImg from '@/assets/images/common/Logo.png'
import profile1Img from '@/assets/images/profile/profile1.png'
import profile2Img from '@/assets/images/profile/profile2.png'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const profileImages = {
  profile1: profile1Img,
  profile2: profile2Img,
}

const selectedProfileImage = computed(() => {
  const imageKey = authStore.mypage?.profile?.profile_image

  return profileImages[imageKey] || ''
})

const isDropdownOpen = ref(false)
const isMobileMenuOpen = ref(false)

const toggleDropdown = () => {
  isDropdownOpen.value = !isDropdownOpen.value
}

const handleLogout = () => {
  isDropdownOpen.value = false
  authStore.logout()
  alert('로그아웃 되었습니다.')
}
</script>

<style scoped>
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
</style>