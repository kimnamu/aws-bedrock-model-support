# Amazon Bedrock 모델, 리전별로 어떤 ID를 불러야 하나 (비공식)

[English](README.md)

Bedrock에서 모델을 부를 때 막히는 지점은 대개 모델 ID입니다. 같은 모델이라도 리전에 따라 맨 모델 ID가 되기도 하고, `apac.` 같은 지역 inference profile이나 `global.` profile을 불러야 하기도 합니다. 이 저장소는 그 답을 리전마다 정리해 두고 매시간 갱신합니다.

### [사이트 열기 →](https://kimnamu.github.io/aws-bedrock-model-support/)

모델과 리전은 주소에 넣을 수 있습니다. 예를 들어 [서울에서 Claude Opus 5.5 부르기](https://kimnamu.github.io/aws-bedrock-model-support/#model=anthropic.claude-opus-5-5&region=ap-northeast-2)처럼 링크를 공유하면 됩니다. 사이트 없이 표로 보고 싶다면 [REGIONS.md](../REGIONS.md)에서 리전 이름으로 찾으면 됩니다.

## 서울(ap-northeast-2) 기준으로 보면

2026-12-16 카탈로그로 세어 본 숫자입니다. 최신 값은 [REGIONS.md의 서울 표](../REGIONS.md#ap-northeast-2)에 있습니다.

서울에서 부를 수 있는 모델은 42개입니다. 이 가운데 서울 안에서 맨 모델 ID로 바로 부를 수 있는 모델은 5개이고, APAC profile로 아시아태평양 안에서만 처리되는 모델은 3개입니다. 나머지 34개는 `global.` profile로만 부를 수 있어서, 요청이 한국 밖의 리전에서 처리될 수 있습니다. 데이터 위치 요건이 있는 서비스라면 모델을 고르기 전에 이 구분부터 확인해야 합니다.

AWS 문서의 수명주기 표와 API 응답이 어긋나는 경우도 있습니다. 서울에서 API는 아직 활성이라고 답하지만 AWS 문서는 Legacy로 적어 둔 모델이 2개 있고, 전체 리전으로 넓히면 18개입니다. 사이트는 두 값을 나란히 보여 주고, Retiring 탭에서 종료일 순으로 정리합니다.

APAC profile의 목적지는 어느 리전에서 부르느냐에 따라 달라집니다. 사이트는 고른 리전에서 실제로 라우팅되는 리전만 보여 줍니다.

## 데이터는 어디서 오나

`ListFoundationModels`와 `ListInferenceProfiles` API를 17개 리전에서 매시간 부르고, us-east-1에서는 활성 텍스트 모델마다 Converse 요청을 파라미터별로 하루 한 번 보냅니다. temperature, top_p, tool choice, cache point, prefill 같은 값이 거부되는지는 이 측정에서 나옵니다. 거부되지 않았다는 것은 오류가 없었다는 뜻일 뿐이고, 그 값이 출력에 반영됐다는 뜻은 아닙니다.

리전별 지연 시간(첫 토큰까지 걸린 시간, 전체 응답 시간, 초당 출력 토큰)은 [latency 페이지](https://kimnamu.github.io/aws-bedrock-model-support/latency/)에 있습니다. 리전마다 둔 Lambda가 그 리전의 클라이언트처럼 ConverseStream을 부른 결과이고, 한 계정에서 보낸 단건 요청이라 SLA로 읽으면 안 됩니다.

원본 JSON은 그대로 가져다 쓸 수 있습니다. 필드 의미와 앞으로도 바뀌지 않을 부분은 [DATA.md](../DATA.md)에 적어 두었습니다.

```sh
curl -s https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json \
  | jq '.models["anthropic.claude-opus-5-5"].profiles'
```

## Claude Code에서 쓰기

이 저장소는 Claude Code 플러그인이기도 합니다. 플러그인의 스킬이 같은 JSON을 읽어 오기 때문에, 에이전트가 기억에 의존해 ID를 짐작하지 않고 리전에 맞는 ID를 골라 줍니다.

```
/plugin install bedrock-model-id --marketplace kimnamu/aws-bedrock-model-support
```

예전 버전이라면 `/plugin marketplace add kimnamu/aws-bedrock-model-support`를 먼저 실행하고 `/plugin install bedrock-model-id@aws-bedrock-model-support`로 설치하면 됩니다. 다른 에이전트는 [skills/bedrock-model-id/SKILL.md](../skills/bedrock-model-id/SKILL.md)를 바로 읽으면 됩니다.

AWS가 만든 페이지가 아니라 개인이 운영하는 커뮤니티 프로젝트입니다. 틀린 값을 발견하면 이슈로 알려 주세요. 찾던 ID를 여기서 찾았다면 스타를 눌러 주세요. 같은 문제를 겪는 사람이 이 저장소를 찾기 쉬워집니다.
