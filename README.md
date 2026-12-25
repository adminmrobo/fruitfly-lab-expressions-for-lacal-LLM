**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 연구소 식구 이미지 라이브러리 — 로컬 LLM·영상 제작용

로컬 그림 모델(Qwen 등)은 참고 그림의 옷을 그대로 따라 그립니다. 연구소 착장(하루의 후드티와 흰 가운, 시아의 메이드복과 앞치마, 모아의 카멜 카디건과 앞치마, 작화선생의 회색 작업 셔츠, 박사의 흰 가운과 조끼)이 담긴 기본 참고 그림을 붙이면, 다른 옷을 지시해도 연구소 착장이 다시 나옵니다.

이 저장소는 그 문제를 풀기 위해 **이미 만든 그림 가운데 연구소 착장이 아닌 것만** 모았습니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.vi.html) |
<!-- /i18n:langtable -->

## fruitfly-lab-expressions와는 별개입니다
| | [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/) | 이 저장소 |
|---|---|---|
| 담는 것 | 연구실 식구의 **정본**: 연구소 착장의 설정 시트·표정·동작·기준 그림 | 연구소 착장이 **아닌** 그림만 |
| 용도 | 캐릭터를 같은 모습으로 유지하는 기준(GPT·Genspark·해설 페이지) | 로컬 LLM 그림 생성, 연구소 착장 없는 그림, 영상 제작 |
| 그림 | 정본으로 만든 그림 | 여러 시리즈에 이미 실린 그림을 골라 옮긴 것(새로 만들지 않음) |

두 저장소는 서로 대신하지 않습니다. 캐릭터의 기준 모습은 fruitfly-lab-expressions를 따르고, 이 저장소는 그 기준에서 벗어난 옷·화풍·영상용 그림을 찾을 때만 씁니다. character_x_ai에서 가져온 그림 가운데 일부는 원본이 fruitfly-lab-expressions에 있어, 출처를 밝히려고 그 저장소의 프롬프트 위치를 `prompt_source`에 적었을 뿐입니다.

## 원칙
1. **새로 만들지 않습니다.** 모든 그림은 아래 저장소에 이미 실린 그림을 그대로 옮긴 것입니다.
2. **연구소 착장은 넣지 않습니다.** 위 다섯 가지 착장(하루는 라벤더 후드만 입어도 포함)은 눈으로 한 장씩 보고 뺐습니다. 실험실 장면처럼 여러 명이 연구소 착장으로 나오는 그림도 뺐습니다.
3. **정해진 저장소에서만 가져옵니다.** 목록 밖의 저장소는 보지 않습니다. 없는 것은 채우지 않고 [TODO.md](TODO.md)에 적습니다.
4. **그림마다 만든 프롬프트를 함께 둡니다**(`prompts/`). 원본 요청문 위치는 `catalog.csv`의 `prompt_source`에 있습니다.
5. 수위는 프로젝트 공통 수위 기준(방송 수준까지, 모든 인물 성인)을 따릅니다.

## 가져온 곳 (모두 3614장, 2026-12-25)
| 저장소 | 장수 | 주로 담긴 것 |
|---|---|---|
| [drawing_lab_18](https://adminmrobo.github.io/drawing_lab_18/) | 426 | **GPT로 만든** 포즈·격투·구도 그림 — 도복, 회색 운동복, 용사물 의상, X1~X3 타이즈 |
| [fruitfly-lab-gpt-image-gallery](https://adminmrobo.github.io/fruitfly-lab-gpt-image-gallery/) | 1204 | 같은 장면을 네 방식으로 그린 그림 — GPT 제작본 304장, 로컬 300장, 로컬 + 화풍 300장, 비율 보정 300장. 하루·시아·모아·작화선생 |
| [drawing_lab_prompt_design_00](https://adminmrobo.github.io/drawing_lab_prompt_design_00/) | 568 | **로컬 Qwen-Image-2.1로 만든** 촬영 결과 컷(정장·코트·니트·드레스·코스튬 등) |
| [drawing_lab_16](https://adminmrobo.github.io/drawing_lab_16/) | 380 | **로컬 Qwen-Image-2.1로 만든** 실사에 가까운 애니 갤러리(6부 53장·7부 222장) + 10부 새 화풍 105장(수채·잉크 스캔풍, 눈부신 빛 번짐풍 — 작화선생 포함). 받은 그림의 자세·옷·배경에 인물만 바꿈 |
| [ai_series_03](https://adminmrobo.github.io/ai_series_03/) | 52 | **로컬 Qwen-Image-2.1로 만든** 수영장 수영복 그림 32장(7-8 노출 지표 시험지) + 7-7 일상 장면 20장(코트·니트·정장 등, 하루·시아·모아·작화선생) |
| [drawing_lab_local_qwen21](https://adminmrobo.github.io/drawing_lab_local_qwen21/) | 4 | **로컬 Qwen-Image-2.1로 만든** 하루 온천 바스트(참고 그림을 바꾼 보조 판). 나머지 500여 장은 연구소 착장이라 넣지 않음 |
| [character_x_ai](https://github.com/adminmrobo/character_x_ai) | 196 | X1·X2·X3 실루엣 동작·표정(눈 감은 프레임 포함), 작업복 픽셀 그림(안전모·방진복·작업 조끼·정장) |
| [character_x_ai_classify](https://adminmrobo.github.io/character_x_ai_classify/) | 189 | 참고 그림 구도·화풍으로 다시 그린 그림 |
| [drawing_lab_11](https://adminmrobo.github.io/drawing_lab_11/) | 162 | 판타지 의상(하루 기사·모아 요정·시아 로브·작화선생 창술사·박사 모험가), 실루엣·회색 시안 |
| [character_x_ai_generate](https://adminmrobo.github.io/character_x_ai_generate/) | 155 | 참고 그림 구도·화풍으로 다시 그린 그림 |
| [drawing_lab_15](https://adminmrobo.github.io/drawing_lab_15/) | 122 | 카메라 앵글 피팅 갤러리(일상복 피팅 컷) |
| [drawing_lab_12](https://adminmrobo.github.io/drawing_lab_12/) | 55 | 연구소 의상을 뺀 크로키 착장, 셔츠·정장·코트 |
| [structure_first_drawing_lab_01](https://adminmrobo.github.io/structure_first_drawing_lab_01/) | 34 | 티셔츠·재킷·코트 등 옷장 편 그림 |
| [drawing_lab_07](https://adminmrobo.github.io/drawing_lab_07/) | 27 | 비지도학습 편의 일상복 그림 |
| drawing_lab_01·02·03·04·06·08·09·13·17, adminmrobo-structure_first_drawing_lab, structure_first_drawing_lab_02 | 40 | 일상복 소수, 하루 온천, 눈 확대 |

같은 그림이 여러 저장소에 있으면 한 번만 넣었습니다. drawing_lab_05·10·14는 보았지만 해당 그림이 없었습니다. drawing_lab_16은 로컬로 만든 갤러리 275장(2026-12-17)과 10부 105장(2026-12-18)을 넣었습니다. 1~5부 본문 그림은 연구소 착장이라, 표지 6장·m5_2a·b·g118·g263 10장은 GPT로 만든 그림이라, 10부 어린 시절 묶음 15장(n10_k*)은 모든 인물이 성인이라는 규칙에 맞지 않아, fail/ 18장은 실패 재시도 그림이라 넣지 않았습니다. ai_series_03의 7-8 자세 시험지 192장·법정 장면·작화선생 회색 셔츠 장면은 연구소 착장이라, 여러 컷 후보(x_o02bad·x_o13bad)·같은 인물이 두 번 나온 x_t3은 넣지 않았습니다. drawing_lab_13·14·17은 다시 보았지만 새로 넣을 그림이 없었습니다(모두 연구소 착장).

## 폴더
```
images/<인물>/L0001.webp   인물 한 명 그림 (haru·sia·moa·teacher·doctor·x1·x2·x3)
images/group/              여러 명이 함께 나오는 그림
prompts/L0001.txt          그 그림을 만든 프롬프트
catalog.csv / catalog.json 번호·인물·화풍·쓰임·해시태그·분류 코드·그림 주소·원본 위치·그림 설명
taxonomy.json              분류 체계(인물 → 쓰임 → 화풍)와 갈래별 장수, 0장인 갈래 포함
index.html                 표정 라이브러리(fruitfly-lab-expressions)와 같은 디자인의 고르기 페이지
AGENTS.md / llms.txt       다른 AI가 이 라이브러리를 쓰는 법
tools/pick_refs.py         조건으로 참고 그림·프롬프트를 골라 작업 폴더를 만드는 스크립트
tools/build_taxonomy.py    catalog.json에서 분류 코드·해시태그·taxonomy.json을 다시 만드는 스크립트
tools/tags_vocab.json      해시태그 낱말 사전(동작·착장·소품·분위기)
TODO.md                    없어서 채우지 못한 것(앞으로 만들 목록)
```

## 분류 체계와 AI용 장치 (2026-12-16)
- **모델 소개 카드**: 첫 화면에 하루·시아·모아·작화선생 카드(인물 색, 폴라로이드 석 장, 정본 설명에서 가져온 한 줄 소개, 자주 나오는 해시태그)와 박사·X1~X3·여러 명 작은 카드를 둡니다. 인물을 고르면 강조색이 그 인물 색으로 바뀌고 '🎲 한 장 뽑기'로 그 묶음에서 한 장을 무작위로 엽니다. 대표 석 장은 `taxonomy.json`의 `cast`(앞장은 캐릭터 디자인 편 코스튬 전신, 뒷장은 배경 있는 그림)입니다.
- **페이지**: 맨 위 현황표(인물 × 쓰임)에서 숫자를 누르거나 왼쪽 나무에서 인물 → 쓰임을 고르고, 화풍 단추로 좁힙니다. 그림은 묶음별로 12장씩 보이고 '더 보기'로 펼칩니다. 0장인 갈래는 '없음'으로 남겨 빈 곳이 보이게 했습니다.
- **분류 정보는 새로 판단하지 않았습니다.** 인물·화풍·쓰임은 원본 요청문과 원본 페이지 설명에서 가져오고, 기계용 코드만 붙였습니다(아래 '바로잡은 것' 참고).
- **다른 AI용**: [AGENTS.md](AGENTS.md)에 규칙과 코드를 적었고, `python3 tools/pick_refs.py --who moa --use outfit --style pixel --job out/moa`처럼 고르면 참고 그림·원래 프롬프트·job.json이 든 작업 폴더가 생깁니다. `--remote`를 붙이면 저장소를 받지 않고 웹에서 가져옵니다.

## 분류
**인물**(그 인물이 혼자 나온 그림): 하루 845 · 시아 934 · 모아 914 · 작화선생 558 · 박사 88 · X1 37 · X2 30 · X3 32 · 여러 명 176

| 화풍 | 장수 | | 쓰임 | 장수 |
|---|---|---|---|---|
| 셀·애니(기본) | 1752 | | 동작 포즈 | 2662 |
| 실사풍 애니 | 1035 | | 착장 | 514 |
| 픽셀(16비트) | 230 | | 16:9 키프레임 바탕 | 212 |
| 반실사 | 568 | | 표정 | 183 |
| 웹툰·라인아트(흑백 선화) | 19 | | 턴어라운드·설정 시트 | 43 |
| 90년대 마법소녀풍 | 7 | |  |  |
| 수채 동화풍(지브리풍) | 3 | |  |  |

화풍과 쓰임은 요청문 낱말·그림 설명·크기로 자동 분류했습니다. 인물은 원본 페이지의 그림 설명과 요청문 등장인물로 정했습니다.

## 해시태그 (#동작 #착장 #소품 #분위기)
그림마다 동작·착장·소품·분위기 해시태그를 붙였습니다. 태그는 그림을 보고 새로 판단하지 않고, **그림 설명(alt)과 원본 파일 경로에 나온 낱말**에서만 뽑았습니다(낱말 사전 `tools/tags_vocab.json`). 설명이 '참고 R…'로 시작하는 그림은 참고 그림의 구도만 가져와 옷·소품을 바꿔 그렸으므로 동작·분위기만 붙였습니다. 설명이 빈 그림에는 태그가 없습니다.

| 축 | 태그 수 | 태그 없는 그림 |
|---|---|---|
| #동작 | 31 | 1358장 |
| #착장 | 25 | 1028장 |
| #소품 | 23 | 2682장 |
| #분위기 | 24 | 2206장 |

## 로컬 Qwen-Image-2.1 라벨 (2026-12-17, 12-18 추가)
- drawing_lab_16 갤러리 275장(L0981~L1259)에는 `engine: "qwen-image-2.1"`을 적었습니다. 페이지에서는 카드에 **LOCAL · Qwen 2.1** 라벨이 붙고, '🖥 로컬 Qwen 2.1로 만든 그림만' 단추와 '로컬 Qwen 2.1 갤러리' 카드로 모아 볼 수 있습니다(주소 `#engine=qwen-image-2.1`).
- ai_series_03 7-8 수영복 32장(L1260~L1291, 2026-12-18)도 로컬 Qwen-Image-2.1(ComfyUI 2.1, RTX 5060 Ti)로 만든 그림이라 같은 라벨이 붙습니다. 수영장 장면에서만 수영복을 허용하는 공통 수위 기준을 따랐고, 해시태그는 #수영복 #수영장과 #서기·#걷기입니다. 프롬프트 원문은 `specs/local_7-8_swim_jobs.jsonl`이고, 실행할 때 `qwen_local.py`가 로컬 규칙 줄을 덧붙였습니다.
- drawing_lab_16 10부 105장(L1292~L1396, 2026-12-18): 프롬프트는 `build/p10.py`의 `prompt()`가 만든 실행 문장입니다. 인물 바꾸기에 실패한 3장(n10_13b·n10_25b·n10_25c)은 `qc`에 적었습니다.
- ai_series_03 7-7 장면 20장(L1397~L1416): 프롬프트는 `specs/local_7-7_jobs.jsonl` 원문입니다. 배경이 흰색으로 사라진 x_h1b 1장은 `qc`에 적었습니다.
- drawing_lab_local_qwen21 온천 4장(L1417~L1420): 프롬프트는 `local/p13_21/jobs.jsonl` 원문입니다.
- 나머지 그림은 어느 도구로 만들었는지 기록이 없어 `engine`을 비워 두었습니다(추측해서 적지 않음).
- 로컬 1회 검수에서 불합격한 8장(g89·g185·g186·g199·g207·g220·g224·g253)은 사이트에 실린 그대로 넣고 `qc`에 까닭을 적었습니다. `pick_refs.py`는 기본으로 이 8장을 빼고, `--include-fail`을 주면 넣습니다.
- 프롬프트는 drawing_lab_16의 `build/gemini/jobs.jsonl` 원문입니다. 실제 로컬 실행 문장은 `build/make_local.py`가 로컬 규칙 줄을 덧붙인 것입니다.
- 이 갤러리 그림의 설명은 '받은 그림 N번의 자세·구도·옷·배경 그대로, 인물만 바꿈'뿐이라 해시태그가 없습니다.

## 2026-12-25 두 번째 추가 — drawing_lab_18 (L3193~L3618)
- 포즈·격투 편의 그림 426장입니다. 모두 GPT로 만들었고 요청문을 함께 넣었습니다. 설명(alt)은 요청문에 적힌 우리말 설명에 옷차림만 덧붙였습니다.
- 해시태그 **#도복**을 새로 만들었습니다.
- 대역 배우(탕·미키·상현·준서)나 몬스터와 함께 나온 그림은 인물에 '여러 명'을 더해 여러 명 갈래에 두었습니다.
- 일부러 틀리게 그린 8장은 `qc`에 '의도적 실패 예시'로 적었습니다.
- 뺀 그림: 박사가 셔츠·조끼 차림(연구소 착장)인 6장, 검은 실루엣뿐인 4장, 연구소 식구가 없는 그림(대역 배우·몬스터 시트, 몬스터 포스터 등), 3D로 계산해 그린 X1~X3와 마네킹, 뼈대 도식.

## 2026-12-25 추가 (L1421~L3192)
- 12-18 이후에 나온 그림 1772장을 넣었습니다. drawing_lab_prompt_design_00 568장, fruitfly-lab-gpt-image-gallery 1204장입니다.
- GPT 제작본에는 `engine: "gpt-image"`를 적었고 페이지에서 **GPT** 라벨이 붙습니다. 나머지는 모두 로컬 Qwen-Image-2.1입니다.
- 설명(alt)은 그림마다 프롬프트(GPT 제작본은 장면 카드)의 자세·옷·배경 줄에서 낱말을 뽑아 우리말로 옮긴 것입니다. 그림과 어긋날 수 있습니다. 비율 보정 그림의 프롬프트는 바탕이 된 로컬 + 화풍 문장입니다.
- 화풍: 프롬프트 설계 00과 로컬은 프롬프트의 화풍 줄로, GPT 제작본·로컬 + 화풍·비율 보정은 갤러리 화풍 묶음(G02·G10 셀, G03 반실사, 나머지 실사풍 애니)으로 나눴습니다.
- 뺀 그림: 시아 메이드복 6장(연구소 착장), 학교 교실이나 침대 장면·교복 차림의 낮은 자세 등 125장, 두 명 장면에서 같은 그림이 두 번 들어간 12장.
- 막대 인형이 함께 그려진 1장(프롬프트 설계 00 527)은 `qc`에 불합격으로 적었습니다.

## 2026-12-16 바로잡은 것
character_x_ai_generate·character_x_ai_classify는 장마다 폴더를 나누고 같은 파일 이름(g3/g3_18, g4/g3_18 …)을 다시 씁니다. 처음 모을 때 파일 이름만으로 설명·프롬프트를 짝지어, 두 저장소 344장의 설명·프롬프트·인물·화풍·쓰임이 다른 그림의 것으로 들어갔습니다(하루 묶음에 모아·시아·박사가 섞인 원인). 폴더까지 맞춰 원본 요청문(`docs/image_requests/<폴더>/…`)과 원본 페이지 설명으로 다시 짝지었습니다.
- 인물이 바뀐 그림 147장(이 가운데 145장은 인물 폴더도 옮김), 화풍이 바뀐 그림 145장, 쓰임이 바뀐 그림 39장
- 그림 설명은 우리 인물 이름이 든 원본 페이지 설명으로 바꾸고, 참고 그림 설명은 `alt_ref`에 따로 두었습니다.
- X1~X3 픽셀 그림 196장은 원본 데이터셋 라벨에서 원래 파일 경로를 `origin_path`에 적었습니다(예: `fruitfly-lab-expressions/images/3d/x1/pose_wave.webp`).

## 프롬프트가 없는 그림 (124장)
- X1~X3 3D 렌더 84장: three.js 모델을 찍은 그림이라 프롬프트가 없습니다.
- X2·X3 얼굴 시트 2장: 원본에 프롬프트가 없습니다.
- 나머지 38장: 원본 저장소에서 요청문을 찾지 못했습니다.
- 복장 시트 4장(하루·시아·모아·박사의 공장 복장 시트)은 첫 그림이 연구소 정본 복장이라 뺐습니다.

## 로컬에서 쓰는 법
- 인물 얼굴은 이 라이브러리 가운데 원하는 옷·화풍에 가까운 한 장을 참고 그림으로 붙입니다. 연구소 착장 기본 그림은 붙이지 않습니다.
- 같은 옷을 이어 그릴 때는 같은 원본 묶음(예: 피팅 컷1·컷2)을 함께 씁니다.
- 프롬프트는 `prompts/`의 문장을 바탕으로, 로컬 규칙(그림 속 글자 막기 등)을 덧붙여 씁니다.

글 · 안상선 ((주)M-Robo 대표)

---

<a id="en"></a>

# Lab family image library — for local LLM and video production

Local image models (Qwen and similar) copy the clothing of reference images exactly. Attach the base reference image showing the lab outfits (Haru's hoodie and white lab coat, Sia's maid dress and apron, Moa's camel cardigan and apron, the art teacher's gray work shirt, the Doctor's white lab coat and vest), and the lab outfits return even when you request different clothing.

To solve that problem, this repository gathers **only the already-made images that are NOT wearing the lab outfits**.

## Language

This series can be read in the original Korean and in six foreign-language editions.

- How to choose: pick it from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if the browser language is a supported one, it moves to that language edition. Opening a translated address keeps it as is.
- Append something like `?lang=en` to the address to open it directly in that language.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View now |
|---|---|---|
| 한국어 | `index.html` | [View now](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.html) |
| English | `index.en.html` | [View now](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.en.html) |
| 中文 | `index.zh.html` | [View now](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.zh.html) |
| 日本語 | `index.ja.html` | [View now](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View now](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.uz.html) |
| Русский | `index.ru.html` | [View now](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View now](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.vi.html) |
<!-- /i18n:langtable -->

## This is separate from fruitfly-lab-expressions
| | [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/) | This repository |
|---|---|---|
| What it holds | The **canonical** versions of the lab family: character sheets, expressions, poses, and reference images for the lab outfits | Only images that are **not** in the lab outfits |
| Use | Reference for keeping characters looking the same (GPT, Genspark, explainer pages) | Local LLM image generation, images without lab outfits, video production |
| Figure | Images made from the canonical set | Images already published across several series, selected and moved here (nothing newly made) |

The two repositories do not replace each other. The reference look of the characters follows fruitfly-lab-expressions; this repository is used only to find outfits, art styles, and video images that deviate from that reference. Some images taken from character_x_ai have their originals in fruitfly-lab-expressions, so the prompt location in that repository is simply noted in `prompt_source` to credit the source.

## Principles
1. **Nothing is newly made.** Every image is a direct copy of one already published in the repositories listed below.
2. **Lab outfits are not included.** The five outfits above (including Haru's lavender hoodie alone) were checked one image at a time and removed. Images of several people in the lab outfits, such as lab scenes, were also removed.
3. **Only taken from the designated repositories.** Repositories outside the list are not checked. What is missing is not filled in; it is noted in [TODO.md](TODO.md).
4. **Each image comes with the prompt used to make it** (`prompts/`). The location of the original request text is in `prompt_source` in `catalog.csv`.
5. Explicitness follows the project-wide standard (up to broadcast level, all figures adults).

## Sources (3614 images in total, 2026-12-25)
| Repository | Count | Main contents |
|---|---|---|
| [drawing_lab_18](https://adminmrobo.github.io/drawing_lab_18/) | 426 | **GPT-made** pose, combat, and composition images — dogi, gray athletic wear, hero-style outfits, X1–X3 tights |
| [fruitfly-lab-gpt-image-gallery](https://adminmrobo.github.io/fruitfly-lab-gpt-image-gallery/) | 1204 | The same scene drawn in four ways — 304 GPT-made, 300 local, 300 local + art style, 300 ratio-corrected. Haru, Sia, Moa, art teacher |
| [drawing_lab_prompt_design_00](https://adminmrobo.github.io/drawing_lab_prompt_design_00/) | 568 | Shoot-result cuts **made with local Qwen-Image-2.1** (suits, coats, knits, dresses, costumes, etc.) |
| [drawing_lab_16](https://adminmrobo.github.io/drawing_lab_16/) | 380 | Near-photoreal anime gallery **made with local Qwen-Image-2.1** (part 6: 53 images, part 7: 222 images) + part 10 new art styles, 105 images (watercolor and ink-scan styles, dazzling light-bloom style — art teacher included). Only the person is swapped while keeping the pose, outfit, and background of the received image |
| [ai_series_03](https://adminmrobo.github.io/ai_series_03/) | 52 | 32 swimsuit pool images **made with local Qwen-Image-2.1** (7-8 exposure indicator test sheet) + 20 everyday scene images from 7-7 (coats, knits, suits, etc., Haru, Sia, Moa, art teacher) |
| [drawing_lab_local_qwen21](https://adminmrobo.github.io/drawing_lab_local_qwen21/) | 4 | Haru hot-spring bust **made with local Qwen-Image-2.1** (a supplementary set that changed the reference image). The remaining 500-odd images are in lab outfits and were not included |
| [character_x_ai](https://github.com/adminmrobo/character_x_ai) | 196 | X1·X2·X3 silhouette actions and expressions (including eyes-closed frames), work-clothes pixel images (hard hat, dustproof suit, work vest, suit) |
| [character_x_ai_classify](https://adminmrobo.github.io/character_x_ai_classify/) | 189 | Images redrawn with the composition and art style of the reference images |
| [drawing_lab_11](https://adminmrobo.github.io/drawing_lab_11/) | 162 | Fantasy outfits (Haru the knight, Moa the fairy, Sia's robe, art teacher as spear-wielder, Doctor as adventurer), silhouettes and gray drafts |
| [character_x_ai_generate](https://adminmrobo.github.io/character_x_ai_generate/) | 155 | Images redrawn with the composition and art style of the reference images |
| [drawing_lab_15](https://adminmrobo.github.io/drawing_lab_15/) | 122 | Camera-angle fitting gallery (everyday fitting shots) |
| [drawing_lab_12](https://adminmrobo.github.io/drawing_lab_12/) | 55 | Croquis outfits with lab wear removed, shirts, suits, coats |
| [structure_first_drawing_lab_01](https://adminmrobo.github.io/structure_first_drawing_lab_01/) | 34 | Wardrobe-style images of T-shirts, jackets, coats, etc. |
| [drawing_lab_07](https://adminmrobo.github.io/drawing_lab_07/) | 27 | Everyday-wear images for the unsupervised learning episode |
| drawing_lab_01·02·03·04·06·08·09·13·17, adminmrobo-structure_first_drawing_lab, structure_first_drawing_lab_02 | 40 | A few everyday outfits, Haru's hot-spring set, enlarged eyes |

When the same image appeared in several repositories, it was included once. drawing_lab_05, 10, and 14 were checked but had no matching images. From drawing_lab_16, 275 locally made gallery images (2026-12-17) and 105 from part 10 (2026-12-18) were included. The body images of parts 1–5 are in the lab outfits, the 6 cover images, m5_2a, b, g118, g263 (10 images) are GPT-made, and the 15 childhood-set images from part 10 (n10_k*) do not meet the rule that all figures are adults, so they were excluded; the 18 images in fail/ are failed retry images and were not included. The 192 pose test sheets for 7-8 in ai_series_03, the courtroom scene, and the art teacher's gray-shirt scenes are in the lab outfits, so they were excluded; candidate multi-cut images (x_o02bad, x_o13bad) and x_t3, where the same figure appears twice, were also excluded. drawing_lab_13, 14, and 17 were checked again but had no new images to add (all in lab outfits).

## Folder
```
images/<인물>/L0001.webp   인물 한 명 그림 (haru·sia·moa·teacher·doctor·x1·x2·x3)
images/group/              여러 명이 함께 나오는 그림
prompts/L0001.txt          그 그림을 만든 프롬프트
catalog.csv / catalog.json 번호·인물·화풍·쓰임·해시태그·분류 코드·그림 주소·원본 위치·그림 설명
taxonomy.json              분류 체계(인물 → 쓰임 → 화풍)와 갈래별 장수, 0장인 갈래 포함
index.html                 표정 라이브러리(fruitfly-lab-expressions)와 같은 디자인의 고르기 페이지
AGENTS.md / llms.txt       다른 AI가 이 라이브러리를 쓰는 법
tools/pick_refs.py         조건으로 참고 그림·프롬프트를 골라 작업 폴더를 만드는 스크립트
tools/build_taxonomy.py    catalog.json에서 분류 코드·해시태그·taxonomy.json을 다시 만드는 스크립트
tools/tags_vocab.json      해시태그 낱말 사전(동작·착장·소품·분위기)
TODO.md                    없어서 채우지 못한 것(앞으로 만들 목록)
```

## Taxonomy and AI devices (2026-12-16)
- **Model introduction cards**: the first screen has cards for Haru, Sia, Moa, and the art teacher (character color, three Polaroid shots, a one-line intro taken from the canonical description, and frequently used hashtags), plus small cards for the Doctor, X1–X3, and multiple characters. When you pick a character, the accent color changes to that character's color, and '🎲 Draw one' opens one image at random from that set. The three representative shots are the `cast` entries in `taxonomy.json` (the front card is a full-body costume from the character design section, the back card an image with a background).
- **Page**: pick a number in the status table at the top (character × use) or choose character → use from the tree on the left, and narrow down with the art-style buttons. Images show 12 per set at a time, expandable with 'Show more'. Branches with 0 images are kept as 'None' so the empty spots are visible.
- **The classification information was not newly judged.** Character, art style, and use were taken from the original request texts and the original page descriptions, with only machine codes added (see 'What was corrected' below).
- **For other AIs**: rules and code are written in [AGENTS.md](AGENTS.md). Selecting something like `python3 tools/pick_refs.py --who moa --use outfit --style pixel --job out/moa` creates a working folder containing reference images, the original prompts, and job.json. Adding `--remote` fetches from the web without downloading the repository.

## Classification
**Character** (images where that character appears alone): Haru 845 · Sia 934 · Moa 914 · Art teacher 558 · Doctor 88 · X1 37 · X2 30 · X3 32 · Multiple characters 176

| Art style | Count | | Use | Count |
|---|---|---|---|---|
| Cel/anime (basic) | 1752 | | Action pose | 2662 |
| Semi-photoreal anime | 1035 | | outfit | 514 |
| Pixel (16-bit) | 230 | | 16:9 keyframe background | 212 |
| Semi-realistic | 568 | | Expression | 183 |
| Webtoon / line art (black-and-white linework) | 19 | | Turnaround / character sheet | 43 |
| 90s magical-girl style | 7 | |  |  |
| Watercolor storybook style (Ghibli-like) | 3 | |  |  |

Art style and use were classified automatically from request keywords, image descriptions, and size. Characters were determined from the image descriptions on the original pages and the characters named in the request text.

## Hashtags (#action #outfit #prop #mood)
Each image is tagged with hashtags for action, outfit, prop, and mood. The tags were not judged by looking at the image; they were drawn only from **words appearing in the image description (alt) and the original file path** (word dictionary `tools/tags_vocab.json`). Images whose description begins with 'reference R…' had their composition taken from a reference image with the clothing and props changed, so only action and mood were tagged. Images with empty descriptions have no tags.

| Axis | Tag count | Images without tags |
|---|---|---|
| #action | 31 | 1358 images |
| #outfit | 25 | 1028 images |
| #prop | 23 | 2682 images |
| #mood | 24 | 2206 images |

## Local Qwen-Image-2.1 label (added 2026-12-17, 12-18)
- The 275 drawing_lab_16 gallery images (L0981–L1259) are marked `engine: "qwen-image-2.1"`. On the page, cards get a **LOCAL · Qwen 2.1** label, and they can be gathered with the 'Only images made with local Qwen 2.1' button and the 'Local Qwen 2.1 gallery' card (address `#engine=qwen-image-2.1`).
- The 32 swimsuit images from ai_series_03 7-8 (L1260–L1291, 2026-12-18) were also made with local Qwen-Image-2.1 (ComfyUI 2.1, RTX 5060 Ti), so they carry the same label. They follow the common explicitness rule that allows swimsuits only in pool scenes; the hashtags are #swimsuit #pool and #sitting·#walking. The original prompt text is in `specs/local_7-8_swim_jobs.jsonl`, and when run, `qwen_local.py` appended the local rule line.
- The 105 drawing_lab_16 part-10 images (L1292–L1396, 2026-12-18): the prompts are the execution sentences produced by `prompt()` in `build/p10.py`. The three images where person swapping failed (n10_13b, n10_25b, n10_25c) are noted in `qc`.
- The 20 ai_series_03 7-7 scene images (L1397–L1416): the prompts are the original text from `specs/local_7-7_jobs.jsonl`. The one image x_h1b, where the background turned white and vanished, is noted in `qc`.
- The 4 drawing_lab_local_qwen21 hot-spring images (L1417–L1420): the prompts are the original text from `local/p13_21/jobs.jsonl`.
- For the remaining images there is no record of which tool made them, so `engine` is left blank (no guessing).
- Eight images that failed the one-time local review (g89, g185, g186, g199, g207, g220, g224, g253) are included exactly as published on the site, with the reason noted in `qc`. `pick_refs.py` excludes these eight by default; passing `--include-fail` includes them.
- The prompts are the original text from `build/gemini/jobs.jsonl` in drawing_lab_16. The actual local execution sentences are those with the local rule line appended by `build/make_local.py`.
- The description for this gallery image says only 'keep the pose, composition, outfit, and background of received image N exactly, change only the person', so it has no hashtags.

## Second addition on 2026-12-25 — drawing_lab_18 (L3193–L3618)
- 426 images for the pose and combat episode. All were made with GPT, and the request texts are included. The description (alt) is the Korean description from the request text with outfit details added.
- The hashtag **#dogi** was newly created.
- Images showing stunt performers (Tang, Miki, Sang-hyun, Jun-seo) or monsters together are placed in the multiple-characters branch with 'multiple characters' added to the character tag.
- Eight images deliberately drawn wrong are noted in `qc` as 'intentional failure examples'.
- Removed images: six where the Doctor wears a shirt and vest (lab outfit), four that are only black silhouettes, images without lab family members (stunt performer and monster sheets, monster posters, etc.), the X1–X3 and mannequins drawn by 3D calculation, and skeleton diagrams.

## Added 2026-12-25 (L1421–L3192)
- Added 1,772 images created after 12-18. drawing_lab_prompt_design_00 568 images, fruitfly-lab-gpt-image-gallery 1,204 images.
- GPT-made images are marked `engine: "gpt-image"`, and the page shows a **GPT** label on them. All others are local Qwen-Image-2.1.
- Each image's description (alt) was made by extracting words from the pose, outfit, and background lines of its prompt (for GPT-made images, the scene card) and translating them into Korean. It may not match the image exactly. The prompt for ratio-corrected images is the local + art style sentence they were based on.
- Art style: for prompt design 00 and local images, it follows the art-style line in the prompt; for GPT-made, local + art style, and ratio-corrected images, it follows the gallery art-style groupings (G02·G10 cel, G03 semi-realistic, the rest semi-photoreal anime).
- Removed images: 6 images of Sia in a maid outfit (lab outfit), 125 images such as classroom or bed scenes or low poses in school uniforms, and 12 images where the same image appeared twice in a two-person scene.
- The one image with stick figures drawn together (prompt design 00 527) is recorded as failed in `qc`.

## Corrections made 2026-12-16
character_x_ai_generate and character_x_ai_classify keep a separate folder for each chapter and reuse the same file names (g3/g3_18, g4/g3_18 …). When the images were first collected, descriptions and prompts were matched by file name alone, so 344 images from the two repositories received the description, prompt, character, style and use of a different image (which is why Moa, Sia and the Doctor were mixed into Haru's group). They have been matched again, folder included, using the original request texts (`docs/image_requests/<folder>/…`) and the descriptions on the original pages.
- 147 images whose character changed (of these, 145 also had their character folder moved), 145 images whose art style changed, and 39 images whose use changed.
- Image descriptions were replaced with the original page descriptions that name our characters, and the reference image descriptions were kept separately in `alt_ref`.
- For the 196 X1–X3 pixel images, the original file path is recorded in `origin_path` from the original dataset labels (e.g., `fruitfly-lab-expressions/images/3d/x1/pose_wave.webp`).

## Images without prompts (124)
- 84 X1–X3 3D renders: they were captured from three.js models, so they have no prompt.
- 2 X2·X3 face sheets: the originals have no prompts.
- The remaining 38: the request text could not be found in the original repository.
- Four costume sheets (factory costume sheets for Haru, Sia, Moa, and the Doctor) were excluded because the first image is the lab's canonical outfit.

## How to use locally
- For the character's face, attach one image from this library closest to the desired outfit or art style as the reference. Do not attach the base lab outfit reference image.
- To keep the same outfit across a series, use the same original set together (e.g., fitting cut 1 and cut 2).
- Prompts are based on the sentences in `prompts/`, with local rules (such as blocking text in the image) appended when used.

Text · Ahn Sangsun (CEO, M-Robo Inc.)

---

<a id="zh"></a>

# 研究所成员图像库——用于本地LLM与视频制作

本地图像模型（如Qwen等）会照搬参考图中的服装。附上包含研究所标准服装（Haru 的连帽衫与白色实验服、西娅的女仆装与围裙、茉雅的驼色开衫与围裙、作画老师的灰色工作衬衫、博士的白色实验服与背心）的基础参考图后，即使指定其他服装，也会重新出现研究所标准服装。

本仓库为解决这一问题，**仅收录已生成图片中不属于研究所标准服装的图片**。

## 语言

本系列有韩语原文及6个外语版本可供阅读。

- 选择方法：可在页面最上方菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为支持的语言，将切换到该语言版本。通过翻译版地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 等即可直接以该语言打开。
- 语言版文件为 `名称.语言代码.html` 格式。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.vi.html) |
<!-- /i18n:langtable -->

## 与 fruitfly-lab-expressions 相互独立
| | [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/) | 本仓库 |
|---|---|---|
| 收录内容 | 研究室成员的**正本**：研究所标准服装的设定图、表情、动作、基准图 | 仅收录**非**研究所标准服装的图片 |
| 用途 | 作为保持角色形象一致的基准（GPT·Genspark·解说页面） | 本地LLM图像生成、无研究所标准服装的图片、视频制作 |
| 图 | 由正本生成的图片 | 从多个系列中已刊载的图片中挑选并搬运（非新生成） |

两个仓库互不替代。角色的基准形象以 fruitfly-lab-expressions 为准，本仓库仅在查找偏离该基准的服装、画风或视频用图时使用。从 character_x_ai 取得的部分图片，其原件位于 fruitfly-lab-expressions 中，仅为注明出处而在 `prompt_source` 中记录了该仓库的提示词位置。

## 原则
1. **不新生成。** 所有图片均为原样搬运自下列仓库中已刊载的图片。
2. **不收录研究所标准服装。** 上述五种服装（包括 Haru仅穿薰衣草色连帽衫的情况）已逐张目视检查后排除。实验室场景等多人以研究所标准服装出现的图片也已排除。
3. **仅从指定仓库获取。** 不查看清单之外的仓库。缺少的内容不予补充，记录在 [TODO.md](TODO.md) 中。
4. **每张图片都附上生成所用的提示词**（`prompts/`）。原始请求文本的位置记录在 `catalog.csv` 的 `prompt_source` 中。
5. 尺度遵循项目通用尺度标准（至广播级别，所有人物均为成年人）。

## 取得来源（共3614张，2026-12-25）
| 仓库 | 张数 | 主要内容 |
|---|---|---|
| [drawing_lab_18](https://adminmrobo.github.io/drawing_lab_18/) | 426 | **GPT生成**的姿势·格斗·构图图片——道服、灰色运动服、勇者类服装、X1~X3紧身衣 |
| [fruitfly-lab-gpt-image-gallery](https://adminmrobo.github.io/fruitfly-lab-gpt-image-gallery/) | 1204 | 同一场景以四种方式绘制的图片——GPT制作版304张、本地300张、本地+画风300张、比例修正300张。Haru·西娅·茉雅·作画老师 |
| [drawing_lab_prompt_design_00](https://adminmrobo.github.io/drawing_lab_prompt_design_00/) | 568 | **用本地 Qwen-Image-2.1 生成**的拍摄结果镜头（西装·大衣·针织·连衣裙·服装等） |
| [drawing_lab_16](https://adminmrobo.github.io/drawing_lab_16/) | 380 | **用本地 Qwen-Image-2.1 生成**的接近写实的动画画廊（第6部53张·第7部222张）+ 第10部新画风105张（水彩·墨迹扫描风、耀眼光晕扩散风——包括作画老师）。仅替换人物，保留原图的姿势、服装和背景 |
| [ai_series_03](https://adminmrobo.github.io/ai_series_03/) | 52 | **用本地 Qwen-Image-2.1 生成**的游泳池泳装图32张（7-8 暴露指标测试卡）+ 7-7日常场景20张（大衣·针织·西装等，Haru·西娅·茉雅·作画老师） |
| [drawing_lab_local_qwen21](https://adminmrobo.github.io/drawing_lab_local_qwen21/) | 4 | **用本地 Qwen-Image-2.1 生成**的 Haru温泉胸像（替换参考图的辅助版本）。其余500余张为研究所标准服装，未收录 |
| [character_x_ai](https://github.com/adminmrobo/character_x_ai) | 196 | X1·X2·X3剪影动作与表情（包括闭眼帧）、工作服像素图（安全帽·防尘服·工作背心·西装） |
| [character_x_ai_classify](https://adminmrobo.github.io/character_x_ai_classify/) | 189 | 按参考图构图与画风重新绘制的图片 |
| [drawing_lab_11](https://adminmrobo.github.io/drawing_lab_11/) | 162 | 奇幻服装（Haru骑士、茉雅精灵、西娅长袍、作画老师枪术师、博士冒险家）、剪影与灰色方案 |
| [character_x_ai_generate](https://adminmrobo.github.io/character_x_ai_generate/) | 155 | 按参考图构图与画风重新绘制的图片 |
| [drawing_lab_15](https://adminmrobo.github.io/drawing_lab_15/) | 122 | 镜头角度试穿画廊（日常服试穿镜头） |
| [drawing_lab_12](https://adminmrobo.github.io/drawing_lab_12/) | 55 | 排除研究所服装的速写服装，衬衫·西装·大衣 |
| [structure_first_drawing_lab_01](https://adminmrobo.github.io/structure_first_drawing_lab_01/) | 34 | T恤·夹克·大衣等衣柜篇图片 |
| [drawing_lab_07](https://adminmrobo.github.io/drawing_lab_07/) | 27 | 无监督学习篇的日常服图片 |
| drawing_lab_01·02·03·04·06·08·09·13·17, adminmrobo-structure_first_drawing_lab, structure_first_drawing_lab_02 | 40 | 少量日常服、Haru温泉、眼睛放大 |

同一图片在多个仓库中存在时只收录一次。drawing_lab_05·10·14已查看但无对应图片。drawing_lab_16收录了本地生成的画廊275张（2026-12-17）和第10部105张（2026-12-18）。第1~5部正文图片为研究所标准服装，封面6张、m5_2a·b·g118·g263共10张为GPT生成，第10部童年篇15张（n10_k*）因不符合所有人物均为成年人的规则，fail/ 的18张为失败重试图片，均未收录。ai_series_03的7-8姿势测试卡192张、法庭场景、作画老师灰色衬衫场景为研究所标准服装；多镜头候选（x_o02bad·x_o13bad）及同一人物出现两次的x_t3也未收录。drawing_lab_13·14·17已重新查看，但无新增可收录图片（均为研究所标准服装）。

## 文件夹
```
images/<인물>/L0001.webp   인물 한 명 그림 (haru·sia·moa·teacher·doctor·x1·x2·x3)
images/group/              여러 명이 함께 나오는 그림
prompts/L0001.txt          그 그림을 만든 프롬프트
catalog.csv / catalog.json 번호·인물·화풍·쓰임·해시태그·분류 코드·그림 주소·원본 위치·그림 설명
taxonomy.json              분류 체계(인물 → 쓰임 → 화풍)와 갈래별 장수, 0장인 갈래 포함
index.html                 표정 라이브러리(fruitfly-lab-expressions)와 같은 디자인의 고르기 페이지
AGENTS.md / llms.txt       다른 AI가 이 라이브러리를 쓰는 법
tools/pick_refs.py         조건으로 참고 그림·프롬프트를 골라 작업 폴더를 만드는 스크립트
tools/build_taxonomy.py    catalog.json에서 분류 코드·해시태그·taxonomy.json을 다시 만드는 스크립트
tools/tags_vocab.json      해시태그 낱말 사전(동작·착장·소품·분위기)
TODO.md                    없어서 채우지 못한 것(앞으로 만들 목록)
```

## 分类体系与AI用机制（2026-12-16）
- **模型介绍卡片**：首页设有 Haru·西娅·茉雅·作画老师的卡片（人物颜色、三张拍立得照片、取自正本说明的一句话介绍、常用话题标签），以及博士·X1~X3·多人的小卡片。选择人物后，强调色会变为该人物的颜色，点击“🎲 随机抽一张”即可从该组中随机打开一张。代表三张照片来自 `taxonomy.json` 的 `cast`（正面为角色设计篇服装全身，背面为带背景的图片）。
- **页面**：点击最上方的现状表（人物 × 用途）中的数字，或在左侧树中选择人物 → 用途，再用画风按钮缩小范围。图片每组按12张显示，点击“更多”展开。0张的分类保留为“无”，以便显示空白处。
- **分类信息未重新判断。** 人物·画风·用途取自原始请求文本与原始页面说明，仅附加了机器用代码（见下方“已更正事项”）。
- **供其他AI使用**：规则与代码记录在 [AGENTS.md](AGENTS.md)中，执行如 `python3 tools/pick_refs.py --who moa --use outfit --style pixel --job out/moa` 即可生成包含参考图、原始提示词和 job.json 的工作文件夹。加上 `--remote` 则不下载仓库，直接从网页获取。

## 分类
**人物**（该人物单独出现的图片）：Haru 845 · 西娅 934 · 茉雅 914 · 作画老师 558 · 博士 88 · X1 37 · X2 30 · X3 32 · 多人 176

| 画风 | 张数 | | 用途 | 张数 |
|---|---|---|---|---|
| 赛璐珞·动画（基础） | 1752 | | 动作姿势 | 2662 |
| 接近写实的动画风 | 1035 | | 穿着 | 514 |
| 像素（16 位） | 230 | | 16:9 关键帧底图 | 212 |
| 半写实 | 568 | | 表情 | 183 |
| 网络漫画·线稿（黑白线画） | 19 | | 三视图·设定表 | 43 |
| 90年代魔法少女风 | 7 | |  |  |
| 水彩童话风（吉卜力风） | 3 | |  |  |

画风与用途依据提示词关键词、图片说明与尺寸自动分类。人物依据原始页面的图片说明及请求文本中的登场人物确定。

## 话题标签 (#动作 #服装 #道具 #氛围)
每张图片都附有动作·服装·道具·氛围话题标签。标签不是通过观察图片新判断的，而是**仅从图片说明（alt）与原始文件路径中出现的词语**提取的（词典 `tools/tags_vocab.json`）。说明以“参考R…”开头的图片仅沿用了参考图的构图并更换了服装与道具，因此只附加了动作·氛围标签。说明为空的图片没有标签。

| 轴 | 标签数 | 无标签的图片 |
|---|---|---|
| #动作 | 31 | 1358张 |
| #服装 | 25 | 1028张 |
| #道具 | 23 | 2682张 |
| #氛围 | 24 | 2206张 |

## 本地 Qwen-Image-2.1 标签（2026-12-17、12-18 追加）
- drawing_lab_16 画廊的275张（L0981~L1259）已标注 `engine: "qwen-image-2.1"`。在页面中，卡片上会显示 **LOCAL · Qwen 2.1** 标签，并可通过“🖥 仅显示本地 Qwen 2.1 生成的图片”按钮及“本地 Qwen 2.1 画廊”卡片集中查看（地址 `#engine=qwen-image-2.1`）。
- ai_series_03 7-8 泳装32张（L1260~L1291，2026-12-18）同样由本地 Qwen-Image-2.1（ComfyUI 2.1，RTX 5060 Ti）生成，因此也带有同样的标签。遵循仅在泳池场景中允许泳装的通用尺度标准，话题标签为 #泳装 #泳池 与 #站立·#行走。提示词原文位于 `specs/local_7-8_swim_jobs.jsonl`，运行时 `qwen_local.py` 追加了本地规则行。
- drawing_lab_16 第10部105张（L1292~L1396，2026-12-18）：提示词为 `build/p10.py` 中 `prompt()` 生成的实际执行文本。换人失败的3张（n10_13b·n10_25b·n10_25c）记录在 `qc` 中。
- ai_series_03 7-7 场景20张（L1397~L1416）：提示词为 `specs/local_7-7_jobs.jsonl` 原文。背景变为白色而消失的 x_h1b 1张记录在 `qc` 中。
- drawing_lab_local_qwen21 温泉4张（L1417~L1420）：提示词为 `local/p13_21/jobs.jsonl` 原文。
- 其余图片因无法确认使用何种工具生成，`engine` 留空（不予推测填写）。
- 本地一次质检中未通过的8张（g89·g185·g186·g199·g207·g220·g224·g253）按网站原样收录，并在 `qc` 中记录原因。`pick_refs.py` 默认排除这8张，加上 `--include-fail` 则会包含。
- 提示词为 drawing_lab_16 的 `build/gemini/jobs.jsonl` 原文。实际本地执行语句为 `build/make_local.py` 追加本地规则行后的文本。
- 该画廊图片的说明仅为“沿用所收到图片第N张的姿势、构图、服装与背景，仅替换人物”，因此没有话题标签。

## 2026-12-25 第二次追加——drawing_lab_18（L3193~L3618）
- 姿势·格斗篇的426张图片。全部由 GPT 生成，并附带了原始请求文本。说明（alt）是在请求文本的韩文说明基础上补充服装描述而成。
- 新建了话题标签 **#道服**。
- 与替身演员（汤·米奇·尚贤·俊瑞）或怪物一同出现的图片，人物加上“多人”，归入多人分类。
- 刻意画错的8张在 `qc` 中记录为“故意失败示例”。
- 排除的图片：博士穿衬衫·背心（研究所标准服装）的6张、仅有黑色剪影的4张、不含研究所成员的图片（替身演员·怪物设定图、怪物海报等）、以3D计算绘制的X1~X3与人体模型、骨架示意图。

## 2026-12-25 追加（L1421~L3192）
- 已加入 12-18 之后生成的 1772 张图。drawing_lab_prompt_design_00 568 张，fruitfly-lab-gpt-image-gallery 1204 张。
- GPT制作版标注了 `engine: "gpt-image"`，页面中会显示 **GPT** 标签。其余全部为本地 Qwen-Image-2.1。
- 说明（alt）是从每张图片的提示词（GPT制作版为场景卡）中姿势·服装·背景一行提取词语并译为韩文而成。可能与图片不完全一致。比例修正图片的提示词为其所基于的本地+画风文本。
- 画风：提示词设计00与本地图片依据提示词中的画风行划分，GPT制作版·本地+画风·比例修正依据画廊画风分组（G02·G10为赛璐珞，G03为半写实，其余为接近写实的动画风）进行划分。
- 排除的图片：西娅女仆装6张（研究所标准服装），学校教室或床铺场景及穿校服的低姿势等125张，以及双人场景中同一张图被重复收录的12张。
- 其中含有木偶形象一同绘制的1张（提示词设计00 527）在 `qc` 中记录为未通过。

## 2026-12-16 更正事项
character_x_ai_generate 和 character_x_ai_classify 按章节分文件夹，并重复使用相同的文件名（g3/g3_18、g4/g3_18 …）。最初收集时只按文件名配对说明和提示词，导致两个仓库的 344 张图配上了其他图片的说明、提示词、人物、画风和用途（Haru 分组里混入茉雅、西娅、博士的原因）。现已连同文件夹一起核对，用原始请求文本（`docs/image_requests/<folder>/…`）和原始页面的说明重新配对。
- 人物更正的图片147张（其中145张同时迁移了人物文件夹），画风更正的图片145张，用途更正的图片39张。
- 图片说明已替换为含有我们人物名称的原始页面说明，参考图说明单独存放于 `alt_ref` 中。
- X1~X3 像素图196张在原始数据集标签中记录了原始文件路径，并将其写入 `origin_path`（例如：`fruitfly-lab-expressions/images/3d/x1/pose_wave.webp`）。

## 无提示词的图片（124张）
- X1~X3 3D渲染84张：由 three.js 模型拍摄，因此没有提示词。
- X2·X3 脸部设定图2张：原始资料中无提示词。
- 其余38张：在原始仓库中未找到请求文本。
- 服装设定图4张（Haru·西娅·茉雅·博士的工厂服装设定图）因首张即为研究所正本服装而排除。

## 本地使用方法
- 人物面部请从本图库中选取与所需服装·画风接近的一张作为参考图附上。研究所标准服装的基础参考图不附加。
- 要延续同一套服装时，请同时使用同一原始组（例如：试穿镜头1·镜头2）。
- 提示词请以 `prompts/` 中的文本为基础，并追加本地规则（如禁止画面中出现文字等）后使用。

文 · Ahn Sangsun（M-Robo 公司 CEO）

---

<a id="ja"></a>

# 研究所メンバーのイメージライブラリ — ローカルLLM・映像制作用

ローカルの画像モデル（Qwen など）は参考画像の服をそのまま真似して描きます。研究所の衣装（ハルのパーカーと白衣、シアのメイド服とエプロン、モアのカーキのカーディガンとエプロン、作画先生のグレーの作業シャツ、博士の白衣とベスト）が入った基本の参考画を添えれば、別の服を指示しても研究所の衣装が再び出てきます。

このリポジトリは、その問題を解くために **すでに作った絵のうち研究所の衣装でないものだけ** を集めました。

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.vi.html) |
<!-- /i18n:langtable -->

## fruitfly-lab-expressionsとは別物です
| | [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/) | このリポジトリ |
|---|---|---|
| 収めるもの | 研究室メンバーの **正本**：研究所の衣装の設定シート・表情・動作・基準画 | 研究所の衣装 **ではない** 絵だけ |
| 用途 | キャラクターを同じ姿に保つ基準（GPT・Genspark・解説ページ） | ローカルLLMでの画像生成、研究所の衣装なしの絵、映像制作 |
| 図 | 正本から作った絵 | 複数のシリーズにすでに載った絵を選んで移したもの（新規作成なし） |

二つのリポジトリは互いに代わりにはなりません。キャラクターの基準の姿は fruitfly-lab-expressions に従い、このリポジトリはその基準から外れた衣装・画風・映像用の絵を探すときだけ使います。character_x_ai から持ってきた絵の一部は原本が fruitfly-lab-expressions にあるため、出典を示すためにそのリポジトリのプロンプトの位置を `prompt_source` に書いただけです。

## 原則
1. **新規には作りません。** すべての絵は下記のリポジトリに載っている絵をそのまま移したものです。
2. **研究所の衣装は入れません。** 上の五つの衣装（ハルはラベンダーのフードだけを着ている場合も含む）は目で一枚ずつ見て除きました。実験室の場面のように複数人が研究所の衣装で出てくる絵も除きました。
3. **決めたリポジトリからだけ取ります。** リスト外のリポジトリは見ません。ないものは埋めず、[TODO.md](TODO.md)に書きます。
4. **絵ごとに作ったプロンプトも一緒に置きます**（`prompts/`）。元のリクエスト文の位置は `catalog.csv` の `prompt_source` にあります。
5. 露出の度合いはプロジェクト共通の基準（放送レベルまで、すべての人物は成人）に従います。

## 取り込み元（全部で3614枚、2026-12-25）
| リポジトリ | 枚数 | 主に入っているもの |
|---|---|---|
| [drawing_lab_18](https://adminmrobo.github.io/drawing_lab_18/) | 426 | **GPTで作った** ポーズ・格闘・構図の絵 — 道着、グレーの運動着、勇者物の衣装、X1〜X3のタイツ |
| [fruitfly-lab-gpt-image-gallery](https://adminmrobo.github.io/fruitfly-lab-gpt-image-gallery/) | 1204 | 同じ場面を四つの方式で描いた絵 — GPT制作版304枚、ローカル300枚、ローカル + 画風300枚、比率補正300枚。ハル・シア・モア・作画先生 |
| [drawing_lab_prompt_design_00](https://adminmrobo.github.io/drawing_lab_prompt_design_00/) | 568 | **ローカルの Qwen-Image-2.1 で作った** 撮影結果のカット（スーツ・コート・ニット・ドレス・コスチュームなど） |
| [drawing_lab_16](https://adminmrobo.github.io/drawing_lab_16/) | 380 | **ローカルの Qwen-Image-2.1 で作った** 実写に近いアニメギャラリー（6部53枚・7部222枚）と10部の新しい画風105枚（水彩・インクのスキャン風、まぶしい光のにじみ風 — 作画先生を含む）。受け取った絵の姿勢・服・背景に人物だけを変えたもの |
| [ai_series_03](https://adminmrobo.github.io/ai_series_03/) | 52 | **ローカルの Qwen-Image-2.1 で作った** プールの水着の絵32枚（7-8の露出指標の試験紙）と7-7の日常場面20枚（コート・ニット・スーツなど。ハル・シア・モア・作画先生） |
| [drawing_lab_local_qwen21](https://adminmrobo.github.io/drawing_lab_local_qwen21/) | 4 | **ローカルの Qwen-Image-2.1 で作った** ハルの温泉バスト（参考画を変えた補助版）。残りの500枚余りは研究所の衣装なので入れていない |
| [character_x_ai](https://github.com/adminmrobo/character_x_ai) | 196 | X1・X2・X3のシルエットの動作・表情（目を閉じたフレームを含む）、作業服のピクセル画（安全帽・防塵服・作業ベスト・スーツ） |
| [character_x_ai_classify](https://adminmrobo.github.io/character_x_ai_classify/) | 189 | 参考画の構図・画風で描き直した絵 |
| [drawing_lab_11](https://adminmrobo.github.io/drawing_lab_11/) | 162 | ファンタジー衣装（ハルの騎士・モアの妖精・シアのローブ・作画先生の槍使い・博士の冒険者）、シルエット・グレーの試案 |
| [character_x_ai_generate](https://adminmrobo.github.io/character_x_ai_generate/) | 155 | 参考画の構図・画風で描き直した絵 |
| [drawing_lab_15](https://adminmrobo.github.io/drawing_lab_15/) | 122 | カメラアングルのフィッティングギャラリー（普段着のフィッティングカット） |
| [drawing_lab_12](https://adminmrobo.github.io/drawing_lab_12/) | 55 | 研究所の衣装を除いたクロッキーの着衣、シャツ・スーツ・コート |
| [structure_first_drawing_lab_01](https://adminmrobo.github.io/structure_first_drawing_lab_01/) | 34 | Tシャツ・ジャケット・コートなどのクローゼット編の絵 |
| [drawing_lab_07](https://adminmrobo.github.io/drawing_lab_07/) | 27 | 教師なし学習編の普段着の絵 |
| drawing_lab_01·02·03·04·06·08·09·13·17, adminmrobo-structure_first_drawing_lab, structure_first_drawing_lab_02 | 40 | 普段着の少数、ハルの温泉、目の拡大 |

同じ絵が複数のリポジトリにあれば一度だけ入れました。drawing_lab_05・10・14は見ましたが該当する絵はありませんでした。drawing_lab_16はローカルで作った275枚のギャラリー（2026-12-17）と10部の105枚（2026-12-18）を入れました。1〜5部の本文の絵は研究所の衣装なので、表紙6枚・m5_2a・b・g118・g263の10枚はGPTで作った絵なので、10部の子ども時代のまとまり15枚（n10_k*）はすべての人物が成人という規則に合わないので、fail/の18枚は失敗の再試行の絵なので入れませんでした。ai_series_03の7-8の姿勢試験紙192枚、法廷場面、作画先生のグレーのシャツ場面は研究所の衣装なので、複数コマの候補（x_o02bad・x_o13bad）や同じ人物が二度出たx_t3は入れませんでした。drawing_lab_13・14・17は再度見ましたが、新しく入れる絵はありませんでした（すべて研究所の衣装）。

## フォルダ
```
images/<인물>/L0001.webp   인물 한 명 그림 (haru·sia·moa·teacher·doctor·x1·x2·x3)
images/group/              여러 명이 함께 나오는 그림
prompts/L0001.txt          그 그림을 만든 프롬프트
catalog.csv / catalog.json 번호·인물·화풍·쓰임·해시태그·분류 코드·그림 주소·원본 위치·그림 설명
taxonomy.json              분류 체계(인물 → 쓰임 → 화풍)와 갈래별 장수, 0장인 갈래 포함
index.html                 표정 라이브러리(fruitfly-lab-expressions)와 같은 디자인의 고르기 페이지
AGENTS.md / llms.txt       다른 AI가 이 라이브러리를 쓰는 법
tools/pick_refs.py         조건으로 참고 그림·프롬프트를 골라 작업 폴더를 만드는 스크립트
tools/build_taxonomy.py    catalog.json에서 분류 코드·해시태그·taxonomy.json을 다시 만드는 스크립트
tools/tags_vocab.json      해시태그 낱말 사전(동작·착장·소품·분위기)
TODO.md                    없어서 채우지 못한 것(앞으로 만들 목록)
```

## 分類体系とAI用の仕掛け（2026-12-16）
- **モデル紹介カード**：最初の画面にハル・シア・モア・作画先生のカード（人物の色、ポラロイド三枚、正本の説明から取った一行紹介、よく出るハッシュタグ）と、博士・X1〜X3・複数人の小さなカードを置きます。人物を選ぶと強調色がその人物の色に変わり、「🎲 一枚引く」でその束からランダムに一枚開きます。代表の三枚は `taxonomy.json` の `cast`（表の一枚はキャラクターデザイン編のコスチューム全身、裏の一枚は背景ありの絵）です。
- **ページ**：一番上の現況表（人物 × 用途）で数字を押すか、左の木から人物 → 用途を選び、画風のボタンで絞り込みます。絵は束ごとに12枚ずつ見え、「もっと見る」で広げます。0枚の枝は「なし」のまま残し、空きが見えるようにしました。
- **分類情報は新たに判断していません。** 人物・画風・用途は元のリクエスト文と元のページの説明から取り、機械用のコードだけを付けました（下の「直したこと」を参照）。
- **他のAI用**：[AGENTS.md](AGENTS.md)に規則とコードを書きました。`python3 tools/pick_refs.py --who moa --use outfit --style pixel --job out/moa` のように選ぶと、参考画・元のプロンプト・job.jsonが入った作業フォルダができます。`--remote` を付けるとリポジトリを取得せず、ウェブから取ってきます。

## 分類
**人物**（その人物が一人で出ている絵）：ハル 845 · シア 934 · モア 914 · 作画先生 558 · 博士 88 · X1 37 · X2 30 · X3 32 · 複数人 176

| 画風 | 枚数 | | 用途 | 枚数 |
|---|---|---|---|---|
| セル・アニメ（基本） | 1752 | | 動作ポーズ | 2662 |
| 実写風アニメ | 1035 | | 衣装 | 514 |
| ピクセル（16ビット） | 230 | | 16:9キーフレームの背景 | 212 |
| 半実写 | 568 | | 表情 | 183 |
| ウェブトゥーン・ラインアート（白黒の線画） | 19 | | ターンアラウンド・設定シート | 43 |
| 90年代の魔法少女風 | 7 | |  |  |
| 水彩の童話風（ジブリ風） | 3 | |  |  |

画風と用途は、リクエスト文の語・絵の説明・サイズで自動分類しました。人物は元のページの絵の説明とリクエスト文の登場人物で決めました。

## ハッシュタグ（#動作 #衣装 #小物 #雰囲気）
絵ごとに動作・衣装・小物・雰囲気のハッシュタグを付けました。タグは絵を見て新たに判断せず、**絵の説明（alt）と元のファイルパスに出てくる語**からだけ抽出しました（語彙辞書 `tools/tags_vocab.json`）。説明が「参考 R…」で始まる絵は、参考画の構図だけを取って服・小物を変えて描いたものなので、動作・雰囲気だけを付けました。説明が空の絵にはタグがありません。

| 軸 | タグ数 | タグのない絵 |
|---|---|---|
| #動作 | 31 | 1358枚 |
| #衣装 | 25 | 1028枚 |
| #小物 | 23 | 2682枚 |
| #雰囲気 | 24 | 2206枚 |

## ローカル Qwen-Image-2.1 のラベル（2026-12-17、12-18 追加）
- drawing_lab_16 のギャラリー275枚（L0981〜L1259）には `engine: "qwen-image-2.1"` を書きました。ページではカードに **LOCAL · Qwen 2.1** のラベルが付き、「🖥 ローカルQwen 2.1で作った絵だけ」ボタンと「ローカルQwen 2.1ギャラリー」カードでまとめて見られます（アドレス `#engine=qwen-image-2.1`）。
- ai_series_03 の7-8 水着32枚（L1260〜L1291、2026-12-18）もローカルの Qwen-Image-2.1（ComfyUI 2.1、RTX 5060 Ti）で作った絵なので、同じラベルが付きます。プールの場面でだけ水着を許す共通の露出基準に従い、ハッシュタグは #水着 #プールと #座り・#歩き です。プロンプトの原文は `specs/local_7-8_swim_jobs.jsonl`、実行時に `qwen_local.py` がローカル規則の行を加えました。
- drawing_lab_16 の10部105枚（L1292〜L1396、2026-12-18）：プロンプトは `build/p10.py` の `prompt()` が作った実行文です。人物の置き換えに失敗した3枚（n10_13b・n10_25b・n10_25c）は `qc` に書きました。
- ai_series_03 の7-7 場面20枚（L1397〜L1416）：プロンプトは `specs/local_7-7_jobs.jsonl` の原文です。背景が白で消えた x_h1b の1枚は `qc` に書きました。
- drawing_lab_local_qwen21 の温泉4枚（L1417〜L1420）：プロンプトは `local/p13_21/jobs.jsonl` の原文です。
- 残りの絵は、どの道具で作ったか記録がないため `engine` を空欄にしました（推測して書いていません）。
- ローカルの一回目の検査で不合格になった8枚（g89・g185・g186・g199・g207・g220・g224・g253）は、サイトに載ったそのまま入れ、`qc` に理由を書きました。`pick_refs.py` は既定でこの8枚を除き、`--include-fail` を付けると入ります。
- プロンプトは drawing_lab_16 の `build/gemini/jobs.jsonl` の原文です。実際のローカル実行文は `build/make_local.py` がローカル規則の行を加えたものです。
- このギャラリーの絵の説明は「受け取った絵N番の姿勢・構図・服・背景そのまま、人物だけを変える」だけなので、ハッシュタグがありません。

## 2026-12-25 二回目の追加 — drawing_lab_18（L3193〜L3618）
- ポーズ・格闘編の絵426枚です。すべてGPTで作り、リクエスト文も一緒に入れました。説明（alt）はリクエスト文に書かれた韓国語の説明に服装だけを加えたものです。
- ハッシュタグ **#道着** を新しく作りました。
- 代役の俳優（タン・ミキ・サンヒョン・ジュンソ）やモンスターと一緒に出る絵は、人物に「複数人」を加えて複数人の枝に置きました。
- わざと間違えて描いた8枚は `qc` に「意図的な失敗例」と書きました。
- 除いた絵：博士がシャツ・ベスト姿（研究所の衣装）の6枚、黒いシルエットだけの4枚、研究所のメンバーがいない絵（代役の俳優・モンスターのシート、モンスターのポスターなど）、3Dで計算して描いたX1〜X3とマネキン、骨組みの図。

## 2026-12-25 追加（L1421〜L3192）
- 12-18以降に出た絵1772枚を入れました。drawing_lab_prompt_design_00が568枚、fruitfly-lab-gpt-image-galleryが1204枚です。
- GPT制作版には `engine: "gpt-image"` を書き、ページでは **GPT** のラベルが付きます。残りはすべてローカルの Qwen-Image-2.1 です。
- 説明（alt）は、絵ごとにプロンプト（GPT制作版は場面カード）の姿勢・服・背景の行から語を抜き出し、韓国語に訳したものです。絵と食い違うことがあります。比率補正の絵のプロンプトは、元になったローカル + 画風の文です。
- 画風：プロンプト設計00とローカルはプロンプトの画風の行で、GPT制作版・ローカル + 画風・比率補正はギャラリーの画風の束（G02・G10はセル、G03は半実写、残りは実写風アニメ）で分けました。
- 除いた絵：シアのメイド服6枚（研究所の衣装）、学校の教室や寝室の場面・制服姿の低い姿勢など125枚、二人の場面で同じ絵が二度入った12枚。
- 棒人間が一緒に描かれた1枚（プロンプト設計 00 527）は、`qc`に不合格と記録しました。

## 2026-12-16 直したこと
character_x_ai_generateとcharacter_x_ai_classifyは章ごとにフォルダーを分け、同じファイル名（g3/g3_18、g4/g3_18 …）を繰り返し使っています。最初に集めたときはファイル名だけで説明とプロンプトを組み合わせたため、2つのリポジトリの344枚に、別の絵の説明・プロンプト・人物・画風・用途が入っていました（ハルのグループにモア・シア・博士が混ざった原因）。フォルダーまで合わせ、元の依頼文（`docs/image_requests/<folder>/…`）と元のページの説明で組み合わせ直しました。
- 人物が変わった絵147枚（このうち145枚は人物のフォルダも移動）、画風が変わった絵145枚、用途が変わった絵39枚
- 絵の説明は、私たちの人物名が入った元のページの説明に置き換え、参考画の説明は `alt_ref` に別に置きました。
- X1〜X3のピクセル画196枚は、元のデータセットのラベルから元のファイルパスを `origin_path` に書きました（例：`fruitfly-lab-expressions/images/3d/x1/pose_wave.webp`）。

## プロンプトのない絵（124枚）
- X1〜X3の3Dレンダー84枚：three.jsのモデルを撮った絵なので、プロンプトがありません。
- X2・X3の顔シート2枚：元にプロンプトがありません。
- 残りの38枚：元のリポジトリでリクエスト文が見つかりませんでした。
- 衣装シート4枚（ハル・シア・モア・博士の工場の衣装シート）は、最初の絵が研究所の正本の衣装なので除きました。

## ローカルでの使い方
- 人物の顔は、このライブラリのうち希望の服・画風に近い一枚を参考画として添えます。研究所の衣装の基本画は添えません。
- 同じ服を続けて描くときは、同じ元の束（例：フィッティングカット1・カット2）を一緒に使います。
- プロンプトは `prompts/` の文を基にして、ローカル規則（絵の中の文字を防ぐなど）を加えて使います。

文 · Ahn Sangsun（(株)M-Robo 代表）

---

<a id="uz"></a>

# Tadqiqotxona oila a’zolari rasm kutubxonasi — mahalliy LLM va video yaratish uchun.

Mahalliy rasm modellari (Qwen va boshqalar) havola rasmdagi kiyimni aynan nusxalaydi. Laboratoriya kiyimi (Haruning kapyushonli futbolkasi va oq xalati, Sianing xizmatkor libosi va fartugi, Moaning kamel kardigani va fartugi, rassom ustozning kulrang ish ko‘ylagi, doktorning oq xalati va jileti) bo‘lgan asosiy havola rasm qo‘shilsa, boshqa kiyim so‘ralganda ham laboratoriya kiyimi qayta chiqadi.

Ushbu omborga bu muammoni hal qilish uchun **allaqachon yaratilgan rasmlardan tadqiqotxona kiyimi bo‘lmaganlari** to‘plangan.

## Til

Bu seriya koreys tilidagi asl nusxa va 6 ta chet tilidagi nashrda ko‘rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash katakchasi yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys tilidagi sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nashrga o‘tadi. Tarjima nashri manziliga kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shilsa, o‘sha tilda darhol ochiladi.
- Til nashri fayllari `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.vi.html) |
<!-- /i18n:langtable -->

## fruitfly-lab-expressions bilan aloqasi yo‘q
| | [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/) | Bu ombor |
|---|---|---|
| Nimani o‘z ichiga oladi | Tadqiqotxona oila a’zolarining **asl nusxasi**: tadqiqotxona kiyimlarining loyiha varaqlari, ifodalari, harakatlari va mezon rasmlari | Faqat tadqiqotxona kiyimi **bo‘lmagan** rasmlar |
| Foydalanish | Xarakterni bir xil ko‘rinishda saqlash uchun mezon (GPT, Genspark va izoh sahifalari) | Mahalliy LLM rasm yaratish, tadqiqotxona kiyimisiz rasmlar, video yaratish |
| Rasm | Asl nusxa asosida yaratilgan rasmlar | Bir nechta seriyada allaqachon joylashtirilgan rasmlardan tanlab ko‘chirilgan (yangisi yaratilmagan) |

Ikki ombor bir-birining o‘rnini bosmaydi. Xarakterning mezon ko‘rinishi fruitfly-lab-expressions ga tayanadi, bu ombor esa o‘sha mezondan chetga chiqqan kiyim, uslub va video rasmlarni topish uchungina ishlatiladi. character_x_ai dan olingan ba’zi rasmlarning asli fruitfly-lab-expressions da joylashgan; manba ko‘rsatish uchun o‘sha ombordagi prompt o‘rni `prompt_source` ustunida yozib qo‘yilgan, xolos.

## Tamoyil
1. **Yangisi yaratilmaydi.** Barcha rasmlar quyida ko‘rsatilgan omborlarda allaqachon joylashgan rasmlarni aynan ko‘chirilgan.
2. **Tadqiqotxona kiyimi qo‘shilmaydi.** Yuqoridagi besh xil kiyim (Haru faqat lavanda kapyushonli futbolkada bo‘lsa ham) ko‘z bilan bir-bir ko‘rib chiqilib chiqarib tashlangan. Laboratoriya sahnasi kabi bir nechta odam tadqiqotxona kiyimida chiqqan rasmlar ham chiqarilgan.
3. **Faqat belgilangan omborlardan olinadi.** Ro‘yxatda bo‘lmagan omborlar ko‘rib chiqilmaydi. Yo‘q narsa to‘ldirilmaydi, [TODO.md](TODO.md) da yoziladi.
4. **Har bir rasm yaratilgan prompt bilan birga saqlanadi** (`prompts/`). Asl so‘rov matni o‘rni `catalog.csv` dagi `prompt_source` ustunida.
5. Ochiqlik darajasi loyihaning umumiy mezoniga (efirga chiqadigan darajagacha, barcha odamlar kattalar) amal qiladi.

## Olingan manbalar (jami 3614 ta, 2026-12-25)
| Ombor | Soni | Asosan nimani o‘z ichiga oladi |
|---|---|---|
| [drawing_lab_18](https://adminmrobo.github.io/drawing_lab_18/) | 426 | **GPT bilan yaratilgan** poza, kurash va kadrlar — judo kimono (dobok), kulrang sport kiyimi, qahramon kostyumlari, X1~X3 taytlari |
| [fruitfly-lab-gpt-image-gallery](https://adminmrobo.github.io/fruitfly-lab-gpt-image-gallery/) | 1204 | Bir sahnani to‘rt usulda chizilgan rasmlar — GPT yaratgan 304 ta, mahalliy 300 ta, mahalliy + uslub 300 ta, nisbat to‘g‘rilangan 300 ta. Haru, Sia, Moa, rassom ustoz |
| [drawing_lab_prompt_design_00](https://adminmrobo.github.io/drawing_lab_prompt_design_00/) | 568 | **Mahalliy Qwen-Image-2.1 bilan yaratilgan** suratga olish kadrlari (kostyum, palto, trikotaj, ko‘ylak, kostyum-liboslar va boshqalar) |
| [drawing_lab_16](https://adminmrobo.github.io/drawing_lab_16/) | 380 | **Mahalliy Qwen-Image-2.1 bilan yaratilgan** haqiqatga yaqin anime galereyasi (6-qism 53 ta, 7-qism 222 ta) + 10-qismning yangi uslubidagi 105 ta rasm (akvarel, siyoh skanerlangan uslub, yorqin nur tarqalishi uslubi — rassom ustoz ham kiradi). Olingan rasmning pozasi, kiyimi va fonini saqlab, faqat odam almashtirilgan |
| [ai_series_03](https://adminmrobo.github.io/ai_series_03/) | 52 | **Mahalliy Qwen-Image-2.1 bilan yaratilgan** basseyn kiyimi rasmlari 32 ta (7-8 ochiqlik ko‘rsatkichi sinovi) + 7-7 kundalik sahna 20 ta (palto, triko, rasmiy kostyum va h.k., Haru, Sia, Moa, rassom ustoz) |
| [drawing_lab_local_qwen21](https://adminmrobo.github.io/drawing_lab_local_qwen21/) | 4 | **Mahalliy Qwen-Image-2.1 bilan yaratilgan** Haru issiq buloq bust rasmi (asl rasm almashtirilgan yordamchi nusxa). Qolgan 500 dan ortiq rasm tadqiqotxona kiyimida bo‘lgani uchun qo‘shilmagan |
| [character_x_ai](https://github.com/adminmrobo/character_x_ai) | 196 | X1·X2·X3 siluet harakatlari va ifodalari (ko‘zi yumuq kadrlar ham kiradi), ish kiyimi piksel rasmlari (xavfsizlik kaskasi, changga qarshi kostyum, ish jiletka, kostyum) |
| [character_x_ai_classify](https://adminmrobo.github.io/character_x_ai_classify/) | 189 | Mos keladigan rasm kompozitsiyasi va uslubi bilan qayta chizilgan rasmlar |
| [drawing_lab_11](https://adminmrobo.github.io/drawing_lab_11/) | 162 | Fantaziya kiyimi (Haru ritsar, Moa parivash, Sia roba, rassom ustoz nayzachi, doktor sarguzashtchi), siluet va kulrang variantlar |
| [character_x_ai_generate](https://adminmrobo.github.io/character_x_ai_generate/) | 155 | Mos keladigan rasm kompozitsiyasi va uslubi bilan qayta chizilgan rasmlar |
| [drawing_lab_15](https://adminmrobo.github.io/drawing_lab_15/) | 122 | Kamera burchagi bo‘yicha kiyim sinov galereyasi (kundalik kiyim sinov kadrlari) |
| [drawing_lab_12](https://adminmrobo.github.io/drawing_lab_12/) | 55 | Tadqiqotxona kiyimi olib tashlangan kroki liboslar, ko‘ylak, kostyum va palto |
| [structure_first_drawing_lab_01](https://adminmrobo.github.io/structure_first_drawing_lab_01/) | 34 | Futbolka, kurtka, palto va boshqalar — garderob bo‘limi rasmlari |
| [drawing_lab_07](https://adminmrobo.github.io/drawing_lab_07/) | 27 | Nazoratsiz o‘rganish bo‘limi uchun kundalik kiyim rasmlari |
| drawing_lab_01·02·03·04·06·08·09·13·17, adminmrobo-structure_first_drawing_lab, structure_first_drawing_lab_02 | 40 | Kundalik kiyimning bir qismi, Haruning issiq buloq rasmi, ko‘z yaqinlashtirilgan rasm |

Bir rasm bir nechta omborda bo‘lsa, bir marta kiritilgan. drawing_lab_05·10·14 ko‘rib chiqildi, lekin tegishli rasm topilmadi. drawing_lab_16 dan mahalliy yaratilgan galereyaning 275 ta rasmi (2026-12-17) va 10-qismning 105 ta rasmi (2026-12-18) kiritilgan. 1~5-qismdagi asosiy matn rasmlari tadqiqotxona kiyimida bo‘lgani uchun, muqova 6 ta rasm, m5_2a·b·g118·g263 dagi 10 ta rasm GPT bilan yaratilgani uchun, 10-qismning bolalik to‘plamidagi 15 ta rasm (n10_k*) barcha odamlar kattalar degan qoidaga to‘g‘ri kelmagani uchun, fail/ dagi 18 ta rasm esa muvaffaqiyatsiz urinish rasmlari bo‘lgani uchun kiritilmagan. ai_series_03 dagi 7-8 poza sinov varaqlari (192 ta), sud sahnasi va rassom ustozning kulrang ko‘ylakli sahnasi tadqiqotxona kiyimida bo‘lgani uchun, bir nechta kadr nomzodlari (x_o02bad·x_o13bad) va bir odam ikki marta chiqqan x_t3 kiritilmagan. drawing_lab_13·14·17 qayta ko‘rib chiqildi, lekin yangi kiritiladigan rasm yo‘q edi (hammasi tadqiqotxona kiyimida).

## Papka
```
images/<인물>/L0001.webp   인물 한 명 그림 (haru·sia·moa·teacher·doctor·x1·x2·x3)
images/group/              여러 명이 함께 나오는 그림
prompts/L0001.txt          그 그림을 만든 프롬프트
catalog.csv / catalog.json 번호·인물·화풍·쓰임·해시태그·분류 코드·그림 주소·원본 위치·그림 설명
taxonomy.json              분류 체계(인물 → 쓰임 → 화풍)와 갈래별 장수, 0장인 갈래 포함
index.html                 표정 라이브러리(fruitfly-lab-expressions)와 같은 디자인의 고르기 페이지
AGENTS.md / llms.txt       다른 AI가 이 라이브러리를 쓰는 법
tools/pick_refs.py         조건으로 참고 그림·프롬프트를 골라 작업 폴더를 만드는 스크립트
tools/build_taxonomy.py    catalog.json에서 분류 코드·해시태그·taxonomy.json을 다시 만드는 스크립트
tools/tags_vocab.json      해시태그 낱말 사전(동작·착장·소품·분위기)
TODO.md                    없어서 채우지 못한 것(앞으로 만들 목록)
```

## Tasniflash tizimi va AI uchun qurilma (2026-12-16)
- **Model tanishtiruv kartasi**: birinchi ekranda Haru, Sia, Moa, rassom ustoz kartalari (shaxs rangi, uchta polaroid, asl tavsifdan olingan bir qatorli tanishtiruv, tez-tez uchraydigan heshteglar) va doktor, X1–X3, bir nechta shaxs uchun kichik kartalar. Shaxsni tanlasangiz, ajratib ko‘rsatilgan rang o‘sha shaxs rangiga o‘zgaradi va '🎲 bittasini tasodifiy olish' o‘sha guruhdan bir rasmni tasodifiy ochadi. Uchta asosiy karta — `taxonomy.json` dagi `cast` (old varaq — personaj dizayni bo‘limidan kostyum to‘liq qad, orqa varaq — fonli rasm).
- **Sahifalar**: yuqoridagi joriy holat jadvalida (xarakter × ishlatilishi) raqamni bosing yoki chapdagi daraxtdan xarakter → ishlatilishni tanlang, uslub tugmalari bilan toraytiring. Rasmlar to‘plamlarda 12 tadan ko‘rinadi, 'Yana ko‘rsatish' bilan ochiladi. 0 ta bo‘lgan bo‘limlar 'yo‘q' deb qoldirilgan, shuning uchun bo‘sh joylar ko‘rinadi.
- **Tasniflash ma’lumoti yangidan baholanmagan.** Xarakter, uslub va ishlatilish asl so‘rov matnidan va asl sahifa tavsifidan olingan, faqat mashina uchun kod qo‘shilgan (pastdagi 'Tuzatilgan narsalar' ga qarang).
- **Boshqa AI uchun**: [AGENTS.md](AGENTS.md) da qoida va kod yozilgan. `python3 tools/pick_refs.py --who moa --use outfit --style pixel --job out/moa` kabi tanlansa, mos malumot rasmlari, asl prompt va job.json bo‘lgan ish papkasi yaratiladi. `--remote` qo‘shilsa, ombor yuklanmaydi, veb-saytdan olinadi.

## Tasniflash
**Shaxslar** (o‘sha shaxs yolg‘iz chiqqan rasmlar): Haru 845 · Sia 934 · Moa 914 · rassom ustoz 558 · doktor 88 · X1 37 · X2 30 · X3 32 · bir nechta 176

| Uslub | Soni | | Ishlatilishi | Soni |
|---|---|---|---|---|
| Sel·anime (asosiy) | 1752 | | Harakat pozasi | 2662 |
| Haqiqatga yaqin anime | 1035 | | Kiyim | 514 |
| Piksel (16-bit) | 230 | | 16:9 kalit kadr foni | 212 |
| Yarim haqiqiy | 568 | | Ifoda | 183 |
| Veb-komiks·chiziqli rasm (qora-oq chiziq) | 19 | | Aylanish·dizayn varaqi | 43 |
| 90-yillar sehrli qiz uslubi | 7 | |  |  |
| Akvarel ertak uslubi (Gibli uslubi) | 3 | |  |  |

Uslub va ishlatilish so‘z va rasm tavsifi, o‘lchami bo‘yicha avtomatik tasniflangan. Xarakter asl sahifadagi rasm tavsifi va so‘rovdagi personajlar bo‘yicha aniqlangan.

## Teglar (#harakat #kiyim #aksessuar #kayfiyat)
Har bir rasmga harakat, kiyim, aksessuar va kayfiyat teglari qo‘yilgan. Teglar rasmni ko‘rib yangidan baholanmagan, faqat **rasm tavsifi (alt) va asl fayl yo‘lidagi so‘zlar** dan olingan (so‘zlar lug‘ati `tools/tags_vocab.json`). Tavsifi '参考 R…' bilan boshlanadigan rasmlarda faqat malumot rasmining kompozitsiyasi olingan, kiyim va aksessuar almashtirilgan, shuning uchun faqat harakat va kayfiyat teglari qo‘yilgan. Tavsifi bo‘sh rasmlarda teg yo‘q.

| Teg o‘qi | Teglar soni | Tegsiz rasmlar |
|---|---|---|
| #harakat | 31 | 1358 ta rasm |
| #kiyim | 25 | 1028 ta rasm |
| #aksessuar | 23 | 2682 ta rasm |
| #kayfiyat | 24 | 2206 ta rasm |

## Mahalliy Qwen-Image-2.1 belgisi (2026-12-17, 12-18 qo‘shilgan)
- drawing_lab_16 galereyasining 275 ta rasmi (L0981~L1259) uchun `engine: "qwen-image-2.1"` yozilgan. Sahifada kartada **LOCAL · Qwen 2.1** belgisi chiqadi, '🖥 faqat mahalliy Qwen 2.1 bilan yaratilgan rasmlar' tugmasi va 'mahalliy Qwen 2.1 galereyasi' kartasi orqali yig‘ish mumkin (manzil `#engine=qwen-image-2.1`).
- ai_series_03 dagi 7-8 basseyn kostyumi 32 ta rasm (L1260~L1291, 2026-12-18) ham mahalliy Qwen-Image-2.1 (ComfyUI 2.1, RTX 5060 Ti) bilan yaratilgan, shuning uchun bir xil belgi qo‘yilgan. Basseyn sahnasidagina kostyumga ruxsat beradigan umumiy ochiqlik mezoni qo‘llangan, teglari #basseyn kostyumi #basseyn va #turish·#yurish. Asl matn `specs/local_7-8_swim_jobs.jsonl` da, ishga tushirilganda `qwen_local.py` mahalliy qoida qatorini qo‘shgan.
- drawing_lab_16 10-qismining 105 ta rasmi (L1292~L1396, 2026-12-18): prompt `build/p10.py` dagi `prompt()` tomonidan yaratilgan ishga tushirish matni. Odamni almashtirish muvaffaqiyatsiz bo‘lgan 3 ta rasm (n10_13b·n10_25b·n10_25c) `qc` da yozilgan.
- ai_series_03 7-7 sahnasi 20 ta rasm (L1397~L1416): prompt `specs/local_7-7_jobs.jsonl` dagi asl matn. Foni oq bo‘lib yo‘qolgan x_h1b 1 ta rasm `qc` da yozilgan.
- drawing_lab_local_qwen21 issiq buloq 4 ta rasm (L1417~L1420): prompt `local/p13_21/jobs.jsonl` dagi asl matn.
- Qolgan rasmlar qaysi vosita bilan yaratilganligi haqida yozuv yo‘qligi uchun `engine` bo‘sh qoldirilgan (taxmin qilib yozilmagan).
- Mahalliy bir martalik tekshiruvda yaroqsiz deb topilgan 8 ta rasm (g89·g185·g186·g199·g207·g220·g224·g253) saytda joylashgani kabi kiritilgan va sababi `qc` da yozilgan. `pick_refs.py` ularni sukut bo‘yicha chiqarib tashlaydi, `--include-fail` berilsa kiritadi.
- Prompt drawing_lab_16 dagi `build/gemini/jobs.jsonl` asl matni. Haqiqiy mahalliy ishga tushirish matni esa `build/make_local.py` mahalliy qoida qatorini qo‘shgan holda hosil qilgan.
- Bu galereya rasmlarining tavsifi faqat 'olingan N-rasmning pozasi, kompozitsiyasi, kiyimi va fonini saqlab, faqat odam almashtirilgan' degan matndan iborat, shuning uchun teg yo‘q.

## 2026-12-25 ikkinchi qo‘shilma — drawing_lab_18 (L3193~L3618)
- Poza va kurash bo‘limining 426 ta rasmi. Hammasi GPT bilan yaratilgan va so‘rov matni birga qo‘shilgan. Tavsif (alt) so‘rovda yozilgan o‘zbekcha tavsifga kiyim tavsifi qo‘shilgan holda olingan.
- **#judo kimono (dobok)** tegi yangidan yaratilgan.
- Dublyor aktyorlar (Tang, Miki, Sanghyon, Junseo) yoki damlar bilan chiqqan rasmlar xarakterga 'bir nechta odam' qo‘shilib, bir nechta odam to‘plamiga qo‘yilgan.
- Ataylab xato chizilgan 8 ta rasm `qc` da 'ataylab noto‘g‘ri namuna' deb yozilgan.
- Chiqarib tashlangan rasmlar: doktor ko‘ylak va jiletkada (tadqiqotxona kiyimi) bo‘lgan 6 ta, faqat qora siluetli 4 ta, tadqiqotxona oila a’zolari bo‘lmagan rasmlar (dublyor aktyorlar va damlar varaqlari, damlar posteri va boshqalar), 3D hisoblab chizilgan X1~X3 va manekenlar, skelet sxemalari.

## 2026-12-25 qo‘shilgan (L1421~L3192)
- 12-18 dan keyin chiqqan 1772 ta rasm qoʻshildi: drawing_lab_prompt_design_00 dan 568 ta, fruitfly-lab-gpt-image-gallery dan 1204 ta.
- GPT nusxasiga `engine: "gpt-image"` yozilgan va sahifada **GPT** belgisi chiqadi. Qolganlari hammasi mahalliy Qwen-Image-2.1.
- Tavsif (alt) har bir rasm uchun prompt (GPT nusxasida sahna kartasi) ichidagi poza, kiyim va fon qatoridan so‘zlar olinib o‘zbekchaga o‘girilgan. Rasm bilan mos kelmasligi mumkin. Nisbat tuzatilgan rasmlarning prompti asos bo‘lgan mahalliy + uslub matni.
- Uslub: prompt dizayni 00 va mahalliylar prompt ichidagi uslub qatoridan, GPT nusxasi·mahalliy + uslub·nisbat tuzatilganlari esa galereya uslub guruhlaridan (G02·G10 sel, G03 yarim haqiqiy, qolganlari haqiqatga yaqin anime) ajratilgan.
- Olib tashlangan rasmlar: Sianing xizmatkor libosi 6 ta (laboratoriya kiyimi), maktab sinfi yoki karavot sahnasi, forma kiygan past pozadagi 125 ta va ikki shaxsli sahnada bir rasm ikki marta kirgan 12 ta.
- Tayoqcha qo‘g‘irchoqlar birga chizilgan 1 ta rasm (prompt dizayni 00 527) `qc` da muvaffaqiyatsiz deb yozilgan.

## 2026-12-16 tuzatilganlar
character_x_ai_generate va character_x_ai_classify har bir bob uchun alohida jild ochadi va bir xil fayl nomlarini qayta ishlatadi (g3/g3_18, g4/g3_18 …). Dastlab yigʻishda tavsif va promptlar faqat fayl nomi boʻyicha moslangani uchun ikki repozitoriydagi 344 ta rasmga boshqa rasmning tavsifi, prompti, qahramoni, uslubi va qoʻllanishi yozilib qolgan edi (Haru guruhiga Moa, Sia va Doktor aralashib qolishining sababi). Endi ular jild ham hisobga olinib, asl soʻrov matnlari (`docs/image_requests/<folder>/…`) va asl sahifalardagi tavsiflar asosida qayta moslandi.
- Xarakteri o‘zgargan 147 ta rasm (shundan 145 tasining xarakter papkasi ham ko‘chirilgan), uslubi o‘zgargan 145 ta rasm, ishlatilishi o‘zgargan 39 ta rasm
- Rasm tavsifi bizning xarakter nomlarimizni o‘z ichiga olgan asl sahifa tavsifi bilan almashtirilgan, mos malumot rasmi tavsifi esa `alt_ref` da alohida saqlangan.
- X1~X3 piksel rasmlarining 196 tasi uchun asl dataset yorlig‘idan asl fayl yo‘li `origin_path` ga yozilgan (masalan, `fruitfly-lab-expressions/images/3d/x1/pose_wave.webp`).

## Prompti yo‘q rasmlar (124 ta)
- X1~X3 3D renderi 84 ta: three.js modelidan olingan rasmlar, shuning uchun prompti yo‘q.
- X2·X3 yuz varaqlari 2 ta: asl manbada prompt yo‘q.
- Qolgan 38 ta: asl omborda so‘rov matni topilmadi.
- Kiyim varaqlari 4 ta (Haru, Sia, Moa, doktorning zavod kiyim varaqlari) olib tashlandi, chunki birinchi rasm laboratoriyaning asosiy kiyimi edi.

## Mahalliy foydalanish
- Odam yuzi uchun bu omborning istalgan kiyim va uslubiga yaqin bitta rasm malumot rasmi sifatida qo‘shiladi. Tadqiqotxona kiyimining asosiy rasmi qo‘shilmaydi.
- Bir xil kiyimni davom ettirib chizish uchun bir xil asl to‘plam (masalan, kiyim sinovi 1·sinovi 2) birga ishlatiladi.
- Prompt `prompts/` dagi matn asosida, mahalliy qoidalar (rasmdagi yozuvlarni taqiqlash va boshqalar) qo‘shilgan holda ishlatiladi.

Matn · Ahn Sangsun (M-Robo kompaniyasi rahbari)

---

<a id="ru"></a>

# Библиотека изображений сотрудников лаборатории — для локальной LLM и создания видео.

Локальные модели генерации изображений (например, Qwen) копируют одежду с опорного изображения. Прикрепите базовое опорное изображение с нарядами лаборатории (худи Хару и белый халат, горничная-костюм и передник Сии, кардиган Моа и передник, серая рабочая рубашка Учительницы рисования, белый халат и жилет Доктора), и наряд лаборатории вернётся, даже если вы попросите другую одежду.

Этот репозиторий собирает **только уже созданные изображения, не относящиеся к наряду лаборатории**, чтобы решить эту проблему.

## Язык

Эту серию можно читать на корейском оригинале и на шести иностранных переводах.

- Выбрать можно в поле выбора языка 🌐 в верхнем меню или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если открыт адрес переводной версии, она открывается сразу.
- Добавьте к адресу `?lang=en`, например, чтобы сразу открыть нужный язык.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.vi.html) |
<!-- /i18n:langtable -->

## Этот репозиторий независим от fruitfly-lab-expressions.
| | [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/) | Этот репозиторий |
|---|---|---|
| Содержание | **Эталон** сотрудников лаборатории: дизайн-листы, выражения, движения и базовые изображения наряда лаборатории. | Только изображения, **не** относящиеся к наряду лаборатории. |
| Назначение | Эталон для сохранения облика персонажей (GPT, Genspark, страницы объяснений). | Генерация изображений локальной LLM, изображения без наряда лаборатории, создание видео. |
| Рисунок | Созданное по эталону | Отобранные из уже опубликованных в нескольких сериях (ничего не создавалось заново). |

Эти два репозитория не заменяют друг друга. Эталонный облик персонажей следует из fruitfly-lab-expressions, а этот репозиторий используется только для поиска нарядов, стилей и видеоизображений, отклоняющихся от эталона. Часть изображений из character_x_ai имеет оригинал в fruitfly-lab-expressions; для указания источника в `prompt_source` записано только место запроса в том репозитории.

## Принципы
1. **Ничего не создаётся заново.** Все изображения перенесены из репозиториев ниже без изменений.
2. **Наряд лаборатории не включается.** Пять нарядов из списка выше (в том числе лавандовая толстовка Хару) были отсмотрены по одному и исключены. Изображения, где несколько человек в наряде лаборатории, как в лабораторных сценах, тоже исключены.
3. **Берём только из заданных репозиториев.** Репозитории вне списка не просматриваются. Чего нет, не заполняется; такие случаи записываются в [TODO.md](TODO.md).
4. **Для каждого изображения хранится созданный промпт** (`prompts/`). Место исходного запроса указано в `prompt_source` файла `catalog.csv`.
5. Уровень откровенности соответствует общему для проекта (до уровня телевидения, все персонажи — взрослые).

## Откуда взяты (всего 3614 изображений, 2026-12-25)
| Репозиторий | Количество | Основное содержание |
|---|---|---|
| [drawing_lab_18](https://adminmrobo.github.io/drawing_lab_18/) | 426 | **Созданные GPT** позы, сцены боя и композиции — дожо, серые спортивные костюмы, наряды героев, комбинезоны X1–X3. |
| [fruitfly-lab-gpt-image-gallery](https://adminmrobo.github.io/fruitfly-lab-gpt-image-gallery/) | 1204 | Одна и та же сцена, нарисованная четырьмя способами — версия GPT, 304 изображения; локальная, 300; локальная + стиль, 300; коррекция пропорций, 300. Хару·Сия·Моа·Учительница рисования |
| [drawing_lab_prompt_design_00](https://adminmrobo.github.io/drawing_lab_prompt_design_00/) | 568 | Кадры, **созданные локально Qwen-Image-2.1** (костюмы, пальто, вязаные, платья, наряды и т.д.). |
| [drawing_lab_16](https://adminmrobo.github.io/drawing_lab_16/) | 380 | Галерея аниме-изображений, близких к фотореализму, **созданных локальной моделью Qwen-Image-2.1** (часть 6, 53 изображения; часть 7, 222 изображения), плюс 105 изображений нового стиля части 10 (акварель, стиль скана тушью, стиль ослепительного света — включая Учительницу рисования). Меняется только персонаж, поза, одежда и фон берутся с исходного изображения. |
| [ai_series_03](https://adminmrobo.github.io/ai_series_03/) | 52 | Изображения в купальниках для бассейна, **созданные локальной моделью Qwen-Image-2.1** (32 изображения — пробный набор для проверки показателя обнажённости 7-8), и 20 бытовых сцен 7-7 (пальто, трикотаж, костюм и др.; Хару·Сия·Моа·Учительница рисования) |
| [drawing_lab_local_qwen21](https://adminmrobo.github.io/drawing_lab_local_qwen21/) | 4 | **Созданные локально Qwen-Image-2.1** бюсты Хару в онсэне (вспомогательная версия с заменой референсного изображения). Остальные ~500 изображений в наряде лаборатории не включены. |
| [character_x_ai](https://github.com/adminmrobo/character_x_ai) | 196 | Движения и выражения силуэтов X1, X2, X3 (включая кадр с закрытыми глазами), пиксельные рисунки рабочей одежды (каска, защитный костюм, рабочий жилет, деловой костюм). |
| [character_x_ai_classify](https://adminmrobo.github.io/character_x_ai_classify/) | 189 | Перерисовано по композиции и стилю референсного изображения. |
| [drawing_lab_11](https://adminmrobo.github.io/drawing_lab_11/) | 162 | Фэнтези-одежда (рыцарь Хару, фея Моа, мантия Сии, копейщица Учительница рисования, авантюрист Доктор), силуэты, серые эскизы |
| [character_x_ai_generate](https://adminmrobo.github.io/character_x_ai_generate/) | 155 | Перерисовано по композиции и стилю референсного изображения. |
| [drawing_lab_15](https://adminmrobo.github.io/drawing_lab_15/) | 122 | Галерея ракурсов камеры (примерка повседневной одежды). |
| [drawing_lab_12](https://adminmrobo.github.io/drawing_lab_12/) | 55 | Наброски нарядов без нарядов лаборатории, рубашки, костюмы, пальто. |
| [structure_first_drawing_lab_01](https://adminmrobo.github.io/structure_first_drawing_lab_01/) | 34 | Гардероб: футболки, куртки, пальто и т.д. |
| [drawing_lab_07](https://adminmrobo.github.io/drawing_lab_07/) | 27 | Повседневные изображения из раздела обучения без учителя. |
| drawing_lab_01·02·03·04·06·08·09·13·17, adminmrobo-structure_first_drawing_lab, structure_first_drawing_lab_02 | 40 | Немного повседневной одежды, онсэн Хару, увеличенный глаз. |

Одна и та же картинка, хранившаяся в нескольких репозиториях, включена один раз. drawing_lab_05, 10 и 14 просмотрены, но подходящих картинок там не было. Из drawing_lab_16 включены 275 локальных галерейных изображений (2026-12-17) и 105 из 10-й части (2026-12-18). Картинки основного текста частей 1–5 — это одежда лаборатории, поэтому не включены. Шесть обложек, m5_2a, b, g118 и g263 (10 изображений) созданы GPT, поэтому тоже не включены. 15 изображений детства из 10-й части (n10_k*) не соответствуют правилу, по которому все персонажи взрослые, поэтому не включены. 18 изображений из fail/ — это повторные попытки после неудачи, их тоже не включаем. Из ai_series_03 не включены 192 тестовых листа с позами 7–8, сцена суда и сцена с серой рубашкой Учительницы рисования, так как это одежда лаборатории. Также не включены несколько кандидатов кадров (x_o02bad, x_o13bad) и x_t3, где один и тот же персонаж появляется дважды. drawing_lab_13, 14 и 17 пересмотрены, но новых подходящих картинок там нет (все в одежде лаборатории).

## Папка
```
images/<인물>/L0001.webp   인물 한 명 그림 (haru·sia·moa·teacher·doctor·x1·x2·x3)
images/group/              여러 명이 함께 나오는 그림
prompts/L0001.txt          그 그림을 만든 프롬프트
catalog.csv / catalog.json 번호·인물·화풍·쓰임·해시태그·분류 코드·그림 주소·원본 위치·그림 설명
taxonomy.json              분류 체계(인물 → 쓰임 → 화풍)와 갈래별 장수, 0장인 갈래 포함
index.html                 표정 라이브러리(fruitfly-lab-expressions)와 같은 디자인의 고르기 페이지
AGENTS.md / llms.txt       다른 AI가 이 라이브러리를 쓰는 법
tools/pick_refs.py         조건으로 참고 그림·프롬프트를 골라 작업 폴더를 만드는 스크립트
tools/build_taxonomy.py    catalog.json에서 분류 코드·해시태그·taxonomy.json을 다시 만드는 스크립트
tools/tags_vocab.json      해시태그 낱말 사전(동작·착장·소품·분위기)
TODO.md                    없어서 채우지 못한 것(앞으로 만들 목록)
```

## Классификация и механизмы для ИИ (2026-12-16)
- **Карточки моделей**: на первом экране — карточки Хару, Сии, Моа и Учительницы рисования (цвет персонажа, три полароида, одна строка описания из канонического описания и часто встречающиеся хэштеги), а также маленькие карточки Доктора, X1–X3 и «несколько человек». При выборе персонажа акцентный цвет меняется на цвет этого персонажа, и кнопка «🎲 Открыть одну картинку» случайно открывает одно изображение из этой группы. Три репрезентативных изображения берутся из `cast` в `taxonomy.json` (передняя — полный рост в костюме из раздела дизайна персонажей, задняя — с фоном).
- **Страницы**: нажмите число в верхней сводной таблице (персонаж × назначение) или выберите персонажа → назначение в левом дереве, а кнопками стиля сузьте выборку. Изображения показываются по 12 в группе; «Показать ещё» раскрывает остальные. Пустые категории оставлены с пометкой «нет», чтобы было видно пустые места.
- **Информацию о классификации заново не определяли.** Персонажи, стили и назначения взяты из исходных запросов и описаний страниц; добавлен только машинный код (см. «Что исправлено» ниже).
- **Для других ИИ**: правила и код описаны в [AGENTS.md](AGENTS.md). Команда вида `python3 tools/pick_refs.py --who moa --use outfit --style pixel --job out/moa` создаёт рабочую папку с референсными изображениями, исходными промптами и job.json. Добавьте `--remote`, чтобы брать из веба, а не скачивать репозиторий.

## Классификация
**Персонажи** (картинки, где персонаж один): Хару 845 · Сия 934 · Моа 914 · Учительница рисования 558 · Доктор 88 · X1 37 · X2 30 · X3 32 · несколько человек 176

| Стиль | Количество | | Назначение | Количество |
|---|---|---|---|---|
| Cel/аниме (базовый) | 1752 | | Поза и движение | 2662 |
| Аниме с фотоэффектом | 1035 | | Наряд | 514 |
| Пиксель (16 бит) | 230 | | Фон для ключевого кадра 16:9 | 212 |
| Полуреализм | 568 | | Выражения лица | 183 |
| Вебтун/линейный рисунок (чёрно-белый) | 19 | | Дизайн-лист в повороте | 43 |
| Магическая девушка 90-х | 7 | |  |  |
| Акварельная сказочная (в стиле Гибли) | 3 | |  |  |

Стиль и назначение определены автоматически по ключевым словам запроса, описаниям изображений и размеру. Персонажи определены по описанию изображения на исходной странице и персонажам из запроса.

## Хэштеги (#движение #наряд #реквизит #атмосфера)
Каждому изображению добавлены хэштеги движения, наряда, реквизита и атмосферы. Теги не определялись по изображению заново — извлечены только **слова из описания (alt) и пути исходного файла** (словарь слов `tools/tags_vocab.json`). Для изображений, описание которых начинается с «референс R…», взяты только композиции референсного изображения, одежда и реквизит изменены — поэтому добавлены только движение и атмосфера. У изображений без описания тегов нет.

| Ось | Число тегов | Изображения без тегов |
|---|---|---|
| #движение | 31 | 1358 изображений |
| #наряд | 25 | 1028 изображений |
| #реквизит | 23 | 2682 изображения |
| #атмосфера | 24 | 2206 изображений |

## Метки локальной Qwen-Image-2.1 (добавлены 2026-12-17 и 12-18)
- Для 275 галерейных изображений drawing_lab_16 (L0981–L1259) указано `engine: "qwen-image-2.1"`. На странице на карточке стоит метка **LOCAL · Qwen 2.1**; их можно собрать кнопкой «🖥 Только изображения, созданные локально Qwen 2.1» и карточкой «Галерея локального Qwen 2.1» (адрес `#engine=qwen-image-2.1`).
- 32 купальника из ai_series_03 7-8 (L1260–L1291, 2026-12-18) тоже созданы локально Qwen-Image-2.1 (ComfyUI 2.1, RTX 5060 Ti), поэтому получили ту же метку. Соблюдено общее правило откровенности: купальники разрешены только в сценах бассейна. Хэштеги: #купальник #бассейн и #стоять·#идти. Исходные промпты — `specs/local_7-8_swim_jobs.jsonl`; при запуске `qwen_local.py` добавлял строку локальных правил.
- 105 изображений части 10 drawing_lab_16 (L1292–L1396, 2026-12-18): промпт — выполненная строка из `prompt()` в `build/p10.py`. Для 3 изображений, где замена персонажа не удалась (n10_13b, n10_25b, n10_25c), причина записана в `qc`.
- 20 изображений сцен 7-7 из ai_series_03 (L1397–L1416): промпт — исходный текст из `specs/local_7-7_jobs.jsonl`. Для одного изображения x_h1b, где фон стал белым, причина записана в `qc`.
- 4 изображения онсэна из drawing_lab_local_qwen21 (L1417–L1420): промпт — исходный текст из `local/p13_21/jobs.jsonl`.
- Для остальных изображений нет записи, каким инструментом они созданы, поэтому `engine` оставлен пустым (не угадывалось).
- 8 изображений, не прошедших проверку локального результата (g89, g185, g186, g199, g207, g220, g224, g253), включены в том виде, как опубликованы на сайте, а причина записана в `qc`. По умолчанию `pick_refs.py` их не выдаёт, а с `--include-fail` выдаёт.
- Промпт — исходный текст `build/gemini/jobs.jsonl` из drawing_lab_16. Фактическая строка для локального запуска — та, которую `build/make_local.py` дополнил строкой локальных правил.
- Описания этих изображений гласят только «сохранить позу, композицию, одежду и фон полученного изображения N, менять только персонажа», поэтому хэштегов нет.

## Второе добавление 2026-12-25 — drawing_lab_18 (L3193–L3618)
- 426 изображений поз и боя. Все созданы GPT, запросы приложены. Описания (alt) — это русские описания из запросов с добавлением наряда.
- Для него создан новый хэштег **#дожо**.
- Изображения, где вместе с дублёрами (Тан, Мики, Санхён, Чжунсо) или монстрами, отнесены к «нескольким персонажам» в дополнение к персонажу.
- 8 намеренно неверно нарисованных изображений записаны в `qc` как «пример намеренного провала».
- Исключены: 6 изображений, где доктор в рубашке и жилете (наряд лаборатории); 4 изображения только чёрным силуэтом; изображения без сотрудников лаборатории (листы дублёров и монстров, плакаты монстров и т.д.); X1–X3 и манекены, нарисованные в 3D; схемы скелетов.

## Добавлено 2026-12-25 (L1421–L3192)
- Добавлено 1772 изображения, появившихся после 12-18: 568 из drawing_lab_prompt_design_00 и 1204 из fruitfly-lab-gpt-image-gallery.
- Для созданных GPT указано `engine: "gpt-image"`, на странице стоит метка **GPT**. Остальные — все локальные Qwen-Image-2.1.
- Описание (alt) каждого изображения составлено переводом на русский слов из строк позы, одежды и фона промпта (для созданных GPT — карточки сцены). Может не совпадать с изображением. Промптом для изображений с коррекцией пропорций служит исходная строка локального + стилевого промпта.
- Стиль: для prompt_design_00 и локальных — по строке стиля в промпте; для созданных GPT, локального + стиля и коррекции пропорций — по группам стилей галереи (G02, G10 — cel, G03 — полуреализм, остальные — аниме с фотоэффектом).
- Исключены: 6 изображений наряда горничной Сии (наряд лаборатории); 125 изображений в школьном классе, спальне или в низких позах в школьной форме; 12 изображений, где одно и то же вошло в сцену с двумя людьми дважды.
- Одно изображение с нарисованной палочковой фигурой (prompt_design_00 527) записано в `qc` как неудачное.

## Исправления от 2026-12-16
В character_x_ai_generate и character_x_ai_classify для каждой главы есть своя папка, а имена файлов повторяются (g3/g3_18, g4/g3_18 …). При первом сборе описания и промпты сопоставлялись только по имени файла, поэтому 344 изображения из двух репозиториев получили описание, промпт, персонажа, стиль и назначение другого изображения (из-за этого в группу Хару попали Моа, Сия и Доктор). Теперь они сопоставлены заново с учётом папки: по исходным текстам запросов (`docs/image_requests/<folder>/…`) и описаниям на исходных страницах.
- Изображения с изменённым персонажем — 147 (из них 145 переведены и в папку персонажа), с изменённым стилем — 145, с изменённым назначением — 39.
- Описания изображений заменены на описания исходных страниц с именами наших персонажей; описания референсных изображений вынесены отдельно в `alt_ref`.
- Для 196 пиксельных изображений X1–X3 исходный путь файла из метки исходного набора данных записан в `origin_path` (например, `fruitfly-lab-expressions/images/3d/x1/pose_wave.webp`).

## Изображения без промпта (124)
- 84 рендера X1–X3 в 3D: сняты с модели three.js, поэтому промпта нет.
- 2 листа лиц X2 и X3: в исходнике промпта нет.
- Остальные 38: исходный запрос не найден в исходном репозитории.
- 4 листа нарядов (фабричные наряды Хару, Сии, Моа, доктора) исключены, так как первое изображение — эталонный наряд лаборатории.

## Как использовать локально
- Для лица персонажа прикрепите одно изображение из этой библиотеки, ближайшее к нужной одежде и стилю. Базовые изображения наряда лаборатории не прикрепляйте.
- Чтобы одинаковая одежда повторялась, используйте одну и ту же исходную группу (например, примерка 1 и 2).
- Промпт берётся из текста в `prompts/` с добавлением локальных правил (например, блокировки текста на изображении).

Текст — Ahn Sangsun (генеральный директор M-Robo)

---

<a id="vi"></a>

# Thư viện hình ảnh thành viên phòng nghiên cứu — dành cho LLM cục bộ và sản xuất video

Mô hình tranh cục bộ (như Qwen) sẽ bám theo quần áo trong ảnh tham chiếu. Khi đính kèm ảnh tham chiếu cơ bản có trang phục của viện (áo hoodie và blouse trắng của Haru, đồ hầu gái và tạp dề của Sia, cardigan camel và tạp dề của Moa, áo sơ mi công việc xám của Cô giáo vẽ, blouse trắng và gi lê của Tiến sĩ), trang phục viện sẽ xuất hiện lại dù bạn yêu cầu đồ khác.

Kho này gom **chỉ những tranh đã tạo mà KHÔNG mặc trang phục của phòng nghiên cứu** để giải quyết vấn đề đó.

## Ngôn ngữ

Loạt này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/index.vi.html) |
<!-- /i18n:langtable -->

## Tách biệt với fruitfly-lab-expressions
| | [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/) | Kho này |
|---|---|---|
| Chứa gì | **Bản chuẩn** của các thành viên phòng nghiên cứu: bảng thiết lập trang phục, biểu cảm, động tác và tranh chuẩn của phòng nghiên cứu | Chỉ những tranh **không** mặc trang phục phòng nghiên cứu |
| Mục đích | Làm chuẩn giữ nhân vật đồng nhất (GPT, Genspark, trang giải thích) | Vẽ tranh bằng LLM cục bộ, tranh không mặc trang phục phòng nghiên cứu, sản xuất video |
| Hình | Tranh tạo từ bản chuẩn | Chọn và chuyển các tranh đã đăng trong nhiều loạt (không tạo mới) |

Hai kho không thay thế nhau. Mẫu chuẩn của nhân vật theo fruitfly-lab-expressions, kho này chỉ dùng khi cần tìm trang phục, phong cách hoặc tranh cho video nằm ngoài chuẩn đó. Một số tranh lấy từ character_x_ai có bản gốc nằm trong fruitfly-lab-expressions, nên chỉ ghi vị trí prompt của kho đó trong `prompt_source` để nêu nguồn.

## Nguyên tắc
1. **Không tạo mới.** Mọi tranh đều là tranh đã có trong các kho dưới đây, được chuyển nguyên trạng.
2. **Không đưa trang phục phòng nghiên cứu vào.** Năm loại trang phục nêu trên (kể cả việc Haru chỉ mặc áo hoodie lavender) đã được xem từng tranh và loại bỏ. Các tranh có nhiều người mặc trang phục phòng nghiên cứu như cảnh phòng thí nghiệm cũng bị loại.
3. **Chỉ lấy từ các kho đã định.** Không xem kho ngoài danh sách. Phần nào thiếu thì không lấp đầy mà ghi vào [TODO.md](TODO.md).
4. **Mỗi tranh đều kèm prompt đã dùng** (`prompts/`). Vị trí yêu cầu gốc nằm trong `prompt_source` của `catalog.csv`.
5. Mức độ nội dung tuân theo tiêu chuẩn chung của dự án (đến mức phát sóng, mọi nhân vật đều là người lớn).

## Nguồn lấy (tổng 3614 tranh, 2026-12-25)
| Kho | Số tranh | Nội dung chính |
|---|---|---|
| [drawing_lab_18](https://adminmrobo.github.io/drawing_lab_18/) | 426 | Tranh tạo bằng **GPT** về tư thế, chiến đấu, bố cục — đồ võ, đồ tập xám, trang phục anh hùng, bó sát X1~X3 |
| [fruitfly-lab-gpt-image-gallery](https://adminmrobo.github.io/fruitfly-lab-gpt-image-gallery/) | 1204 | Cùng một cảnh vẽ theo bốn cách — 304 tranh bản GPT, 300 tranh cục bộ, 300 tranh cục bộ + phong cách họa, 300 tranh hiệu chỉnh tỉ lệ. Haru·Sia·Moa·Cô giáo vẽ |
| [drawing_lab_prompt_design_00](https://adminmrobo.github.io/drawing_lab_prompt_design_00/) | 568 | Ảnh chụp cảnh **tạo bằng Qwen-Image-2.1 cục bộ** (vest, áo khoác, áo len, váy, cosplay v.v.) |
| [drawing_lab_16](https://adminmrobo.github.io/drawing_lab_16/) | 380 | Gallery anime gần như ảnh thật **tạo bằng Qwen-Image-2.1 cục bộ** (chương 6 có 53 tranh·chương 7 có 222 tranh) cộng 105 tranh phong cách mới chương 10 (màu nước·mực quét, hiệu ứng ánh sáng chói — có Cô giáo vẽ). Chỉ đổi nhân vật, giữ dáng·trang phục·nền của tranh gốc |
| [ai_series_03](https://adminmrobo.github.io/ai_series_03/) | 52 | **Tạo bằng Qwen-Image-2.1 cục bộ**: 32 tranh đồ bơi bể bơi (bảng thử chỉ số lộ thân ở 7-8) và 20 tranh cảnh đời thường 7-7 (áo khoác, len, đồ công sở, v.v.; Haru·Sia·Moa·Cô giáo vẽ) |
| [drawing_lab_local_qwen21](https://adminmrobo.github.io/drawing_lab_local_qwen21/) | 4 | Ảnh bán thân Haru ở suối nước nóng **tạo bằng Qwen-Image-2.1 cục bộ** (bản phụ thay đổi từ tranh tham chiếu). Hơn 500 tranh còn lại là trang phục phòng nghiên cứu nên không đưa vào |
| [character_x_ai](https://github.com/adminmrobo/character_x_ai) | 196 | Tư thế và biểu cảm dạng hình bóng X1·X2·X3 (kể cả khung mắt nhắm), tranh pixel đồ bảo hộ (mũ bảo hộ, đồ chống bụi, áo gi-lê bảo hộ, vest) |
| [character_x_ai_classify](https://adminmrobo.github.io/character_x_ai_classify/) | 189 | Tranh vẽ lại theo bố cục và phong cách của ảnh tham chiếu |
| [drawing_lab_11](https://adminmrobo.github.io/drawing_lab_11/) | 162 | Trang phục giả tưởng (kỵ sĩ Haru, tiên Moa, áo choàng Sia, lính giáo Cô giáo vẽ, nhà thám hiểm Tiến sĩ), bản phác thảo hình dáng·xám |
| [character_x_ai_generate](https://adminmrobo.github.io/character_x_ai_generate/) | 155 | Tranh vẽ lại theo bố cục và phong cách của ảnh tham chiếu |
| [drawing_lab_15](https://adminmrobo.github.io/drawing_lab_15/) | 122 | Gallery thử trang phục theo góc máy (ảnh thử đồ thường ngày) |
| [drawing_lab_12](https://adminmrobo.github.io/drawing_lab_12/) | 55 | Phác họa trang phục không có trang phục phòng nghiên cứu, sơ mi, vest, áo khoác |
| [structure_first_drawing_lab_01](https://adminmrobo.github.io/structure_first_drawing_lab_01/) | 34 | Tranh trang phục tủ đồ như áo thun, áo khoác, áo choàng v.v. |
| [drawing_lab_07](https://adminmrobo.github.io/drawing_lab_07/) | 27 | Tranh trang phục thường ngày cho phần học không giám sát |
| drawing_lab_01·02·03·04·06·08·09·13·17, adminmrobo-structure_first_drawing_lab, structure_first_drawing_lab_02 | 40 | Ít tranh thường ngày, suối nước nóng của Haru, phóng to đôi mắt |

Cùng một tranh có ở nhiều kho lưu trữ thì chỉ đưa vào một lần. drawing_lab_05·10·14 đã xem nhưng không có tranh cần thiết. drawing_lab_16 đã đưa vào 275 tranh gallery tạo cục bộ (2026-12-17) và 105 tranh chương 10 (2026-12-18). Không đưa vào tranh minh họa trong chương 1–5 vì đó là trang phục của viện, 6 tranh bìa·10 tranh m5_2a·b·g118·g263 vì là tranh tạo bằng GPT, 15 tranh nhóm tuổi thơ chương 10 (n10_k*) vì không phù hợp quy tắc mọi nhân vật đều trưởng thành, và 18 tranh trong fail/ vì là tranh thử lại sau thất bại. Không đưa vào 192 bảng thử tư thế 7-8 của ai_series_03, cảnh tòa án và cảnh Cô giáo vẽ áo sơ mi xám vì là trang phục viện, cũng như các ứng viên nhiều khung (x_o02bad·x_o13bad) và x_t3 có cùng nhân vật xuất hiện hai lần. drawing_lab_13·14·17 đã xem lại nhưng không có tranh mới cần đưa vào (đều là trang phục viện).

## Thư mục
```
images/<인물>/L0001.webp   인물 한 명 그림 (haru·sia·moa·teacher·doctor·x1·x2·x3)
images/group/              여러 명이 함께 나오는 그림
prompts/L0001.txt          그 그림을 만든 프롬프트
catalog.csv / catalog.json 번호·인물·화풍·쓰임·해시태그·분류 코드·그림 주소·원본 위치·그림 설명
taxonomy.json              분류 체계(인물 → 쓰임 → 화풍)와 갈래별 장수, 0장인 갈래 포함
index.html                 표정 라이브러리(fruitfly-lab-expressions)와 같은 디자인의 고르기 페이지
AGENTS.md / llms.txt       다른 AI가 이 라이브러리를 쓰는 법
tools/pick_refs.py         조건으로 참고 그림·프롬프트를 골라 작업 폴더를 만드는 스크립트
tools/build_taxonomy.py    catalog.json에서 분류 코드·해시태그·taxonomy.json을 다시 만드는 스크립트
tools/tags_vocab.json      해시태그 낱말 사전(동작·착장·소품·분위기)
TODO.md                    없어서 채우지 못한 것(앞으로 만들 목록)
```

## Hệ thống phân loại và cơ chế cho AI (2026-12-16)
- **Thẻ giới thiệu nhân vật**: màn hình đầu có thẻ Haru·Sia·Moa·Cô giáo vẽ (màu nhân vật, ba ảnh polaroid, một dòng giới thiệu lấy từ mô tả chính, hashtag hay gặp) và thẻ nhỏ Tiến sĩ·X1~X3·nhiều người. Khi chọn nhân vật, màu nhấn đổi sang màu của nhân vật đó và nút '🎲 Rút một tranh' mở ngẫu nhiên một tranh trong nhóm đó. Ba ảnh đại diện là `cast` trong `taxonomy.json` (ảnh trước là toàn thân trang phục từ phần thiết kế nhân vật, ảnh sau là tranh có nền).
- **Trang**: nhấn số trong bảng hiện trạng đầu trang (nhân vật × mục đích) hoặc chọn nhân vật → mục đích ở cây bên trái, rồi thu hẹp bằng nút phong cách. Tranh hiện 12 tranh mỗi nhóm và mở rộng bằng 'Xem thêm'. Nhánh có 0 tranh được ghi là 'Không có' để thấy chỗ trống.
- **Thông tin phân loại không được phán đoán lại.** Nhân vật, phong cách, mục đích lấy từ yêu cầu gốc và phần mô tả trang gốc, chỉ thêm mã dành cho máy (xem 'Những gì đã sửa' bên dưới).
- **Dành cho AI khác**: quy tắc và mã được ghi trong [AGENTS.md](AGENTS.md). Chạy như `python3 tools/pick_refs.py --who moa --use outfit --style pixel --job out/moa` sẽ tạo thư mục làm việc chứa ảnh tham chiếu, prompt gốc và job.json. Thêm `--remote` để lấy trực tiếp từ web mà không tải kho về.

## Phân loại
**Nhân vật** (tranh nhân vật đó đứng một mình): Haru 845 · Sia 934 · Moa 914 · Cô giáo vẽ 558 · Tiến sĩ 88 · X1 37 · X2 30 · X3 32 · nhiều người 176

| Phong cách | Số tranh | | Mục đích | Số tranh |
|---|---|---|---|---|
| Cel · anime (cơ bản) | 1752 | | Tư thế động tác | 2662 |
| Anime bán thực | 1035 | | Trang phục | 514 |
| Pixel (16 bit) | 230 | | Nền khung hình chính 16:9 | 212 |
| Bán thực | 568 | | Biểu cảm | 183 |
| Webtoon·line art (phác họa đen trắng) | 19 | | Bảng thiết lập turnaround | 43 |
| Phong cách phép thuật thập niên 90 | 7 | |  |  |
| Tranh truyện cổ tích màu nước (kiểu Ghibli) | 3 | |  |  |

Phong cách và mục đích được phân loại tự động theo từ khóa yêu cầu, mô tả tranh và kích thước. Nhân vật được xác định theo mô tả tranh trên trang gốc và nhân vật trong yêu cầu.

## Hashtag (#động tác #trang phục #đạo cụ #không khí)
Mỗi tranh được gắn hashtag về động tác, trang phục, đạo cụ và không khí. Hashtag không được phán đoán mới từ tranh mà chỉ lấy từ **từ xuất hiện trong mô tả tranh (alt) và đường dẫn tệp gốc** (từ điển `tools/tags_vocab.json`). Tranh có mô tả bắt đầu bằng 'Tham chiếu R…' chỉ lấy bố cục của ảnh tham chiếu và thay trang phục, đạo cụ nên chỉ gắn động tác và không khí. Tranh có mô tả trống thì không có hashtag.

| Trục | Số hashtag | Tranh không có hashtag |
|---|---|---|
| #động tác | 31 | 1358 tranh |
| #trang phục | 25 | 1028 tranh |
| #đạo cụ | 23 | 2682 tranh |
| #không khí | 24 | 2206 tranh |

## Nhãn Qwen-Image-2.1 cục bộ (2026-12-17, thêm 12-18)
- 275 tranh gallery drawing_lab_16 (L0981~L1259) được ghi `engine: "qwen-image-2.1"`. Trên trang, thẻ có nhãn **LOCAL · Qwen 2.1**, và có thể xem tập hợp bằng nút '🖥 Chỉ tranh tạo bằng Qwen 2.1 cục bộ' và thẻ 'Gallery Qwen 2.1 cục bộ' (địa chỉ `#engine=qwen-image-2.1`).
- 32 tranh đồ bơi 7-8 của ai_series_03 (L1260~L1291, 2026-12-18) cũng là tranh tạo bằng Qwen-Image-2.1 cục bộ (ComfyUI 2.1, RTX 5060 Ti) nên có cùng nhãn. Tuân theo tiêu chuẩn nội dung chung chỉ cho phép đồ bơi trong cảnh hồ bơi, hashtag là #đồ bơi #hồ bơi và #đứng·#đi bộ. Prompt gốc nằm trong `specs/local_7-8_swim_jobs.jsonl`, khi chạy `qwen_local.py` sẽ thêm dòng quy tắc cục bộ.
- 105 tranh phần 10 của drawing_lab_16 (L1292~L1396, 2026-12-18): prompt là câu thực thi do `prompt()` trong `build/p10.py` tạo ra. Ba tranh thay đổi nhân vật thất bại (n10_13b·n10_25b·n10_25c) được ghi trong `qc`.
- 20 tranh cảnh 7-7 của ai_series_03 (L1397~L1416): prompt là nguyên văn trong `specs/local_7-7_jobs.jsonl`. Một tranh x_h1b có nền bị mất thành trắng được ghi trong `qc`.
- 4 tranh suối nước nóng drawing_lab_local_qwen21 (L1417~L1420): prompt là nguyên văn trong `local/p13_21/jobs.jsonl`.
- Các tranh còn lại không có ghi chép công cụ tạo nên trường `engine` được để trống (không suy đoán).
- Tám tranh không đạt kiểm tra cục bộ lần đầu (g89·g185·g186·g199·g207·g220·g224·g253) được đưa vào đúng như đã đăng trên trang và lý do được ghi trong `qc`. `pick_refs.py` mặc định loại tám tranh này, nếu thêm `--include-fail` thì đưa vào.
- Prompt là nguyên văn trong `build/gemini/jobs.jsonl` của drawing_lab_16. Câu thực thi cục bộ thực tế là dòng quy tắc cục bộ do `build/make_local.py` thêm vào.
- Mô tả của các tranh gallery này chỉ là 'giữ nguyên tư thế, bố cục, trang phục và nền của tranh số N đã nhận, chỉ thay nhân vật' nên không có hashtag.

## Bổ sung lần hai ngày 2026-12-25 — drawing_lab_18 (L3193~L3618)
- 426 tranh thuộc nhóm tư thế và chiến đấu. Tất cả đều tạo bằng GPT và kèm yêu cầu gốc. Mô tả (alt) là mô tả tiếng Hàn trong yêu cầu, chỉ thêm phần trang phục.
- Đã tạo hashtag mới **#đồ võ**.
- Tranh có diễn viên đóng thế (Tang·Miki·Sangheon·Junseo) hoặc quái vật đi cùng được xếp vào nhóm 'nhiều người' bằng cách thêm 'nhiều người' vào nhân vật.
- Tám tranh vẽ sai có chủ đích được ghi trong `qc` là 'ví dụ thất bại có chủ đích'.
- Tranh bị loại: 6 tranh Tiến sĩ mặc sơ mi và gi-lê (trang phục phòng nghiên cứu), 4 tranh chỉ là hình bóng đen, tranh không có thành viên phòng nghiên cứu (bảng thiết kế diễn viên đóng thế và quái vật, poster quái vật v.v.), X1~X3 và ma-nơ-canh được tính bằng 3D, sơ đồ khung xương.

## Bổ sung ngày 2026-12-25 (L1421~L3192)
- Đưa vào 1772 tranh xuất hiện sau 12-18. Gồm drawing_lab_prompt_design_00 568 tranh và fruitfly-lab-gpt-image-gallery 1204 tranh.
- Bản GPT được ghi `engine: "gpt-image"` và trên trang có nhãn **GPT**. Phần còn lại đều là Qwen-Image-2.1 cục bộ.
- Mô tả (alt) từng tranh được lấy từ dòng tư thế, trang phục, nền trong prompt (bản GPT lấy từ thẻ cảnh) và dịch sang tiếng Hàn. Có thể không khớp hoàn toàn với tranh. Prompt của tranh hiệu chỉnh tỷ lệ là câu cục bộ + phong cách làm nền.
- Phong cách: prompt thiết kế 00 và tranh cục bộ được chia theo dòng phong cách trong prompt; bản GPT, cục bộ + phong cách và hiệu chỉnh tỷ lệ được chia theo nhóm phong cách trong gallery (G02·G10 cel, G03 bán thực, phần còn lại anime bán thực).
- Tranh bị loại: 6 tranh đồng phục hầu gái của Sia (trang phục phòng nghiên cứu), 125 tranh như cảnh lớp học, giường ngủ hoặc tư thế thấp mặc đồng phục, 12 tranh có cùng tranh xuất hiện hai lần trong cảnh hai người.
- Một tranh có que người đi kèm (prompt thiết kế 00 527) được ghi trong `qc` là không đạt.

## Những gì đã sửa ngày 2026-12-16
character_x_ai_generate và character_x_ai_classify chia thư mục theo từng chương và dùng lại cùng tên tệp (g3/g3_18, g4/g3_18 …). Khi thu thập lần đầu, mô tả và prompt chỉ được ghép theo tên tệp, nên 344 ảnh của hai kho đã nhận mô tả, prompt, nhân vật, phong cách và mục đích của ảnh khác (đó là lý do nhóm Haru lẫn cả Moa, Sia và Tiến sĩ). Nay đã ghép lại có xét cả thư mục, dựa trên văn bản yêu cầu gốc (`docs/image_requests/<folder>/…`) và mô tả ở trang gốc.
- 147 tranh có nhân vật bị đổi (trong đó 145 tranh cũng chuyển thư mục nhân vật), 145 tranh có phong cách bị đổi, 39 tranh có mục đích bị đổi.
- Mô tả tranh được thay bằng mô tả trang gốc có tên nhân vật của chúng ta, mô tả tranh tham chiếu được đặt riêng trong `alt_ref`.
- 196 tranh pixel X1~X3 có đường dẫn tệp gốc được ghi trong `origin_path` theo nhãn tập dữ liệu gốc (ví dụ `fruitfly-lab-expressions/images/3d/x1/pose_wave.webp`).

## Tranh không có prompt (124 tranh)
- 84 tranh render 3D X1~X3: chụp từ mô hình three.js nên không có prompt.
- 2 tranh bảng mặt X2·X3: không có prompt trong bản gốc.
- 38 tranh còn lại: không tìm thấy yêu cầu trong kho gốc.
- Bốn tranh bảng trang phục (bảng trang phục xưởng của Haru·Sia·Moa·Tiến sĩ) đã loại vì tranh đầu là trang phục chuẩn của phòng nghiên cứu.

## Cách dùng cục bộ
- Với khuôn mặt nhân vật, đính kèm một tranh gần với trang phục hoặc phong cách mong muốn trong thư viện này làm ảnh tham chiếu. Không đính kèm tranh trang phục chuẩn của phòng nghiên cứu.
- Khi muốn vẽ tiếp cùng một trang phục, hãy dùng chung cùng một nhóm tranh gốc (ví dụ cảnh thử đồ 1·cảnh thử đồ 2).
- Prompt lấy câu trong `prompts/` làm nền, sau đó thêm quy tắc cục bộ (như chặn chữ trong tranh) khi dùng.

Văn bản · Ahn Sangsun (Giám đốc điều hành M-Robo)
