# 04. 웹 연동 계약

## 사용자 계정 스키마

```json
{
  "user_id": "u_4bm_chun",
  "name": "천인성",
  "employee_id": "4bm.chun",
  "team": "마케팅 1팀",
  "roles": ["bm", "approver"],
  "brands": ["자유시간", "홈런볼"],
  "notification_channels": {
    "email": "user@example.com",
    "messenger": "discord:user:1516059597671104536"
  }
}
```

모든 봇은 이 계정 설정을 기준으로 개인화한다. `team`과 `brands`가 없으면 브리핑, 실적, 경쟁사 대응 전략 품질이 떨어지므로 가입 시 필수 입력으로 둔다.

## 공통 요청 봉투

```json
{
  "request_id": "req_20260801_0001",
  "user": {
    "user_id": "u_4bm_chun",
    "team": "마케팅 1팀",
    "brands": ["자유시간", "홈런볼"]
  },
  "source": "web",
  "screen": "plan",
  "action": "create_planning_deck",
  "payload": {},
  "created_at": "2026-08-01T22:00:00+09:00"
}
```

## 공통 응답 봉투

```json
{
  "job_id": "job_20260801_0001",
  "request_id": "req_20260801_0001",
  "bot": "planning_bot",
  "status": "queued",
  "display_status": "대기",
  "estimated_minutes": 12,
  "message": "기획안 생성을 접수했습니다.",
  "download_files": [],
  "created_at": "2026-08-01T22:00:00+09:00"
}
```

## 상태 규약

| 내부 상태 | 웹 표기 | 설명 |
|---|---|---|
| queued | 대기 | 작업 큐 등록 완료 |
| running | 작업 중 | 예상 소요 시간과 진행률 표시 |
| verifying | 검수 중 | 교차검증 진행 |
| completed | 완료 | 다운로드 등록 |
| waiting_user | 담당자 확인 필요 | 승인/추가 파일/확인이 필요 |
| failed_retryable | 재시도 중 | 자동 재시도 가능 |
| failed_final | 실패 | 사용자에게 오류와 다음 조치 안내 |

## 트렌드 아카이브 파일명

웹 노출은 PDF만 한다.

```text
자가비서_{유형}트렌드_{날짜}.pdf
```

예시:

- `자가비서_일일트렌드_26.08.01.pdf`
- `자가비서_주간트렌드_2026-W31.pdf`
- `자가비서_월간트렌드_2026-08.pdf`

내부에는 PDF 외 원본 데이터, QA 로그, PPT, CSV를 보관할 수 있으나 웹 아카이브 다운로드는 PDF만 노출한다.

## 화면별 매핑

| 화면 | 담당 봇 | 주요 액션 |
|---|---|---|
| 스케줄 | 비서봇 | 일정 등록/수정/삭제, 기능봇 배분 |
| 데일리 브리핑 | 브리핑봇 | 오늘 일정+준비 현황+브랜드 요약 |
| 위클리 브리핑 | 브리핑봇 | 이번 주 일정+준비 현황+다음 주 예고 |
| AI 트렌드 분석 | 트렌드봇 | 수동 트렌드 분석 실행 |
| 트렌드 아카이브 | 트렌드봇 | PDF 조회/다운로드 |
| 경쟁사 모니터링 | 경쟁모니터링봇 | 관심도 지수, 링크 목록, 대응 전략 |
| 신제품 기획 | 기획봇 | 기획안 PPT/PDF 생성 |
| AI 문서 생성 | 문서봇 | 소개서/계획서/제안서 생성 |
| BW 검토 | BW검토봇 | OCR 대조, PASS/FAIL, 수정 요청 |
| AI 실적 분석 | 실적봇 | Nielsen/IFRS 조회 분석 |
| 가격 모니터링 | 가격모니터링봇 | 가격 변동 감지, 대응 가이드 |
| 인플루언서 매칭 | 인스타봇 | 추천, DM/메일 초안, CRM, 자가비서 인스타그램 계정 운영 |
