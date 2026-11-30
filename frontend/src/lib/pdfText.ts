// In-browser PDF text extraction with pdf.js (code-split: only loaded when the KFS screen needs it).
// The PDF bytes and password never leave the device.

export class PdfPasswordError extends Error {
  constructor(public incorrect: boolean) {
    super(incorrect ? 'incorrect password' : 'password required');
    this.name = 'PdfPasswordError';
  }
}

const MAX_PAGES = 40;

export async function extractPdfText(
  data: ArrayBuffer,
  password: string | undefined,
  onProgress?: (page: number, total: number) => void,
): Promise<{ text: string; pages: number }> {
  const pdfjs = await import('pdfjs-dist/legacy/build/pdf.mjs');
  const workerUrl = (await import('pdfjs-dist/legacy/build/pdf.worker.min.mjs?url')).default;
  pdfjs.GlobalWorkerOptions.workerSrc = workerUrl;

  let doc;
  try {
    // pdf.js transfers (detaches) the buffer, so hand it a copy to allow password retries.
    doc = await pdfjs.getDocument({
      data: new Uint8Array(data.slice(0)),
      password,
      isEvalSupported: false,
      disableFontFace: true,
      useSystemFonts: false,
    }).promise;
  } catch (e) {
    const err = e as { name?: string; code?: number };
    if (err?.name === 'PasswordException') {
      throw new PdfPasswordError(err.code === pdfjs.PasswordResponses.INCORRECT_PASSWORD);
    }
    throw e;
  }

  const total = Math.min(doc.numPages, MAX_PAGES);
  const parts: string[] = [];
  for (let p = 1; p <= total; p++) {
    onProgress?.(p, total);
    const page = await doc.getPage(p);
    const content = await page.getTextContent();
    let line = '';
    for (const item of content.items) {
      if (!('str' in item)) continue;
      line += item.str;
      if (item.hasEOL) {
        parts.push(line);
        line = '';
      } else {
        line += ' ';
      }
    }
    if (line.trim()) parts.push(line);
    parts.push('');
    page.cleanup();
  }
  await doc.destroy();
  const text = parts
    .map((l) => l.replace(/[ \t]+/g, ' ').trim())
    .join('\n')
    .replace(/\n{3,}/g, '\n\n');
  return { text, pages: total };
}
