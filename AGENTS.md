# AGENTS.md — 다른 AI가 이 라이브러리로 그림을 만들 때

이 저장소는 연구소 식구(하루·시아·모아·작화선생·박사·X1~X3)의 그림 가운데 **연구소 착장이 아닌 것만** 모은 참고 그림 라이브러리입니다. 로컬 Qwen 같은 그림 모델이나 다른 AI 에이전트가 참고 그림을 고를 때 이 문서를 먼저 읽습니다.

## 1. 지켜야 할 규칙
1. 참고 그림은 이 라이브러리 그림만 붙입니다. 연구소 착장 기본 그림(하루 후드티·흰 가운, 시아 메이드복·앞치마, 모아 카멜 카디건·앞치마, 작화선생 회색 작업 셔츠, 박사 흰 가운·조끼)은 붙이지 않습니다. 붙이면 다른 옷을 지시해도 연구소 착장이 다시 나옵니다.
2. 같은 옷을 이어 그릴 때는 같은 원본 묶음(`source_path`가 이웃한 그림)을 함께 씁니다.
3. 모든 인물은 성인입니다. 수위는 방송 수준까지입니다.
4. 그림 안에 글자·숫자·로고를 넣지 않습니다.
5. 원하는 조건의 그림이 없으면 다른 그림으로 채우지 않습니다. 없다고 보고하고, 필요하면 [TODO.md](TODO.md)에 적습니다.
6. 이 라이브러리에 새 그림을 넣지 않습니다. 이미 만든 그림만 모으는 저장소입니다.

## 2. 분류 체계 (taxonomy.json)
고르는 순서는 **인물 → 쓰임 → 화풍**입니다.

| 축 | 코드 |
|---|---|
| 인물 | `haru` 하루 · `sia` 시아 · `moa` 모아 · `teacher` 작화선생 · `doctor` 박사 · `x1` · `x2` · `x3` · `group` 여러 명 |
| 쓰임 | `outfit` 착장 · `pose` 동작 포즈 · `expression` 표정 · `turnaround` 턴어라운드·설정 시트 · `keyframe` 16:9 키프레임 바탕 |
| 화풍 | `cel` 셀·애니(기본) · `anime_real` 실사풍 애니 · `magical90` 90년대 마법소녀풍 · `watercolor` 수채 동화풍(지브리풍) · `semi_real` 반실사 · `pixel` 픽셀(16비트) · `lineart` 웹툰·라인아트(흑백 선화) |

- 인물 갈래(`branch`)에는 그 인물이 **혼자** 나온 그림만 들어갑니다. 두 명 이상 나오면 `group`입니다. 그 인물이 나오는 모든 그림은 `character_codes`로 찾습니다.
- `taxonomy.json`의 `tree`에는 갈래마다 장수가 있고, 0장인 갈래도 `count: 0`으로 남아 있습니다. 그림을 고르기 전에 장수부터 확인하세요.

### 해시태그 (#동작 #착장 #소품 #분위기)
- 축 코드: `pose` 동작 · `outfit` 착장 · `prop` 소품 · `mood` 분위기. 태그 목록과 장수는 `taxonomy.json`의 `hashtags`, 또는 `python3 tools/pick_refs.py --tags`.
- 태그는 그림 설명(alt)과 원본 파일 경로(origin_path)의 낱말에서만 뽑았습니다(`tools/tags_vocab.json`). 그림을 보고 판단한 것이 아니므로, 태그만 믿지 말고 그림을 한 번 확인하세요.
- 설명이 '참고 R…'로 시작하는 그림은 참고 그림의 구도만 따온 것이라 동작·분위기 태그만 있습니다. 설명이 빈 그림에는 태그가 없습니다(태그가 없다고 그 동작·옷이 없다는 뜻은 아닙니다).

### 만든 도구 (engine)
- `qwen-image-2.1`: 로컬 서버(ComfyUI)에서 Qwen-Image-2.1로 만든 그림(drawing_lab_16 갤러리 275장·10부 105장, ai_series_03 7-8 수영복 32장·7-7 장면 20장, drawing_lab_local_qwen21 온천 4장, drawing_lab_prompt_design_00 568장, fruitfly-lab-gpt-image-gallery 로컬 세 방식 900장). 로컬에서 같은 모델로 이어 그릴 때 참고 그림으로 고르기 좋습니다.
- `gpt-image`: GPT-6.2 Sol(ChatGPT ImageGen)로 만든 그림(fruitfly-lab-gpt-image-gallery GPT 제작본 304장, drawing_lab_18 426장).
- 빈 값: 기록 없음(GPT·Genspark 등 어느 도구인지 적혀 있지 않음).
- `qc`에 '불합격: …'이 적힌 그림은 로컬 검수에서 떨어진 그림(학교 배경·글자 남음 등)입니다. 참고 그림으로 쓰지 마세요. `pick_refs.py`는 기본으로 뺍니다.

## 3. 그림 한 장의 정보 (catalog.json)
| 필드 | 뜻 |
|---|---|
| `id` | 고정 번호(L0001~) |
| `branch` · `character_codes` · `use_code` · `style_code` | 분류 코드 |
| `characters` · `use` · `style` | 같은 분류의 한국어 이름 |
| `image` · `image_url` | 저장소 안 경로 · 웹 주소 |
| `prompt` · `prompt_url` | 그 그림을 만든 프롬프트(없으면 빈 값) |
| `alt` | 그림 설명(우리 인물 기준) |
| `alt_ref` | 참고 그림 설명(참고 그림을 바탕으로 그린 경우) |
| `tags` | 해시태그 `{"pose":[…], "outfit":[…], "prop":[…], "mood":[…]}` |
| `origin_path` | X1~X3 픽셀 그림 등의 원래 파일 경로 |
| `engine` | 만든 도구(`qwen-image-2.1`, `gpt-image` 또는 빈 값) |
| `qc` | 로컬 검수 불합격 까닭(없으면 빈 값) |
| `width` · `height` | 크기(px) |
| `source_repo` · `source_path` · `source_url` · `prompt_source` | 원본 위치 |

웹 주소: `https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/catalog.json`, `.../taxonomy.json`

## 4. 고르기 스크립트 (tools/pick_refs.py)
표준 라이브러리만 씁니다. 코드 대신 한국어 이름을 써도 됩니다.

```
python3 tools/pick_refs.py --tree                                   # 분류 체계와 장수
python3 tools/pick_refs.py --who haru --use outfit --style cel -n 4 # 조건에 맞는 그림(JSON)
python3 tools/pick_refs.py --who 시아 --use pose --format md          # 사람이 읽기 좋게
python3 tools/pick_refs.py --who moa --use turnaround --job out/moa  # 작업 폴더 만들기
python3 tools/pick_refs.py --remote --who sia -n 2 --job out/sia     # 저장소 없이 웹에서 받기
```

- `--with-group`: 그 인물이 다른 사람과 함께 나온 그림도 넣습니다.
- `--has-prompt`: 프롬프트가 있는 그림만 고릅니다.
- `--tag`: 해시태그로 좁힙니다. `sitting`, `pose:sitting`, `#앉기` 모두 됩니다. 여러 번 쓰면 모두 맞는 그림만 고릅니다. `--tags`는 태그 목록을 보여 줍니다.
- `--shuffle SEED`: 섞어서 고릅니다(같은 SEED면 같은 결과).
- `--engine qwen-image-2.1`(또는 `local`): 로컬 Qwen 2.1로 만든 그림만. `--engine gpt`는 GPT 그림만, `--engine none`은 기록 없는 그림만.
- `--include-fail`: 검수 불합격 그림도 넣습니다(기본은 뺌).
- `--format paths|urls|md|json`
- `--job DIR`: `refs/`(참고 그림), `prompts/`(원래 프롬프트), `job.json`(조건·규칙·그림 목록)을 담은 폴더를 만듭니다. 로컬 그림 도구는 `job.json`의 `refs[].ref_file`을 참고 그림으로, `prompt_file`을 문장의 바탕으로 씁니다.
- 조건에 맞는 그림이 없으면 종료 코드 1로 끝납니다. 이때 다른 조건으로 채우지 말고 그대로 보고합니다.

페이지([index.html](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/))에서 묶음을 고르면 같은 명령이 'AI로 쓰기' 상자에 나오고, 주소 뒤 `#who=moa&use=outfit&style=pixel&tags=pose:sitting&engine=qwen-image-2.1`처럼 붙여 그 묶음을 바로 열 수 있습니다.

## 5. 프롬프트 쓰는 법
- `prompts/`의 원래 문장을 바탕으로, 바꾸고 싶은 것(옷·자세·배경) 하나만 바꿉니다.
- 로컬 규칙(그림 속 글자 막기 등)은 로컬 지침서를 따릅니다.
- 원래 프롬프트에 다른 참고 그림 번호(예: '참고 R368')가 있으면 그 번호는 지우고, 지금 붙인 참고 그림 기준으로 고쳐 씁니다.

## 6. 분류를 다시 만들 때
`catalog.json`의 인물·화풍·쓰임 값을 고친 뒤 `python3 tools/build_taxonomy.py`를 돌리면 코드 필드, 해시태그, `catalog.csv`, `taxonomy.json`이 함께 갱신됩니다. 해시태그 낱말은 `tools/tags_vocab.json`에서 고칩니다. 목록에 없는 값이 있으면 멈춥니다.
