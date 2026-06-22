<template>
  <nav class="navbar navbar-expand-sm navbar-light bg-white border-bottom sticky-top px-3">
    <div class="container-fluid max-w-7xl">
      
      <router-link :to="{ name: 'home' }" class="navbar-brand py-0 d-flex align-items-center">
        <img 
          :src="logoImg" 
          alt="Dit 로고" 
          style="height: 32px; width: auto; object-fit: contain;" 
        />
      </router-link>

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
            <router-link :to="{ name: 'home' }" class="nav-link text-secondary fw-medium" active-class="active text-indigo fw-bold" exact>DBTI</router-link>
          </li>
          <li class="nav-item">
            <router-link :to="{ name: 'home' }" class="nav-link text-secondary fw-medium" active-class="active text-indigo fw-bold">프로젝트추천</router-link>
          </li>
          <li class="nav-item">
            <router-link :to="{ name: 'home' }" class="nav-link text-secondary fw-medium" active-class="active text-indigo fw-bold">커뮤니티</router-link>
          </li>
        </ul>

        <div class="d-flex align-items-center">
          
          <template v-if="!authStore.isLogin">
            <router-link 
              :to="{ name: 'login' }" 
              class="btn btn-outline-secondary rounded-pill px-4"
            >
              로그인
            </router-link>
          </template>

          <template v-else>
            <div class="dropdown">
              <button 
                class="btn d-flex align-items-center gap-2 border-0 dropdown-toggle"
                type="button"
                @click="toggleDropdown"
              >
                <div 
                  class="rounded-circle d-flex align-items-center justify-content-center border border-indigo text-indigo fw-bold"
                  style="width: 36px; height: 36px; background-color: #e0e7ff;"
                >
                  {{ authStore.user?.nickname?.charAt(0) || 'D' }}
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
                  <router-link :to="{ name: 'home' }" class="dropdown-item rounded-3 py-2 text-secondary" @click="isDropdownOpen = false">마이페이지</router-link>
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
import { ref } from 'vue'
import logoImg from '@/assets/images/common/Logo.png'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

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
</style>