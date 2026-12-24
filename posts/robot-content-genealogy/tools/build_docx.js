// 로봇 콘텐츠 진화의 계보 — 워드 문서 생성기
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, ImageRun, HeadingLevel, AlignmentType,
  BorderStyle, Table, TableRow, TableCell, WidthType, ShadingType, PageBreak,
  Footer, PageNumber, convertInchesToTwip, LineRuleType,
} = require('docx');

const BASE = __dirname;
const IMG = path.join(BASE, 'img');

const FONT = '맑은 고딕';
const INK = '20303A';
const INK2 = '5C6B73';
const BRONZE = 'A9743C';
const TEAL = '2C6E7F';
const RED = 'B4553F';
const PAPERBG = 'F3EEE4';
const CALLOUTBG = 'F7F2E8';

const CONTENT_W = 6.3 * 96; // px @96dpi

function pic(file, srcW, srcH, width = CONTENT_W) {
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 200, after: 200, line: 240, lineRule: LineRuleType.AUTO },
    children: [new ImageRun({
      type: 'png',
      data: fs.readFileSync(path.join(IMG, file)),
      transformation: { width: Math.round(width), height: Math.round(width * srcH / srcW) },
    })],
  });
}

// **굵게** 인라인 처리
function runs(text, opts = {}) {
  const base = { font: FONT, size: opts.size || 21, color: opts.color || INK };
  const out = [];
  const re = /\*\*(.+?)\*\*/g;
  let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(new TextRun({ ...base, text: text.slice(last, m.index) }));
    out.push(new TextRun({ ...base, text: m[1], bold: true, color: opts.boldColor || base.color }));
    last = m.index + m[0].length;
  }
  if (last < text.length) out.push(new TextRun({ ...base, text: text.slice(last) }));
  return out;
}

function p(text, opts = {}) {
  return new Paragraph({
    spacing: { before: opts.before ?? 60, after: opts.after ?? 140, line: 340, lineRule: LineRuleType.AUTO },
    alignment: opts.align,
    indent: opts.indent,
    children: runs(text, opts),
  });
}

function h1(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1,
    spacing: { before: 0, after: 200 },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ text, font: FONT, size: 44, bold: true, color: INK })],
  });
}

function h2(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_2,
    spacing: { before: 420, after: 160 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: BRONZE, space: 6 } },
    children: [new TextRun({ text, font: FONT, size: 30, bold: true, color: INK })],
  });
}

function h3(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_3,
    spacing: { before: 280, after: 120 },
    children: [new TextRun({ text, font: FONT, size: 24, bold: true, color: TEAL })],
  });
}

function bullet(text, color) {
  return new Paragraph({
    spacing: { before: 60, after: 100, line: 330, lineRule: LineRuleType.AUTO },
    indent: { left: convertInchesToTwip(0.28), hanging: convertInchesToTwip(0.18) },
    children: [
      new TextRun({ text: '· ', font: FONT, size: 21, color: color || BRONZE, bold: true }),
      ...runs(text, { size: 21 }),
    ],
  });
}

function quote(text) {
  return new Paragraph({
    spacing: { before: 200, after: 200, line: 340, lineRule: LineRuleType.AUTO },
    indent: { left: convertInchesToTwip(0.25) },
    border: { left: { style: BorderStyle.SINGLE, size: 18, color: BRONZE, space: 12 } },
    children: runs(text, { size: 23, color: INK, boldColor: BRONZE }),
  });
}

// 단계 메타 바 (대표 캐릭터 · 핵심 개념 · 시대)
function metaBar(text) {
  return new Table({
    columnWidths: [9070],
    width: { size: 9070, type: WidthType.DXA },
    borders: {
      top: { style: BorderStyle.NONE }, bottom: { style: BorderStyle.NONE },
      left: { style: BorderStyle.SINGLE, size: 18, color: TEAL },
      right: { style: BorderStyle.NONE },
      insideHorizontal: { style: BorderStyle.NONE }, insideVertical: { style: BorderStyle.NONE },
    },
    rows: [new TableRow({
      children: [new TableCell({
        width: { size: 9070, type: WidthType.DXA },
        shading: { type: ShadingType.CLEAR, fill: PAPERBG, color: 'auto' },
        margins: { top: 120, bottom: 120, left: 180, right: 180 },
        children: [new Paragraph({
          spacing: { before: 0, after: 0, line: 300, lineRule: LineRuleType.AUTO },
          children: runs(text, { size: 19, color: INK2, boldColor: INK }),
        })],
      })],
    })],
  });
}

// 「빠진 고리」 콜아웃 박스
function callout(title, items) {
  const kids = [new Paragraph({
    spacing: { before: 0, after: 140 },
    children: [new TextRun({ text: title, font: FONT, size: 23, bold: true, color: RED })],
  })];
  items.forEach((it) => kids.push(bullet(it, RED)));
  return new Table({
    columnWidths: [9070],
    width: { size: 9070, type: WidthType.DXA },
    borders: {
      top: { style: BorderStyle.SINGLE, size: 4, color: 'E0D5C2' },
      bottom: { style: BorderStyle.SINGLE, size: 4, color: 'E0D5C2' },
      left: { style: BorderStyle.SINGLE, size: 24, color: RED },
      right: { style: BorderStyle.SINGLE, size: 4, color: 'E0D5C2' },
      insideHorizontal: { style: BorderStyle.NONE }, insideVertical: { style: BorderStyle.NONE },
    },
    rows: [new TableRow({
      children: [new TableCell({
        width: { size: 9070, type: WidthType.DXA },
        shading: { type: ShadingType.CLEAR, fill: CALLOUTBG, color: 'auto' },
        margins: { top: 200, bottom: 200, left: 220, right: 200 },
        children: kids,
      })],
    })],
  });
}

function rule() {
  return new Paragraph({
    spacing: { before: 240, after: 240 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: 'D8CDB8', space: 2 } },
    children: [new TextRun({ text: '', font: FONT, size: 2 })],
  });
}

// ---------------------------------------------------------------- 마크다운 → 블록
const md = fs.readFileSync(path.join(BASE, 'column.md'), 'utf8').split('\n');
const IMAGES = {
  '1단계 · 신화적 원형 — 탈로스, 지키기 위해 만들었으나 죽일 방법을 함께 새긴 것': ['01-stage1.png', 1000, 470],
  '2단계 · 자동 인형과 근대 기계 — 모방의 시대, 그리고 상자 안의 사람': ['02-stage2.png', 1000, 470],
  '3단계 · 로봇의 탄생과 반란 — 이름이 곧 운명이었다': ['03-stage3.png', 1000, 470],
  '4단계 · 질서와 법칙의 로봇 — 원칙은 해답이 아니라 실험 장치였다': ['04-stage4.png', 1000, 470],
  '5단계 · 인간과 기계의 경계 모호화 — 질문이 바뀌는 자리': ['05-stage5.png', 1000, 470],
  '6단계 · 무형의 지성체와 초지능 — 몸은 사라진 것이 아니라 외주되었다': ['06-stage6.png', 1000, 470],
};

const body = [];
let i = 0;
let title = '';
let epigraph = '';

while (i < md.length) {
  const line = md[i];
  const t = line.trim();
  if (t === '') { i++; continue; }

  if (t.startsWith('# ')) { title = t.slice(2); i++; continue; }

  if (t.startsWith('> ')) {
    if (!epigraph) { epigraph = t.slice(2); } else { body.push(quote(t.slice(2))); }
    i++; continue;
  }

  if (t === '---') { body.push(rule()); i++; continue; }

  if (t.startsWith('## ')) {
    const head = t.slice(3);
    body.push(h2(head));
    if (IMAGES[head]) body.push(pic(...[IMAGES[head][0], IMAGES[head][1], IMAGES[head][2]]));
    i++; continue;
  }

  if (t.startsWith('### ')) {
    const head = t.slice(4);
    if (head.startsWith('⟢')) {
      // 콜아웃: 다음 목록을 모아서 박스로
      const items = [];
      i++;
      while (i < md.length) {
        const s = md[i].trim();
        if (s === '') { i++; continue; }
        if (s.startsWith('- ')) { items.push(s.slice(2)); i++; continue; }
        break;
      }
      body.push(callout('⟢  ' + head.replace(/^⟢\s*/, ''), items));
      body.push(new Paragraph({ spacing: { after: 120 }, children: [] }));
      continue;
    }
    body.push(h3(head));
    if (head.startsWith('1. 계보는 사다리가')) body.push(pic('07-strata.png', 1000, 620));
    i++; continue;
  }

  if (t.startsWith('- ')) { body.push(bullet(t.slice(2))); i++; continue; }
  if (/^\d+\.\s/.test(t)) {
    const num = t.match(/^(\d+)\.\s(.*)$/);
    body.push(new Paragraph({
      spacing: { before: 60, after: 100, line: 330, lineRule: LineRuleType.AUTO },
      indent: { left: convertInchesToTwip(0.32), hanging: convertInchesToTwip(0.22) },
      children: [
        new TextRun({ text: num[1] + '. ', font: FONT, size: 21, color: BRONZE, bold: true }),
        ...runs(num[2], { size: 21 }),
      ],
    }));
    i++; continue;
  }

  if (t.startsWith('**대표 캐릭터**')) { body.push(metaBar(t)); body.push(new Paragraph({ spacing: { after: 120 }, children: [] })); i++; continue; }

  body.push(p(t));
  i++;
}

// ---------------------------------------------------------------- 표지
const cover = [
  pic('00-cover.png', 1000, 620),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 240, after: 80 },
    children: [new TextRun({ text: epigraph, font: FONT, size: 21, color: INK2, italics: true })],
  }),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 200, after: 0 },
    border: { top: { style: BorderStyle.SINGLE, size: 6, color: 'D8CDB8', space: 8 } },
    children: [new TextRun({ text: '칼럼 · 기술과 인간에 대하여', font: FONT, size: 19, color: BRONZE, bold: true })],
  }),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 60, after: 0 },
    children: [new TextRun({ text: '신화 · 오토마타 · R.U.R. · 아시모프 · 레플리칸트 · 사만다', font: FONT, size: 18, color: INK2 })],
  }),
  new Paragraph({ children: [new PageBreak()] }),
];

const doc = new Document({
  creator: '',
  title,
  description: '로봇 콘텐츠 진화의 계보 — 신화에서 포스트휴먼까지',
  styles: {
    default: {
      document: { run: { font: FONT, size: 21, color: INK }, paragraph: { spacing: { line: 340, lineRule: LineRuleType.AUTO } } },
    },
  },
  sections: [{
    properties: {
      page: {
        margin: {
          top: convertInchesToTwip(0.9), bottom: convertInchesToTwip(0.9),
          left: convertInchesToTwip(0.9), right: convertInchesToTwip(0.9),
        },
      },
    },
    footers: {
      default: new Footer({
        children: [new Paragraph({
          alignment: AlignmentType.CENTER,
          children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 18, color: INK2 })],
        })],
      }),
    },
    children: [...cover, ...body],
  }],
});

Packer.toBuffer(doc).then((buf) => {
  const out = process.argv[2] || path.join(BASE, '로봇_콘텐츠_진화의_계보.docx');
  fs.writeFileSync(out, buf);
  console.log('written:', out, buf.length, 'bytes');
});
