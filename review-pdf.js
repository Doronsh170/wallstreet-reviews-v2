'use strict';

// Canvas uses the browser's Hebrew and mixed-direction text shaping. Each
// rendered page is embedded as an image in the PDF, with no font download.
function createReviewPdf({kind, title, date, summary, bullets, disclaimer, filename}){
  const pageWidth = 595;
  const pageHeight = 842;
  const margin = 42;
  const scale = 2;
  const canvas = document.createElement('canvas');
  canvas.width = pageWidth * scale;
  canvas.height = pageHeight * scale;
  const ctx = canvas.getContext('2d', {alpha: false});
  ctx.scale(scale, scale);
  ctx.direction = 'rtl';
  ctx.textAlign = 'right';
  ctx.textBaseline = 'top';

  const pages = [];
  let y;
  function startPage(){
    ctx.fillStyle = '#fff';
    ctx.fillRect(0, 0, pageWidth, pageHeight);
    ctx.fillStyle = '#2d6fba';
    ctx.fillRect(margin, margin, pageWidth - 2 * margin, 2);
    y = margin + 18;
  }

  function finishPage(){
    ctx.fillStyle = '#4a5769';
    ctx.font = '10px Arial, sans-serif';
    ctx.fillText('עמוד ' + (pages.length + 1), pageWidth - margin, pageHeight - 29);
    const dataUrl = canvas.toDataURL('image/jpeg', 0.92);
    if(!dataUrl.startsWith('data:image/jpeg;base64,')) throw new Error('JPEG export failed');
    pages.push(Uint8Array.from(atob(dataUrl.split(',')[1]), byte => byte.charCodeAt(0)));
  }

  function paragraph(text, {size = 13, bold = false, color = '#1a2332', inset = 0, gap = 8} = {}){
    if(!text) return;
    const font = (bold ? 'bold ' : '') + size + 'px Arial, sans-serif';
    ctx.font = font;
    const lineHeight = Math.ceil(size * 1.55);
    const maxWidth = pageWidth - 2 * margin - inset;
    const lines = [];
    let line = '';
    for(const word of text.split(/\s+/)){
      const candidate = line ? line + ' ' + word : word;
      if(ctx.measureText(candidate).width <= maxWidth){
        line = candidate;
        continue;
      }
      if(line) lines.push(line);
      line = '';
      // Wrap long unbroken text, such as a URL, inside the page margins.
      for(const character of word){
        if(ctx.measureText(line + character).width > maxWidth){
          lines.push(line);
          line = '';
        }
        line += character;
      }
    }
    if(line) lines.push(line);

    for(const wrappedLine of lines){
      if(y + lineHeight > pageHeight - margin){
        finishPage();
        startPage();
      }
      ctx.fillStyle = color;
      ctx.font = font;
      ctx.fillText(wrappedLine, pageWidth - margin - inset, y);
      y += lineHeight;
    }
    y += gap;
  }

  function section(heading, items){
    if(!items.length) return;
    if(y + 52 > pageHeight - margin){
      finishPage();
      startPage();
    }
    paragraph(heading, {size: 16, bold: true, color: '#2d6fba'});
    for(const point of items) paragraph('• ' + point, {inset: 10});
    y += 10;
  }

  startPage();
  paragraph('דורון שרייבמן | ' + kind, {size: 11, color: '#2d6fba', bold: true});
  paragraph(title, {size: 22, bold: true});
  paragraph(date, {size: 11, color: '#4a5769', gap: 16});
  section('תקציר הנקודות', summary);
  section('הסקירה המלאה', bullets);
  paragraph(disclaimer, {size: 10, color: '#4a5769'});
  finishPage();

  // PDF objects contain ASCII headers and raw JPEG streams. Record byte
  // offsets as they are appended so the cross-reference table stays valid.
  const parts = [];
  const objectOffsets = [0];
  let length = 0;
  function append(part){
    parts.push(part);
    length += typeof part === 'string' ? part.length : part.byteLength;
  }
  function object(...contents){
    const id = objectOffsets.length;
    objectOffsets.push(length);
    append(id + ' 0 obj\n');
    for(const content of contents) append(content);
    append('\nendobj\n');
  }

  append('%PDF-1.4\n');
  object('<< /Type /Catalog /Pages 2 0 R >>');
  const pageRefs = pages.map((_, index) => (3 + 3 * index) + ' 0 R');
  object('<< /Type /Pages /Count ' + pages.length + ' /Kids [' + pageRefs.join(' ') + '] >>');
  pages.forEach((jpeg, index) => {
    const imageId = 4 + 3 * index;
    const drawing = 'q\n' + pageWidth + ' 0 0 ' + pageHeight + ' 0 0 cm\n/Image Do\nQ\n';
    object('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ' + pageWidth + ' ' + pageHeight +
      '] /Resources << /XObject << /Image ' + imageId + ' 0 R >> >> /Contents ' + (imageId + 1) + ' 0 R >>');
    object('<< /Type /XObject /Subtype /Image /Width ' + canvas.width + ' /Height ' + canvas.height +
      ' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ' + jpeg.byteLength + ' >>\nstream\n',
      jpeg, '\nendstream');
    object('<< /Length ' + drawing.length + ' >>\nstream\n', drawing, 'endstream');
  });

  const xrefOffset = length;
  append('xref\n0 ' + objectOffsets.length + '\n0000000000 65535 f \n');
  for(const offset of objectOffsets.slice(1)) append(String(offset).padStart(10, '0') + ' 00000 n \n');
  append('trailer\n<< /Size ' + objectOffsets.length + ' /Root 1 0 R >>\nstartxref\n' + xrefOffset + '\n%%EOF\n');
  return new File(parts, filename, {type: 'application/pdf'});
}
