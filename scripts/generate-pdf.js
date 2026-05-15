/**
 * generate-pdf.js — Génère un PDF depuis un fichier markdown deck
 * Usage : node scripts/generate-pdf.js --input decks/file.md --format 1920x1080
 */

const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');

// Parse args
const args = process.argv.slice(2);
const getArg = (name) => {
  const idx = args.indexOf(name);
  return idx !== -1 ? args[idx + 1] : null;
};

const inputPath = getArg('--input');
const outputPath = getArg('--output') || inputPath?.replace('.md', '.pdf');
const format = getArg('--format') || '1920x1080';

if (!inputPath || !fs.existsSync(inputPath)) {
  console.error(`❌ Fichier non trouvé : ${inputPath}`);
  process.exit(1);
}

// Dimensions
const [width, height] = format === 'A4'
  ? [794, 1123]
  : format.split('x').map(Number);

const markdown = fs.readFileSync(inputPath, 'utf-8');

// Remove YAML frontmatter
const content = markdown.replace(/^---[\s\S]*?---\n/, '');

// Build HTML with NAIOM template
const html = `<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;900&display=swap');

  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    font-family: 'Inter', sans-serif;
    background: #0A0A0A;
    color: #F5F5F5;
    width: ${width}px;
    min-height: ${height}px;
    padding: 80px;
  }

  h1 { font-size: 3.5rem; font-weight: 900; color: #F5F5F5; margin-bottom: 1rem; }
  h2 { font-size: 2.5rem; font-weight: 700; color: #6366F1; margin: 2rem 0 1rem; border-bottom: 2px solid #6366F1; padding-bottom: 0.5rem; }
  h3 { font-size: 1.8rem; font-weight: 600; color: #F5F5F5; margin: 1.5rem 0 0.75rem; }

  p { font-size: 1.2rem; line-height: 1.7; color: #D1D5DB; margin-bottom: 1rem; }

  ul, ol { padding-left: 2rem; margin-bottom: 1rem; }
  li { font-size: 1.1rem; line-height: 1.8; color: #D1D5DB; }

  strong { color: #F5F5F5; font-weight: 700; }

  table { width: 100%; border-collapse: collapse; margin: 1.5rem 0; }
  th { background: #6366F1; color: white; padding: 12px 16px; text-align: left; font-size: 1rem; }
  td { padding: 10px 16px; border-bottom: 1px solid #1F2937; font-size: 0.95rem; color: #D1D5DB; }
  tr:hover td { background: #111827; }

  code { background: #1F2937; padding: 2px 8px; border-radius: 4px; font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; color: #6366F1; }
  pre { background: #111827; padding: 1.5rem; border-radius: 8px; overflow-x: auto; margin: 1rem 0; border-left: 4px solid #6366F1; }

  blockquote { border-left: 4px solid #6366F1; padding: 1rem 1.5rem; margin: 1.5rem 0; background: #111827; border-radius: 0 8px 8px 0; }
  blockquote p { color: #9CA3AF; font-style: italic; font-size: 1.3rem; }

  .naiom-footer {
    position: fixed;
    bottom: 30px;
    right: 80px;
    font-size: 0.85rem;
    color: #4B5563;
    font-weight: 600;
    letter-spacing: 0.1em;
  }

  hr { border: none; border-top: 1px solid #1F2937; margin: 2rem 0; }
</style>
</head>
<body>
${marked.parse(content)}
<div class="naiom-footer">NAIOM × Multi-Agent</div>
</body>
</html>`;

(async () => {
  const browser = await puppeteer.launch({
    args: ['--no-sandbox', '--disable-setuid-sandbox'],
  });

  const page = await browser.newPage();
  await page.setViewport({ width, height });
  await page.setContent(html, { waitUntil: 'networkidle0' });

  await page.pdf({
    path: outputPath,
    width: `${width}px`,
    height: `${height}px`,
    printBackground: true,
    margin: { top: '0', bottom: '0', left: '0', right: '0' },
  });

  await browser.close();
  console.log(`✅ PDF généré : ${outputPath}`);
})();
