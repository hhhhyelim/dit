from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import DbtiQuestion, DbtiOption, DbtiType, DbtiCompatibility, DbtiTestResult

# 5-1. DBTI 유형 목록 조회
# 📄 backend/dbti/views.py 수정
class DbtiTypeListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        types = DbtiType.objects.all()
        data = []
        for t in types:
            data.append({
                "id": t.pk,
                "code": t.type_code,
                "name": t.type_name,
                "short_description": t.short_description,
                "description": t.description,                         
                "strengths": t.strengths,                             
                "recommended_keywords": t.recommended_keywords,       
                "character_image": t.character_image
            })
        return Response(data, status=status.HTTP_200_OK)

# 5-2. DBTI 유형 상세 조회
class DbtiTypeDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, code):
        t = get_object_or_404(DbtiType, type_code=code.upper())
        data = {
            "id": t.pk,
            "code": t.type_code,
            "name": t.type_name,
            "short_description": t.short_description,
            "description": t.description,
            "strengths": t.strengths,
            "recommended_keywords": t.recommended_keywords,
            "character_image": t.character_image
        }
        return Response(data, status=status.HTTP_200_OK)


# 5-3. DBTI 질문 목록 조회
class DbtiQuestionListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        questions = DbtiQuestion.objects.all().order_by('question_order')
        data = []
        for q in questions:
            options_data = []
            for opt in q.options.all().order_by('id'):
                options_data.append({
                    "id": opt.id,
                    "option_text": opt.option_text,
                    "description": opt.description
                })
            
            data.append({
                "id": q.id,
                "question_order": q.question_order,
                "question_text": q.question_text,
                "options": options_data
            })
        return Response(data, status=status.HTTP_200_OK)


# 5-4. DBTI 검사 결과 생성 및 정밀 다수결 합산 로직
class DbtiResultCreateView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        answers = request.data.get('answers', [])
        if not answers or len(answers) < 9:
            return Response({"error": "9개의 답변 문항 ID 쌍 정보가 모두 유입되어야 합니다."}, status=status.HTTP_400_BAD_REQUEST)
        
        traits = {'S': 0, 'T': 0, 'F': 0, 'D': 0, 'V': 0, 'L': 0}
        
        for ans in answers:
            opt_id = ans.get('option_id')
            option_obj = get_object_or_404(DbtiOption, id=opt_id)
            val = option_obj.score_value
            if val in traits:
                traits[val] += 1

        code_st = 'S' if traits['S'] >= traits['T'] else 'T'
        code_fd = 'F' if traits['F'] >= traits['D'] else 'D'
        code_vl = 'V' if traits['V'] >= traits['L'] else 'L'
        
        determined_code = f"{code_st}{code_fd}{code_vl}"
        
        # 🎯 찌꺼기 텍스트를 지우고 정석대로 get_object_or_404 가 작동하도록 수정 완료!
        type_obj = get_object_or_404(DbtiType, type_code=determined_code)
        
        test_result = DbtiTestResult.objects.create(
            user=request.user,
            dbti_type=type_obj
        )

        return Response({
            "result_id": test_result.id,
            "code": type_obj.type_code,
            "name": type_obj.type_name,
            "short_description": type_obj.short_description,
            "description": type_obj.description,
            "strengths": type_obj.strengths,
            "recommended_keywords": type_obj.recommended_keywords,
            "character_image": type_obj.character_image,
            "created_at": test_result.created_at.strftime("%Y-%m-%dT%H:%M:%S")
        }, status=status.HTTP_201_CREATED)


# 5-5. DBTI 검사 결과 상세 조회
class DbtiResultDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, result_id):
        result = get_object_or_404(DbtiTestResult, id=result_id)

        # 회원이 만든 결과는 본인만 조회 가능 (비회원 결과는 링크 공유 특성상 그대로 허용)
        if result.user_id is not None and result.user_id != getattr(request.user, 'id', None):
            return Response({"detail": "본인의 검사 결과만 조회할 수 있습니다."}, status=status.HTTP_404_NOT_FOUND)

        t = result.dbti_type
        
        # 하위 궁합 매칭 테이블 분석 루프 래핑
        comp_list = DbtiCompatibility.objects.filter(base_type=t)
        compatibilities_data = {}
        
        for comp in comp_list:
            compatibilities_data[comp.compatibility_type] = {
                "code": comp.target_type.type_code,
                "name": comp.target_type.type_name,
                "description": comp.compatibility_description
            }

        # Response 200 가이드 스크린샷 규격과 완전히 일치하도록 반환
        return Response({
            "id": result.id,
            "code": t.type_code,
            "name": t.type_name,
            "short_description": t.short_description,
            "description": t.description,
            "strengths": t.strengths,
            "recommended_keywords": t.recommended_keywords,
            "compatibilities": compatibilities_data,
            "character_image": t.character_image,
            "created_at": result.created_at.strftime("%Y-%m-%dT%H:%M:%S")
        }, status=status.HTTP_200_OK)


# 5-6. 내 최신 DBTI 결과 조회
class DbtiLatestResultView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        latest_result = DbtiTestResult.objects.filter(user=request.user).order_by('-created_at').first()
        if not latest_result:
            return Response({"detail": "아직 DBTI 검사 결과가 없습니다."}, status=status.HTTP_404_NOT_FOUND)
            
        return Response({
            "id": latest_result.id,
            "code": latest_result.dbti_type.type_code,
            "name": latest_result.dbti_type.type_name,
            "description": latest_result.dbti_type.description,
            "short_description": latest_result.dbti_type.short_description,
            "created_at": latest_result.created_at.strftime("%Y-%m-%dT%H:%M:%S")
        }, status=status.HTTP_200_OK)


# 5-7. 마이페이지 - 내 DBTI 검사 기록 전체 조회
class DbtiUserResultsListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        results = DbtiTestResult.objects.filter(user=request.user).select_related('dbti_type').order_by('-created_at')

        latest_result = results.first()
        latest_type = None
        latest_test_date = None
        if latest_result:
            latest_type = {
                "code": latest_result.dbti_type.type_code,
                "name": latest_result.dbti_type.type_name,
            }
            latest_test_date = latest_result.created_at.strftime("%Y-%m-%d")

        results_data = [
            {
                "id": r.id,
                "code": r.dbti_type.type_code,
                "name": r.dbti_type.type_name,
                "short_description": r.dbti_type.short_description,
                "created_at": r.created_at.strftime("%Y-%m-%dT%H:%M:%S"),
            }
            for r in results
        ]

        return Response({
            "total_count": results.count(),
            "latest_type": latest_type,
            "latest_test_date": latest_test_date,
            "results": results_data,
        }, status=status.HTTP_200_OK)