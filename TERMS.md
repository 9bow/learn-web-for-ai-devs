# 용어

[terms.kr](https://terms.kr)의 2026-12-26 표기에 따라 large language model은 대규모 언어 모델, tool calling은 도구 호출로 쓴다. context에는 문맥과 동의어인 컨텍스트를 쓴다. 아래는 사전에 없는 웹 개발 용어를 공식 문서와 대조해 정리한 것이다.

| 영어 | 권장 한국어 | 이 과정에서의 뜻 | 공식 근거 |
|---|---|---|---|
| Server-Sent Events (SSE) | 서버 전송 이벤트 | `text/event-stream` 응답으로 서버에서 브라우저로 이벤트를 지속 전송하는 HTML 표준 방식. | [WHATWG HTML](https://html.spec.whatwg.org/multipage/server-sent-events.html) |
| backpressure | 배압 | 소비자·네트워크가 생산 속도를 따라가지 못할 때 큐와 메모리 증가를 제어하는 흐름 제어 문제. | [WHATWG Streams](https://streams.spec.whatwg.org/) |
| idempotency key | 멱등성 키 | 재시도한 생성 요청이 중복 실행되지 않도록 클라이언트와 서버가 같은 작업을 식별하는 키. HTTP의 멱등성 자체를 대체하지 않는다. | [RFC 9110](https://datatracker.ietf.org/doc/html/rfc9110) |
| OpenID Connect (OIDC) | OpenID Connect(오픈아이디 커넥트) | OAuth 2.0 위에서 사용자 인증 정보를 전달하는 identity layer. OAuth 자체의 권한 위임과 구분한다. | [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) |
| Proof Key for Code Exchange (PKCE) | 코드 교환 증명 키(PKCE) | OAuth authorization code 흐름에서 코드 탈취·주입 위험을 줄이는 검증 값 쌍. | [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636) |
| prompt injection | 프롬프트 인젝션 | 신뢰할 수 없는 입력이 모델 지시를 덮어쓰거나 도구·데이터에 부당하게 접근하도록 유도하는 공격. | [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/) |
| Content Security Policy (CSP) | 콘텐츠 보안 정책(CSP) | 브라우저가 허용할 스크립트·리소스 출처를 제한하는 보안 정책. 출력 인코딩·sanitization을 대체하지 않는다. | [CSP Level 3](https://www.w3.org/TR/CSP3/) |
| Trusted Types | 신뢰된 타입(Trusted Types) | 위험한 DOM 삽입 지점에 전달되는 값을 제한해 DOM XSS 방어층을 제공하는 웹 플랫폼 기능. | [W3C Trusted Types](https://www.w3.org/TR/trusted-types/) |
| OpenTelemetry | 오픈텔레메트리(OpenTelemetry) | 로그·메트릭·트레이스 telemetry를 공통 방식으로 수집하는 관측성 프레임워크. | [OpenTelemetry documentation](https://opentelemetry.io/docs/) |
| semantic conventions | 시맨틱 컨벤션(semantic conventions) | telemetry의 span·metric·log 이름과 attribute를 서비스 간에 일관되게 쓰기 위한 규약. | [OpenTelemetry semantic conventions](https://opentelemetry.io/docs/specs/semconv/) |
| distributed tracing | 분산 추적 | 하나의 요청이 여러 서비스·DB·모델 호출을 거치는 경로와 지연을 연결해 보는 관측 방식. | [OpenTelemetry trace conventions](https://opentelemetry.io/docs/specs/semconv/general/trace/) |
| Last-Event-ID | 마지막 이벤트 ID | 브라우저가 SSE에 다시 연결할 때 마지막으로 받은 이벤트의 식별자를 알리는 요청 헤더. | [HTML 표준](https://html.spec.whatwg.org/multipage/server-sent-events.html#the-last-event-id-header) |
| Partial Prerendering | 부분 사전 렌더링 | 페이지에서 미리 렌더링할 수 있는 부분을 준비해 두고 요청이 필요한 부분을 나중에 채우는 방식. | [Next.js 캐시](https://nextjs.org/docs/app/getting-started/caching) |
| Partial Prefetching | 부분 미리 가져오기 | 사용자가 링크를 열기 전에 다음 화면의 일부를 먼저 내려받는 방식. | [Next.js 캐시](https://nextjs.org/docs/app/getting-started/caching) |
| Cache Components | 캐시 컴포넌트 | Next.js 16에서 use cache와 cacheLife 등으로 캐시 경계를 명시하는 모델. | [Next.js caching](https://nextjs.org/docs/app/getting-started/caching) |
| request scope | 요청 범위 | FastAPI yield dependency를 응답 전송 뒤까지 유지하는 기본 수명 범위. function scope와 구분한다. | [FastAPI yield dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/) |
| checkpoint starvation | 체크포인트 지연 | 장기 reader가 WAL checkpoint 완료를 늦춰 WAL이 커지는 상태. | [SQLite WAL](https://www.sqlite.org/wal.html) |
| Server-Side Request Forgery (SSRF) | 서버 측 요청 위조 | 사용자나 모델이 제안한 URL로 서버가 허용되지 않은 목적지에 접근하는 공격. | [OWASP SSRF](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) |
| API Gateway | API 게이트웨이 | 여러 서비스로 향하는 요청을 한곳에서 받아 경로에 따라 전달하고 인증 등 공통 정책을 적용하는 진입점. | [Microsoft Azure](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/gateway) |
| Read Replica | 읽기 복제본 | 원본 DB의 내용을 복제해 조회 부하를 분산하는 사본. | [Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html) |
| Sharding | 샤딩 | 키를 기준으로 데이터를 나눠 여러 저장소에 분산하는 방법. | [Microsoft Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding) |
| Web Components | 웹 컴포넌트 | 재사용할 HTML 요소를 정의하고 내부 구조와 스타일을 분리할 수 있는 브라우저 표준 기술 모음. | [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_components) |
| React Context | React 컨텍스트 | 중간 컴포넌트에 일일이 props를 전달하지 않고 하위 컴포넌트가 값을 읽도록 하는 React 기능. | [React](https://react.dev/reference/react/useContext) |
| TanStack Query | TanStack Query(React Query) | 서버에서 읽은 데이터를 캐시하고 다시 조회하는 과정을 관리하는 라이브러리. | [TanStack Query](https://tanstack.com/query/latest/docs/framework/react/overview) |
| JSON Web Token (JWT) | JSON 웹 토큰 | 사용자 식별자나 만료 시각 등 정보를 전달하는 표준 형식. 이 과정의 서명된 토큰은 내용을 숨기지 않으므로 민감한 값을 담지 않는다. | [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html) |
| Histogram | 히스토그램 | 응답 시간처럼 관측값이 어느 구간에 얼마나 모이는지 나타내는 지표. Prometheus에서는 구간별 집계로 백분위수를 추정할 수 있다. | [Prometheus](https://prometheus.io/docs/practices/histograms/) |
