<template>
  <div class="py-5">
    <div class="text-center mb-5">
      <h3 class="fw-black text-dark mb-2">DBTI 유형 미리보기</h3>
      <p class="text-muted small">검사 전 8가지 개발 성향 유형을 미리 살펴보세요.</p>
    </div>

    <div class="row row-cols-2 row-cols-md-4 g-3 mb-5">
      <div v-for="typeItem in sampleTypes" :key="typeItem.code" class="col">
        <button
          type="button"
          class="btn w-100 py-3 rounded-4 border fw-bold type-tab-btn"
          :class="selectedTypeCode === typeItem.code ? 'active-tab' : 'inactive-tab'"
          @click="selectedTypeCode = typeItem.code"
        >
          <div class="fs-5 mb-1">{{ typeItem.code }}</div>
          <div class="small fw-medium">{{ typeItem.name }}</div>
        </button>
      </div>
    </div>

    <div v-if="activeType" class="card border-0 shadow-sm p-4 p-md-5 rounded-4 bg-white">
      <div class="row align-items-center">
        <div class="col-12 col-md-4 text-center mb-4 mb-md-0">
          <img 
            :src="dbtiTypeCharacterImg" 
            alt="DBTI 유형 캐릭터" 
            class="img-fluid mx-auto"
            style="max-width: 240px; height: auto; object-fit: contain;"
          />
        </div>
        
        <div class="col-12 col-md-8">
          <span class="text-indigo fw-bold small">{{ activeType.name }}</span>
          <h2 class="fw-black text-dark my-1">{{ activeType.code }}</h2>
          <p class="text-secondary fw-medium mb-4">{{ activeType.description }}</p>
          
          <hr class="my-4 text-light-gray" />

          <div class="mb-4">
            <h6 class="fw-bold text-dark mb-3">🔷 강점</h6>
            <ul class="list-unstyled d-flex flex-column gap-2 mb-0">
              <li v-for="(strength, idx) in activeType.strengths" :key="idx" class="text-secondary small d-flex gap-2">
                <span>•</span> {{ strength }}
              </li>
            </ul>
          </div>

          <div>
            <h6 class="fw-bold text-dark mb-3">💡 추천 프로젝트</h6>
            <div class="d-flex flex-wrap gap-2">
              <span 
                v-for="(project, idx) in activeType.projects" 
                :key="idx"
                class="badge bg-indigo-light text-indigo rounded-pill px-3 py-2 border border-indigo-subtle"
              >
                # {{ project }}
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
// 🎯 지정해주신 유형별 이미지 명세를 안전하게 바인딩합니다.
import dbtiTypeCharacterImg from '@/assets/images/dbti/DbtiTypeCharacter.png'

const selectedTypeCode = ref('SFV')

const sampleTypes = ref([
  {
    code: 'SFV',
    name: '스피드 디자이너',
    description: '빠른 실행과 시각적 완성도를 중요하게 생각하는 타입',
    strengths: ['아이디어를 빠르게 시각화하고 프로토타입으로 구현해요.', '사용자 경험과 디자인 완성도를 동시에 챙겨요.', '감각적인 연출과 디테일에 민감해요.'],
    projects: ['포트폴리오 사이트', '랜딩페이지', '크롬 익스텐션']
  },
  {
    code: 'SFL',
    name: '스피드 빌더',
    description: '생각보다 실행을 우선하며 빠른 개발 속도를 즐기는 타입',
    strengths: ['빠른 기능 구현과 MVP 제작에 강해요.', '시행착오를 두려워하지 않고 바로 실행해요.', '짧은 시간 안에 결과물을 완성하는 데 능숙해요.'],
    projects: ['간단한 AI 서비스', '자동화 툴', '사이드 프로젝트']
  },
  {
    code: 'SDV',
    name: '퍼펙트 프론트',
    description: '디테일한 UI/UX와 높은 완성도를 추구하는 타입',
    strengths: ['UI 디테일과 인터랙션 구현에 강해요.', '높은 완성도의 사용자 경험을 추구해요.', '코드 퀄리티와 디자인 정합성을 중요하게 생각해요.'],
    projects: ['디자인 시스템', '인터랙티브 웹', '프론트엔드 라이브러리']
  },
  {
    code: 'SDL',
    name: '아키텍트',
    description: '구조와 설계를 중요하게 생각하는 타입',
    strengths: ['구조적인 설계와 코드 품질에 강해요.', '확장성과 유지보수를 고려해 개발해요.', '문제를 체계적으로 분석하고 해결해요.'],
    projects: ['오픈소스 라이브러리', '백엔드 프레임워크', '아키텍처 설계']
  },
  {
    code: 'TFV',
    name: '해커톤 디자이너',
    description: '협업 속에서 아이디어를 시각화하며 빠르게 결과물을 만들어내는 타입',
    strengths: ['협업 기반의 빠른 디자인 작업에 강해요.', '팀 분위기를 살리고 아이디어를 연결해요.', '짧은 기간 안에 임팩트 있는 결과물을 만들어요.'],
    projects: ['해커톤 MVP 서비스', '팀 포트폴리오']
  },
  {
    code: 'TFL',
    name: '해커톤 빌더',
    description: '팀 프로젝트에서 빠른 구현과 실행력을 담당하는 타입',
    strengths: ['팀 프로젝트에서 빠른 개발 속도를 보여줘요.', '아이디어를 바로 기능으로 구현해요.', '협업과 커뮤니케이션에 적극적이에요.'],
    projects: ['해커톤 개발', '팀 사이드 프로젝트', 'MVP 개발']
  },
  {
    code: 'TDV',
    name: '팀 프론트 리더',
    description: '팀과의 소통을 바탕으로 높은 완성도의 결과물을 만드는 타입',
    strengths: ['협업과 일정 조율 능력이 뛰어나요.', '사용자 중심의 UI/UX를 고민해요.', '팀의 방향성과 완성도를 함께 챙겨요.'],
    projects: ['서비스형 프론트엔드', '프로젝트 팀 리딩', 'UI 개선 프로젝트']
  },
  {
    code: 'TDL',
    name: '풀스택 설계자',
    description: '서비스 전체 흐름과 구조를 함께 고민하는 타입',
    strengths: ['전체 서비스 구조를 통합적으로 바라봐요.', '프론트·백엔드 모두 유연하게 다뤄요.', '실서비스 수준의 안정성과 완성도를 추구해요.'],
    projects: ['풀스택 서비스', '팀 장기 프로젝트', '실제 배포형 서비스']
  }
])

const activeType = computed(() => {
  return sampleTypes.value.find(t => t.code === selectedTypeCode.value)
})
</script>

<style scoped>
.type-tab-btn {
  transition: all 0.2s ease-in-out;
}
.active-tab {
  background-color: #f0f3ff !important;
  border-color: #5c4eff !important;
  color: #5c4eff !important;
}
.inactive-tab {
  background-color: #ffffff;
  border-color: #eef1f8;
  color: #6c757d;
}
.inactive-tab:hover {
  background-color: #f8f9fa;
  border-color: #ced4da;
}
.text-indigo { color: #5c4eff !important; }
.bg-indigo-light { background-color: #e0e7ff !important; }
</style>