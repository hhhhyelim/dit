from django.db import models
from django.conf import settings

# 1. dbti_types (DBTI 유형 명세 테이블)
class DbtiType(models.Model):
    type_code = models.CharField(max_length=4, primary_key=True, help_text="SFV, SFL 등 고유 코드")
    type_name = models.CharField(max_length=50)
    short_description = models.CharField(max_length=255)
    description = models.TextField()
    strengths = models.JSONField(help_text="강점 배열 데이터 저장")
    recommended_keywords = models.JSONField(help_text="추천 키워드 배열 데이터 저장")
    character_image = models.CharField(max_length=255)

    def __str__(self):
        return f"[{self.type_code}] {self.type_name}"


# 2. dbti_compatibilities (대칭 및 궁합 조율 테이블)
class DbtiCompatibility(models.Model):
    base_type = models.ForeignKey(DbtiType, on_delete=models.CASCADE, related_name='base_compatibilities')
    target_type = models.ForeignKey(DbtiType, on_delete=models.CASCADE, related_name='target_compatibilities')
    compatibility_type = models.CharField(max_length=10, help_text="good 또는 caution 분류")
    compatibility_description = models.TextField()

    def __str__(self):
        return f"{self.base_type.type_code} -> {self.target_type.type_code} ({self.compatibility_type})"


# 3. dbti_questions (질문 본체 테이블)
class DbtiQuestion(models.Model):
    question_order = models.IntegerField(unique=True, help_text="질문 출력 정렬 순서")
    question_text = models.CharField(max_length=255, help_text="질문 텍스트 내용")

    def __str__(self):
        return f"순서 {self.question_order}: {self.question_text[:20]}"


# 4. dbti_options (질문 하위 선택지 테이블)
class DbtiOption(models.Model):
    question = models.ForeignKey(DbtiQuestion, on_delete=models.CASCADE, related_name='options')
    option_text = models.CharField(max_length=50, help_text="선택지 요약 (예: 혼자 메모)")
    description = models.CharField(max_length=255, help_text="선택지 상세 (예: 일단 혼자 노트에 정리한다.)")
    score_value = models.CharField(max_length=2, help_text="연산용 성향 축 인덱스 값 (S, T, F, D, V, L)")

    def __str__(self):
        return f"Q{self.question.question_order} 옵션: {self.option_text}"


# 5. dbti_test_results (사용자 검사 결과 헤더 테이블)
class DbtiTestResult(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    dbti_type = models.ForeignKey(DbtiType, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        username = self.user.nickname if self.user else "비회원"
        return f"{username} 결과: {self.dbti_type_id} ({self.created_at.strftime('%Y-%m-%d')})"