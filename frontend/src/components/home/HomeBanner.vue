<template>
  <header class="container-fluid bg-white position-relative pt-5 pb-5 d-flex align-items-center" style="min-height: 500px;">
    <div class="container position-relative pt-4">
      
      <div class="row align-items-center position-relative" style="z-index: 1;">
        <div class="col-lg-7 text-start">
          <span class="badge bg-light text-indigo mb-3 px-3 py-2 rounded-pill shadow-sm border border-indigo-light fw-semibold font-inter fs-7">
            ✨ DBTI 기반 프로젝트 추천 서비스
          </span>
          <h1 class="fw-black text-dark mb-3 tracking-tight font-inter" style="font-size: 3.25rem; line-height: 1.25;">
            나에게 맞는 <br />
            <span class="text-indigo">개발 프로젝트</span>를 찾아보세요
          </h1>
          <p class="fs-5 text-secondary mb-4 font-inter fw-normal" style="line-height: 1.6;">
            DBTI로 개발 성향을 분석하고,<br />
            디티가 어울리는 프로젝트를 추천해드려요.
          </p>
          
          <button 
            class="btn btn-indigo rounded-3 px-4 py-2-5 shadow-sm border-0 text-white fw-medium font-inter fs-7 transform-hover"
            @click="goToDbti"
          >
            DBTI 검사 시작하기 &nbsp;&rarr;
          </button>
        </div>
        
        <div class="col-lg-5 text-center">
          <img 
            :src="characterOnlyImg" 
            alt="Diti 캐릭터" 
            class="img-fluid" 
            style="max-height: 420px; object-fit: contain;" 
          />
        </div>
      </div>

    </div>
  </header>
</template>

<script setup>
import { useRouter } from 'vue-router'
import characterOnlyImg from '@/assets/images/home/HomeCharacter.png'

// 🎯 라우터 인스턴스 생성
const router = useRouter()

// 🎯 버튼 클릭 시 DBTI 메인 페이지로 이동하는 함수
const goToDbti = () => {
  router.push({ name: 'dbti-main' })
}
</script>

<style scoped>
.text-indigo { color: #5c4eff !important; }
.btn-indigo { background-color: #5c4eff !important; transition: all 0.2s ease-in-out; }
.btn-indigo:hover { background-color: #493cd9 !important; }
.border-indigo-light { border-color: #e5e0ff !important; }
.fs-7 { font-size: 0.85rem !important; }
.py-2-5 { padding-top: 0.65rem !important; padding-bottom: 0.65rem !important; }
.transform-hover { transition: transform 0.15s ease; }
.transform-hover:active { transform: scale(0.97); }
</style>