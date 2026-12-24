# 로봇 콘텐츠 진화의 계보 — 신화에서 포스트휴먼까지

블로그 칼럼 원고와 삽화, 그리고 워드(.docx) 완성본입니다.

## 파일

| 파일 | 설명 |
|---|---|
| `로봇_콘텐츠_진화의_계보.docx` | 삽화가 포함된 워드 완성본 (A4, 12쪽) |
| `column.md` | 칼럼 본문 원고 (블로그 붙여넣기용 마크다운) |
| `index.html` | 사이트에 표시되는 칼럼 페이지 (`column.md`를 고치면 함께 고쳐야 함) |
| `images/` | 삽화 8종 (표지 1 + 단계별 6 + 지층 다이어그램 1), PNG 2000px |
| `tools/` | 삽화·문서 생성 스크립트 |

## 삽화

- `00-cover.png` — 표지 (6단계 타임라인)
- `01`~`06-stage*.png` — 각 단계 삽화
- `07-strata.png` — "계보는 사다리가 아니라 지층이다" 다이어그램

## 다시 생성하려면

```bash
# 삽화 (Noto Sans KR 웹폰트 + headless Chromium 필요)
npm install @fontsource/noto-sans-kr
pip install playwright
python3 tools/make_images.py

# 워드 문서
npm install docx
node tools/build_docx.js 로봇_콘텐츠_진화의_계보.docx
```

두 스크립트는 같은 디렉터리에 `column.md`와 `img/`가 있다고 가정합니다.
본문을 고친 뒤 `build_docx.js`만 다시 돌리면 워드 파일이 갱신됩니다.
