# Web for AI Devs 콘텐츠 전수 감사 — 2026-10-05

> 이 문서는 2026년 10월 5일 원고의 검토 기록입니다. 당시의 기능, 장과 문항 수, 검증 결과 및 배포 상태는 이후에 변경되었을 수 있습니다. 현재 구성은 [README](../README.md)와 [학습 자료](../src/content/docs/)를 참고하세요.
>
> 현재 예제 검증에는 [README의 실행 절차](../README.md#검증)를 따르세요. 아래 명령과 패키지 목록은 10월 당시의 환경을 기록한 것입니다.

## 범위와 판단 기준

47개 챕터, 홈, README의 10개 섹션 목차, 용어 문서, 10개 JSON 퀴즈의 118개 질문·선택지·정답·해설을 읽고 대조했다. 기존 교육 흐름은 유지하고 확인된 오류·실행 계약·근거 없는 수치·본문과 퀴즈의 불일치를 수정했다. 변경 없는 개념 설명은 유지했다. 단순 조회 성공을 사실 검증으로 대체하지 않고 변경 주제의 공식 문서 계약과 코드 흐름을 확인했다.

현재 문서 기준: Next.js 16의 비동기 요청 API, Cache Components를 켜지 않은 기존 cache 예제, SQLAlchemy 2.x, Pydantic v2, 현재 FastAPI dependency scope 및 PyJWT/pwdlib 예제. 버전 없는 latest URL은 계속 바뀔 수 있으므로 아래 확인일 이후에는 다시 확인해야 한다.

## 챕터별 결과

아래 ‘수정’은 실제 본문/예제/연결 수정이 있는 챕터다. 각 행의 기존 기본 개념과 전체 목차 순서는 유지했다. 출처는 해당 변경의 대표 근거이며 각 문서 frontmatter에 함께 검토한 공식 자료를 기록했다.

| 정확한 상대 경로 | 제목 | 결과와 이유 | 대표 공식 근거 | 확인일 |
|---|---|---|---|---|
| `src/content/docs/01-http-foundations/01-01-why-web-for-ai.mdx` | HuggingFace Inference Endpoints Documentation | 수정: 추론 서버도 사용자 상태를 가질 수 있음을 명시하고 실행 불가능한 torch.load 예제를 결정적 분류 함수로 교체 | [공식 문서](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview) | 2026-10-05 |
| `src/content/docs/01-http-foundations/01-02-http-protocol.mdx` | MDN Web Docs: HTTP Messages | 수정: HTTP/1.1 표현과 HTTP/2·3 프레임 구분, UTF-8 Content-Length, 멱등 효과·응답 구분, 422 명칭 교정 | [공식 문서](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) | 2026-10-05 |
| `src/content/docs/01-http-foundations/01-03-url-headers-cors.mdx` | MDN Web Docs: What is a URL? | 수정: POST 헤더 예제·쿠키 전송 조건·HttpOnly 한계·자격 증명 CORS 조건 교정 | [공식 문서](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers) | 2026-10-05 |
| `src/content/docs/01-http-foundations/01-04-https-tls-http2-3.mdx` | MDN Web Docs: Transport Layer Security (TLS) | 수정: TLS 메시지 순서와 HTTP 버전 설명, JSON 인코딩 SSE, 부정확한 비유 제거 및 마지막 퀴즈 연결 | [공식 문서](https://datatracker.ietf.org/doc/html/rfc9000) | 2026-10-05 |
| `src/content/docs/02-server-architecture/02-01-three-tier-origins.mdx` | MDN Web Docs: Server-side web frameworks | 수정: CGI 실행 방식과 모놀리스 배포 구조를 구분하고 DB 병목 독립성 단정 제거 | [공식 문서](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier) | 2026-10-05 |
| `src/content/docs/02-server-architecture/02-02-web-server-vs-was.mdx` | nginx Documentation: Beginner's Guide | 수정: deprecated Uvicorn worker 대신 uvicorn_worker 안내, worker 수 결정·Triton HTTP 설명 교정 | [공식 문서](https://fastapi.tiangolo.com/deployment/server-workers/) | 2026-10-05 |
| `src/content/docs/02-server-architecture/02-03-database-tier.mdx` | SQLAlchemy — Engine Configuration | 수정: 풀의 지연 생성·프로세스별 연결 예산·동기 DB 실행 위치·자격 증명 보호 범위 교정 | [공식 문서](https://docs.sqlalchemy.org/en/20/dialects/sqlite.html) | 2026-10-05 |
| `src/content/docs/02-server-architecture/02-04-static-vs-dynamic.mdx` | nginx — Beginner's Guide | 수정: no-cache 재검증과 no-store 저장 금지 구분 | [공식 문서](https://developer.mozilla.org/en-US/docs/Learn/Server-side/First_steps/Client-Server_overview) | 2026-10-05 |
| `src/content/docs/02-server-architecture/02-05-nginx-practical-config.mdx` | nginx — Full Example Configuration | 수정: 현재 Uvicorn/Certbot 근거, gzip 고정 비율·인증서 기간 단정 제거, keepalive 범위 및 퀴즈 연결 | [공식 문서](https://nginx.org/en/docs/http/ngx_http_gzip_module.html) | 2026-10-05 |
| `src/content/docs/03-advanced-http-realtime/03-01-websocket-basics.mdx` | WebSocket: 양방향 통신의 기본 | 수정: nginx 버전별 Upgrade 설정과 Origin 검증·마스킹의 보안 한계 명시 | [공식 문서](https://nginx.org/en/docs/http/websocket.html) | 2026-10-05 |
| `src/content/docs/03-advanced-http-realtime/03-02-server-sent-events.mdx` | Server-Sent Events: 단방향 스트리밍 | 수정: EventSource GET 서버 예제, 재연결 초기값·서버 이벤트 보관과 재전송 조건 교정 | [공식 문서](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_buffering) | 2026-10-05 |
| `src/content/docs/03-advanced-http-realtime/03-03-polling-vs-ws-vs-sse.mdx` | Long Polling vs WebSocket vs SSE 비교와 선택 기준 | 수정: 근거 없는 프로토콜별 지연 순위 제거하고 방향·빈도·인프라 조건으로 비교 | [공식 문서](https://html.spec.whatwg.org/multipage/server-sent-events.html) | 2026-10-05 |
| `src/content/docs/03-advanced-http-realtime/03-04-grpc-http2.mdx` | gRPC와 HTTP/2: 내부 서비스 간 통신 | 수정: vLLM OpenAI 호환 HTTP와 Triton HTTP/gRPC 구분, 성능 단정 완화 | [공식 문서](https://protobuf.dev/programming-guides/proto3/) | 2026-10-05 |
| `src/content/docs/03-advanced-http-realtime/03-05-llm-streaming-patterns.mdx` | AI 스트리밍 응답 구현 패턴 | 수정: AsyncTextIteratorStreamer로 이벤트 루프 차단 수정, 현재 요청·취소 검사와 error 처리·reader 취소 추가, 파서 범위·생성 스레드 취소 한계 및 퀴즈 연결 | [공식 문서](https://huggingface.co/docs/transformers/internal/generation_utils) | 2026-10-05 |
| `src/content/docs/04-scaling-and-lb/04-01-vertical-vs-horizontal.mdx` | 수직 확장 vs 수평 확장 | 수정: 405B FP16 가중치 810 GB 계산과 8×80 GB 비교 교정, 가격·처리량·무한 확장 단정 제거 | [공식 문서](https://docs.vllm.ai/en/latest/serving/openai_compatible_server/) | 2026-10-05 |
| `src/content/docs/04-scaling-and-lb/04-02-l4-l7-load-balancer.mdx` | L4/L7 로드밸런서 동작 원리 | 수정: NLB TLS listener 지원과 L4/L7 성능의 조건 구분 | [공식 문서](https://www.haproxy.org/) | 2026-10-05 |
| `src/content/docs/04-scaling-and-lb/04-03-stateless-design.mdx` | Redis — Sessions with Redis | 수정: 공유 대화 이력에 사용자·응답 모두 저장, 소유자·동시 갱신 조건, Redis 지연 수치 제거 | [공식 문서](https://12factor.net/processes) | 2026-10-05 |
| `src/content/docs/04-scaling-and-lb/04-04-ai-inference-topology.mdx` | AWS — Auto Scaling for EC2 | 수정: DNS/CDN 배치 관계·timeout/큐/SLO 조건 교정 및 마지막 퀴즈 연결 | [공식 문서](https://docs.celeryq.dev/en/stable/getting-started/introduction.html) | 2026-10-05 |
| `src/content/docs/05-frontend-evolution/05-01-mpa-origins.mdx` | MDN - 웹의 역사 | 수정: Gradio와 MPA 구분, MPA의 부분 갱신 가능성 및 Django 현재 문서 연결 | [공식 문서](https://docs.djangoproject.com/en/stable/topics/templates/) | 2026-10-05 |
| `src/content/docs/05-frontend-evolution/05-02-javascript-typescript.mdx` | JavaScript와 TypeScript: 왜 TS가 표준이 되었나 | 수정: 근거 없는 설문 비율 제거, TypeScript 런타임·Vite 변환과 타입 검사·타입 단언 구분 | [공식 문서](https://www.typescriptlang.org/docs/handbook/typescript-from-scratch.html) | 2026-10-05 |
| `src/content/docs/05-frontend-evolution/05-03-ajax-fetch-async.mdx` | AJAX, Fetch API, 그리고 비동기 통신 | 수정: fetch HTTP 오류 검사와 JSON 런타임 검증 한계 명시 | [공식 문서](https://developer.mozilla.org/ko/docs/Web/HTTP/CORS) | 2026-10-05 |
| `src/content/docs/05-frontend-evolution/05-04-spa-birth.mdx` | SPA(Single Page Application)의 탄생과 원리 | 수정: 현재 React Router 문서와 History/hash routing 구분 | [공식 문서](https://reactrouter.com/start/declarative/installation) | 2026-10-05 |
| `src/content/docs/05-frontend-evolution/05-05-csr-ssr-ssg.mdx` | CSR vs SSR vs SSG: 렌더링 전략 비교 | 수정: CSR 초기 공백과 FOUC 구분, Next.js 16 async params·JSON fetch/ISR 예제 교정, Cache Components 설정 범위와 퀴즈 연결 | [공식 문서](https://nextjs.org/docs/app/guides/upgrading/version-16) | 2026-10-05 |
| `src/content/docs/06-react-and-nextjs/06-01-react-core.mdx` | React의 핵심: 선언적 UI와 렌더링 | 수정: 현재 JSX 변환과 key의 identity 보존 설명 교정 | [공식 문서](https://react.dev/learn/render-and-commit) | 2026-10-05 |
| `src/content/docs/06-react-and-nextjs/06-02-components-state-hooks.mdx` | React 공식 문서 - useState | 수정: effect cleanup으로 오래된 응답 방지, StrictMode 검사 구분, localStorage lazy 초기화로 초기 빈 값 덮어쓰기 방지 | [공식 문서](https://react.dev/reference/react/useEffect) | 2026-10-05 |
| `src/content/docs/06-react-and-nextjs/06-03-why-frontend-server.mdx` | Next.js 공식 문서 - Rendering | 수정: LCP 방향 오류·Gradio 분류·검색 크롤러 JavaScript 조건·정적 export 구분 | [공식 문서](https://web.dev/rendering-on-the-web/) | 2026-10-05 |
| `src/content/docs/06-react-and-nextjs/06-04-nextjs-role.mdx` | Next.js의 역할: 라우팅, SSR/SSG/ISR, Server Components | 수정: Next.js 16 async params·명시적 fetch cache·서버/클라이언트 경계·비밀 props 주의·loading.tsx 추가 | [공식 문서](https://nextjs.org/docs/app/api-reference/file-conventions/loading) | 2026-10-05 |
| `src/content/docs/06-react-and-nextjs/06-05-decision-framework.mdx` | 언제 SPA, 언제 Next.js? 의사결정 프레임 | 수정: 정적 export의 Node.js 필요 조건과 Next.js 선택 기준·SEO 보장 단정 교정 및 퀴즈 연결 | [공식 문서](https://nextjs.org/docs/app/building-your-application/rendering/composition-patterns) | 2026-10-05 |
| `src/content/docs/07-fastapi-backend/07-01-rest-design.mdx` | RFC 9110: HTTP Semantics | 수정: REST 멱등성 효과·양수 limit·동기 DB route·422 Content 교정 | [공식 문서](https://spec.openapis.org/oas/v3.1.1.html) | 2026-10-05 |
| `src/content/docs/07-fastapi-backend/07-02-fastapi-overview.mdx` | FastAPI 개요: ASGI, Pydantic, 자동 문서화 | 수정: Pydantic default_factory·검증 메시지·모델/필드 validator 범위·worker별 lifespan·입장 제한 설명 | [공식 문서](https://asgi.readthedocs.io/en/latest/) | 2026-10-05 |
| `src/content/docs/07-fastapi-backend/07-03-fastapi-for-ai.mdx` | FastAPI — Bigger Applications | 수정: 동기 추론 실행 위치·공백 입력 검사·HTTPException 누락·안전한 오류, 잘못된 greedy 토큰 예제를 결정적 SSE로 교체 | [공식 문서](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse) | 2026-10-05 |
| `src/content/docs/07-fastapi-backend/07-04-fastapi-nginx-prod.mdx` | FastAPI — Server Workers | 수정: 현재 Uvicorn 배포 근거 URL과 nginx 운영 설정 검토 | [공식 문서](https://nginx.org/en/docs/http/load_balancing.html) | 2026-10-05 |
| `src/content/docs/07-fastapi-backend/07-05-auth-jwt-oauth.mdx` | 인증/인가: 세션, JWT, OAuth, API Key | 수정: PyJWT/pwdlib Argon2id·timezone-aware 만료·필수 exp/sub/iss/aud 검증·누락 import·금지된 password grant 한계 및 퀴즈 연결 | [공식 문서](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | 2026-10-05 |
| `src/content/docs/08-sqlite-and-orm/08-01-sqlite-use-cases.mdx` | SQLite: 임베디드 DB의 쓰임새 | 수정: SQLite 잠금·WAL 단일 writer와 checkpoint·WAL-reset 수정 버전, 고정 용량 한계 단정 제거 | [공식 문서](https://www.sqlite.org/wal.html) | 2026-10-05 |
| `src/content/docs/08-sqlite-and-orm/08-02-sqlalchemy-basics.mdx` | SQLAlchemy 공식 문서 - ORM Quick Start | 수정: commit을 응답 전 route에서 수행, Pydantic v2 설정·Session 공유 금지·dependency cleanup 구분 | [공식 문서](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/) | 2026-10-05 |
| `src/content/docs/08-sqlite-and-orm/08-03-migrations-transactions.mdx` | Alembic 공식 문서 | 수정: 트랜잭션 격리·자동 commit 오해 제거, migration 검토와 backup/downgrade의 데이터 복구 한계 | [공식 문서](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/) | 2026-10-05 |
| `src/content/docs/08-sqlite-and-orm/08-04-sqlite-to-postgres.mdx` | PostgreSQL 공식 문서 | 수정: FTS/벡터 확장과 DB 크기 단정 교정, QueuePool 현재 계약, PostgreSQL 이전 검증 항목 및 퀴즈 연결 | [공식 문서](https://docs.sqlalchemy.org/en/20/dialects/sqlite.html) | 2026-10-05 |
| `src/content/docs/09-hands-on-fullstack/09-01-app-overview.mdx` | 앱 개요: AI 요약 Todo | 수정: 규칙 기반 로컬 앱의 실제 범위·인증 미구현·toggle 재시도 한계 명시 | [공식 문서](https://react.dev/learn) | 2026-10-05 |
| `src/content/docs/09-hands-on-fullstack/09-02-scaffolding.mdx` | 프로젝트 스캐폴딩과 개발 환경 | 수정: 현재 Vite Node 요구·명령과 의존성 기록 절차·SQLite wal/shm 제외·VITE 환경변수 비밀 보호 범위 | [공식 문서](https://fastapi.tiangolo.com/#installation) | 2026-10-05 |
| `src/content/docs/09-hands-on-fullstack/09-03-backend-build.mdx` | 백엔드 개발: FastAPI 엔드포인트와 SQLite 연결 | 수정: DATABASE_URL 실제 환경변수 반영, SQLAlchemy select/100개 limit, 동기 Session 실행과 여섯 파일 연결 검증 | [공식 문서](https://docs.pydantic.dev/latest/concepts/models/) | 2026-10-05 |
| `src/content/docs/09-hands-on-fullstack/09-04-frontend-build.mdx` | 프론트엔드 개발: React 컴포넌트와 API 연동 | 수정: 현대 TypeScript type-only imports, 서버 응답 후 UI 반영과 낙관적 업데이트 구분 | [공식 문서](https://www.typescriptlang.org/docs/handbook/2/types-from-types.html) | 2026-10-05 |
| `src/content/docs/09-hands-on-fullstack/09-05-claude-code-tips.mdx` | Claude Code 활용 팁 | 수정: 현재 Claude Code 공식 근거와 변경 범위·검증 절차 검토 | [공식 문서](https://code.claude.com/docs/en/best-practices) | 2026-10-05 |
| `src/content/docs/09-hands-on-fullstack/09-06-nginx-integration.mdx` | nginx로 통합 배포 | 수정: nginx conf.d 잘못된 전체 설정 경로, Docker build context·app.main 진입점·data 경로·Compose v2·로컬 포트 및 퀴즈 연결 | [공식 문서](https://docs.docker.com/compose/) | 2026-10-05 |
| `src/content/docs/10-best-practices/10-01-security.mdx` | 보안 | 수정: SQL 바인딩·Argon2id·CSRF 보조 정책·SSRF·CORS 보안 범위 교정 | [공식 문서](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) | 2026-10-05 |
| `src/content/docs/10-best-practices/10-02-performance.mdx` | 성능 | 수정: 동기 I/O와 CPU/GPU 실행 조건·Any 타입·배치 구현 범위·SLO 예시/표준 구분 | [공식 문서](https://docs.sqlalchemy.org/en/20/orm/queryguide/index.html) | 2026-10-05 |
| `src/content/docs/10-best-practices/10-03-observability.mdx` | 관측성 | 수정: 원문/사용자 자료 로그 제거, 라우트 패턴 metric label·Request/app 누락 수정, Jaeger 2.x config와 OTel 버전·TLS 조건 | [공식 문서](https://opentelemetry.io/docs/specs/semconv/) | 2026-10-05 |
| `src/content/docs/10-best-practices/10-04-review-checklist.mdx` | 코드 리뷰 체크리스트 | 수정: downgrade와 데이터 복원·원문 비수집·배치 선택 조건·pip-audit·리뷰 고정 크기 단정 교정 및 퀴즈 연결 | [공식 문서](https://owasp.org/www-project-secure-coding-practices-quick-reference-guide/) | 2026-10-05 |

## 홈·목차·용어·퀴즈

- `src/content/docs/index.mdx`: 실제 챕터의 estimated_minutes 합으로 섹션 시간을 맞추고 이번 개정의 버전·검증 범위를 알렸다.
- `README.md`: 기존 47개 챕터/10개 섹션 구조를 유지하고 개정 및 감사 보고서 링크를 추가했다. 새로운 과정이나 배포를 만들지 않았다.
- `TERMS.md`: 요청한 PoC 주소의 404와 canonical terms.kr 이동을 구분했다. 실제 23개 데이터 파일 263개 용어의 영어·한국어·동의어를 대조했다. 이미 있는 LLM·tool calling은 신규 표에서 제거하고 이 과정에 필요한 Cache Components·request scope·checkpoint starvation·SSRF를 추가했다. 용어 표의 권장 한국어는 과정 제안이며 공식 용어집에 이미 등재되었다는 뜻이 아니다.
- `astro.config.mjs`: 상위 작업에서 추가한 `markdown.gfm: true`를 보존했다. Astro 6의 본문 pipe table 렌더링 검증은 상위 에이전트의 화면 검토 범위다.
- 모든 섹션 마지막 챕터에 해당 디렉터리 이름의 `<Quiz section="..." client:load />`를 연결했다. 기존에는 10개 퀴즈가 모두 미탑재였다. Quiz 컴포넌트의 BASE_URL 정규화는 이미 적절하여 변경하지 않았다.

| 퀴즈 파일 | 문항 수 | 교정 근거 |
|---|---:|---|
| `public/data/quiz/01-http-foundations.json` | 12 | 멱등성 효과/응답, HttpOnly 범위, HTTP/2 TCP HOL, JWT 철회 조건 |
| `public/data/quiz/02-server-architecture.json` | 12 | 정적/동적 정의, 본문에 없는 API Gateway 대신 프로세스별 DB 연결 예산, gzip 조건 |
| `public/data/quiz/03-advanced-http-realtime.json` | 14 | SSE 필드/재연결/재전송, HTTP/2 HOL, protobuf 성능 조건, 양방향 음성 시나리오 |
| `public/data/quiz/04-scaling-and-lb.json` | 10 | stateless 공유 저장소, AI 지표, 405B 메모리 및 확장 전 조건 |
| `public/data/quiz/05-frontend-evolution.json` | 12 | Vite 변환/타입 검사, 본문에 없는 Web Components 대신 타입 단언 |
| `public/data/quiz/06-react-and-nextjs.json` | 12 | StrictMode 검사, async params, 본문에 없는 Image/Query 대신 정적 export/effect cleanup |
| `public/data/quiz/07-fastapi-backend.json` | 14 | 422 명칭, model_validator와 field_validator 관계 |
| `public/data/quiz/08-sqlite-and-orm.json` | 10 | N+1 선형 증가, WAL 한계, DB 이전 검증, yield와 commit 분리 |
| `public/data/quiz/09-hands-on-fullstack.json` | 10 | 실제 done 필드·규칙 기반 lifespan·서버 응답 후 UI, 이미지 크기 단정 제거 |
| `public/data/quiz/10-best-practices.json` | 12 | 자격 증명 CORS 실제 응답, 비밀번호 전용 해시, worker 범위, 드리프트 판단과 상수 목적 |

## 실행 검증과 재현

- `pnpm build`: Astro 6에서 49개 HTML 페이지와 Pagefind·sitemap 생성 완료. 섹션 10개/118개 질문의 JSON 형식·고유 ID·정답 인덱스·섹션 마지막 챕터 mount 정렬 검증 통과.
- `git diff --check`: 통과.
- `scripts/validate-lesson-examples.py`: 본문 09-03의 여섯 Python 파일을 그대로 임시 디렉터리에 추출하여 FastAPI TestClient로 실행했다. 환경변수 DB 경로, lifespan 테이블 생성, CRUD 영속성, 201/422/404/빈 204, 규칙 기반 한글 요약을 확인했다. 이전 코드의 고정 DB 경로가 배포 환경변수와 불일치하는 문제를 재현했다.
- 같은 fixture에서 SQLite WAL reader snapshot과 동시 writer commit, 두 writer의 lock 오류, 파라미터 바인딩의 SQL 주입 문자열 보존을 확인했다. 이 실행 환경의 SQLite는 3.54.0이다.
- 03-05의 실제 generator 함수만 추출하고 모델·토크나이저·streamer 경계를 결정적 fixture로 대체했다. 수정된 async iterator 소비 중 heartbeat가 15회 진행했다. 원래 동기 큐 iterator를 이벤트 루프에서 읽으면 heartbeat가 0회로 차단되는 결함을 재현했다. JSON의 한글·줄바꿈 인코딩과 DONE 종료도 확인했다.
- 같은 fixture에서 07-05 실제 auth.py를 실행했다. Argon2id 해시·정상 토큰을 확인하고 잘못된 issuer/audience, 만료, null subject, exp 누락을 모두 401로 거부했다.
- `scripts/validate-stream-client.cjs`: 본문 React hook을 esbuild로 변환하고 state/ref/fetch 경계만 대체했다. 한 바이트씩 나뉜 UTF-8/이벤트, DONE reader 취소, server error 시 undefined 미삽입, 늦게 끝난 이전 취소 스트림의 현재 UI 미덮어쓰기를 확인했다.

재실행 예시:

```bash
python -m venv /private/tmp/web-validation-venv
/private/tmp/web-validation-venv/bin/pip install --no-cache-dir fastapi sqlalchemy httpx PyJWT 'pwdlib[argon2]'
/private/tmp/web-validation-venv/bin/python scripts/validate-lesson-examples.py
node scripts/validate-stream-client.cjs
pnpm build
git diff --check
```

fixture는 본문의 코드만 실행하고 유료 모델 API나 upstream 실행 스크립트를 호출하지 않는다. Python dependency 버전은 실행할 때 기록해야 한다. 이번 확인 환경은 별도 임시 venv이며 원격 패키지 설치를 포함했다. 실행 버전은 FastAPI 0.142.2, Starlette 1.7.0, SQLAlchemy 2.1.3, Pydantic 2.13.5, httpx 0.28.1, PyJWT 2.15.1, pwdlib 0.3.1이었다. Starlette의 httpx TestClient 호환 경고는 있었으나 모든 assertion은 통과했다.

## 출처 확인과 한계

기존 및 추가 공식 자료를 개별 요청으로 확인했다. 기존 AWS/NVIDIA 블로그의 404, 이전 React Router 경로, Uvicorn 옛 도메인 실패, Certbot instruction의 406은 현재 공식 문서로 대체했다. 마지막 frontmatter 참조 URL 전부가 공식 출처에서 성공적으로 조회되었음을 확인했다. 변경 근거는 WHATWG/RFC·MDN·프레임워크 및 DB 공식 문서·OWASP·OpenTelemetry 문서다. MDN 예제는 웹 표준 설명이며 성능 벤치마크 근거로 사용하지 않았다.

GPU 추론·Hugging Face 모델 다운로드·실제 제공자 SSE·원격 인증 제공자·Docker/nginx 실행·TLS 발급·PostgreSQL 데이터 이전·Jaeger 전체 스택은 실행하지 않았다. 모델 스트리밍 fixture는 이벤트 루프와 SSE 계약을 검증하며 실제 모델의 thread 안전성·생성 취소·GPU admission control을 보장하지 않는다. fetch 파서는 과정 서버의 LF/token JSON 전용이며 범용 SSE parser가 아니다. Todo 앱은 로컬 학습용으로 인증·사용자 소유권을 구현하지 않았다. 관측성 Compose에는 별도 Jaeger config가 필요한 구성 예시임을 본문에 명시했다. 최종 브라우저 화면·링크·hydration은 상위 에이전트가 별도로 확인한다. 배포·commit·push는 수행하지 않았다.

## 총괄 렌더링 검증

최종 빌드의 HTML 49개와 내부 링크 3,873개를 검사했다. 누락된 경로·앵커, Markdown 표의 텍스트 출력, KaTeX 오류가 없었다. 모든 47개 장의 경로가 이 감사 문서에 기록돼 있다. Astro 6의 MDX 표 처리에 필요한 `markdown.gfm: true`를 명시했다. 이 호환 설정은 현재 버전에서 동작하며 향후 Astro 주요 버전 업그레이드 때 재검토한다.

실제 브라우저에서 스트리밍 장의 표와 14문항 퀴즈를 확인했다. StreamingResponse 문항의 선택·정답 확인 뒤 해설이 표시되고 해당 선택지가 비활성화됐다. HTTP/1.1 연결 재사용과 파이프라이닝을 혼동한 문항도 교정했다.

GitHub topics에는 기존 항목을 보존하면서 `server-sent-events`, `sqlite`를 추가하고 원격 조회로 반영을 확인했다. 본문 변경은 로컬 작업 트리에 있다.
