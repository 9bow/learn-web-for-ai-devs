# Web for AI Devs

AI 모델 개발자를 위한 Web/HTTP 완전 정복 학습 사이트입니다. 모델을 만드는 데 익숙하지만 서비스화, 프론트엔드, 백엔드, DB, 배포 구조가 낯선 개발자가 HTTP 기초부터 React + FastAPI + SQLite 풀스택 실습까지 이어서 학습할 수 있도록 구성했습니다.

## 대상

- `/predict` 엔드포인트는 만들어 봤지만 웹 서비스 전체 구조가 낯선 AI/ML 개발자
- nginx, CORS, 세션, JWT, SSE, WebSocket, SSR/CSR 같은 용어와 보안 경계를 실무 맥락에서 정리하려는 개발자
- Claude Code와 함께 작은 풀스택 프로토타입을 만들어 보려는 학습자

## 구성

- 10개 섹션
- 53개 학습 챕터 + 홈 문서 1개
- 각 섹션 마지막 챕터에서 풀 수 있는 퀴즈 10세트, 총 156문항
- Astro 7 + Starlight + React 기반
- [TERMS.md](TERMS.md)의 용어 기준과 공식 근거 링크

## 커리큘럼

1. 웹의 본질: HTTP와 클라이언트-서버
2. 서버 아키텍처: Web / WAS / DB
3. 고급 HTTP와 실시간 통신: WebSocket, SSE, Long Polling, gRPC
4. 확장성: 로드밸런서와 스케일링
5. 프론트엔드의 진화: HTML·CSS와 접근성에서 SPA로
6. React 생태계와 Next.js의 필요성
7. 백엔드 API: FastAPI, 인증, LLM API 연동, 파일 업로드, MCP 서버
8. 데이터 계층: SQLite와 ORM
9. 실습: Claude Code로 React + FastAPI + SQLite 앱 만들고 테스트하기
10. Best Practice: 보안, 성능, 관측성, 배포 플랫폼, 리뷰 체크리스트

## 로컬 개발

```bash
pnpm install
pnpm dev
pnpm build
pnpm preview
```

## 검증

변경 후에는 다음 명령으로 Starlight 콘텐츠, MDX, Astro 컴포넌트, React 컴포넌트, 정적 자산 경로를 확인합니다.

```bash
pnpm build
```

두 검증 스크립트는 본문의 코드 일부를 추출해 실행합니다. 실행할 예제와 변경 내역을 먼저 확인하고 별도 Python 가상 환경에 다음 패키지를 설치합니다. 검사는 임시 SQLite 파일과 가짜 스트리머를 사용하며 외부 모델을 호출하지 않습니다. React 훅 검사는 `pnpm install`로 설치한 esbuild를 사용합니다.

```bash
python -m pip install fastapi sqlalchemy httpx2 'PyJWT[crypto]>=2.16' 'pwdlib[argon2]' python-multipart pillow 'mcp>=2.4'
python scripts/validate-lesson-examples.py
node scripts/validate-stream-client.cjs
```

## 콘텐츠 품질 기준

- HTTP, 서버, 프론트엔드, DB 개념은 AI 서비스 배포 흐름과 연결해 설명합니다. HTTP와 인증 관련 설명은 현재 RFC와 공식 문서를 우선합니다.
- React, FastAPI, SQLite 실습은 작은 프로토타입을 완성하는 데 필요한 최소 구조로 유지합니다.
- 보안, 성능, 관측성 장은 CORS와 인증의 역할을 구분하고, AI 도구 호출·worker·telemetry의 운영 경계까지 확인할 수 있도록 작성합니다.

## 주요 경로

- 문서 본문: `src/content/docs/`
- 퀴즈 데이터: `public/data/quiz/`
- 공통 학습 컴포넌트: `src/components/learning/`
- 스타일: `src/styles/`
- 사이트 설정: `astro.config.mjs`
- 과정별 신규 용어: `TERMS.md`

## 배포 메모

`astro.config.mjs`의 `site`와 `base`는 GitHub Pages 배포 경로에 맞춰 설정되어 있습니다. 배포 대상 저장소나 계정이 바뀌면 해당 값을 먼저 확인하세요.

## 콘텐츠 검토 이력

2026년 10월 5일에 47개 챕터·홈·10개 퀴즈의 본문과 답을 대조했습니다. 누락된 퀴즈를 섹션 마지막 챕터에 연결했습니다. Next.js 16 캐싱·async params, Uvicorn worker, SSE 소비, SQLite WAL과 commit 시점, 로컬 Compose 파일 경로를 수정했습니다.

근거와 검증 범위는 [전체 검토 기록](docs/content-audit-2026-10-05.md)에 있습니다. 섹션 09의 실습은 외부 모델 API 없이 동작하는 단일 사용자 로컬 앱입니다.

2026년 12월 31일에 HTML·CSS와 접근성(05-06), LLM API 연동(07-06), 테스트와 CI(09-07) 챕터를 추가해 50개 챕터가 되었습니다. OWASP Top 10:2025, OWASP LLM Top 10 2026, SQLAlchemy 2.1, TypeScript 7, Next.js Server Functions 등 바뀐 내용을 공식 문서와 대조해 반영했습니다.

2027년 1월 3일에 파일 업로드와 멀티모달 입력(07-07), MCP 서버(07-08), 배포 플랫폼 고르기(10-05) 챕터를 추가해 53개 챕터가 되었습니다. INFO 로그가 출력되지 않던 structlog 예제(10-03)와 HTTP/2가 빠진 nginx 예제(02-05)를 고치고, PyJWT 2.16의 `jwt.Key`, 프롬프트 캐싱, 패스키, 보안 응답 헤더, Fetch Metadata 기반 CSRF 검사, WebRTC·WebTransport 선택 기준을 반영했습니다. 배포 플랫폼의 제한과 가격은 같은 날짜에 공식 문서에서 확인한 값입니다.

## 라이선스

이 저장소의 문서와 코드는 [MIT 라이선스](LICENSE)를 따릅니다. 인용하거나 링크한 외부 자료의 권리는 각 저작권자에게 있습니다.
