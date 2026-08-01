# 2차 구축 계획

1차 설계 승인 후 진행한다.

## 구축 범위

1. OpenClaw 작업 큐 네임스페이스 생성
2. 웹 요청 수신 API 스텁
3. 스케줄 카테고리 라우터
4. 기능봇별 작업 템플릿
5. 상태 업데이트 API
6. 산출물 다운로드 등록 규칙
7. 인스타봇 승인 대기 플로우
8. Gemini 비용 가드레일

## 테스트 시나리오

요구된 테스트:

```text
제품화 진행 - 기안 작성 8/15 일정 등록
```

기대 동작:

1. 비서봇이 일정 등록 이벤트 수신
2. 카테고리 `제품화 진행`, 하위 단계 `기안 작성`, 날짜 `2026-08-15` 파싱
3. 문서봇에 기안/소개서 초안 준비 작업 등록
4. 실적봇에 D-1 최신 수치 갱신 작업 예약
5. 브리핑봇 데이터 즉시 갱신
6. 웹 스케줄 상세에 준비 작업 3건 표시
7. 알림 예약 생성

예상 테스트 로그:

```json
{
  "event": "schedule_created",
  "schedule_id": "sch_20260815_001",
  "category": "prod",
  "subcategory": "기안 작성",
  "date": "2026-08-15",
  "routed_jobs": [
    {
      "bot": "document_bot",
      "action": "prepare_product_intro_draft",
      "due": "2026-08-12",
      "status": "queued"
    },
    {
      "bot": "performance_bot",
      "action": "refresh_latest_metrics",
      "due": "2026-08-14",
      "status": "queued"
    },
    {
      "bot": "briefing_bot",
      "action": "refresh_schedule_context",
      "due": "immediate",
      "status": "completed"
    }
  ]
}
```

## 인스타봇 승인 대기 확인 항목

- DM 발송 전 `waiting_user`
- 댓글 작성 전 `waiting_user`
- 팔로우 전 `waiting_user`
- 게시물 업로드 전 `waiting_user`
- 계약/비용 관련 메시지 발송 전 `waiting_user`
- 승인 이력 로그 저장

## 2차 완료 보고 항목

- 게이트웨이 설정 캡처 또는 설정 파일 요약
- 오케스트레이션 테스트 로그 1건
- 인스타봇 승인 대기 설정 확인
- Gemini 비용 가드레일 설정 확인
- 예상 월 사용량 추정치
