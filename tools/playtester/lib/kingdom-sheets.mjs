import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { dirname } from 'node:path';

// Compare matching RGBA thumbnails before captions are drawn. A quiet scene
// merits a look, but this number alone cannot identify a frozen character.
export function frameDifference(a, b, threshold = 12) {
  if (!a.length || a.length % 4 || a.length !== b.length) {
    throw new RangeError('Expected matching, nonempty RGBA frames');
  }
  let changed = 0, total = 0;
  for (let i = 0; i < a.length; i += 4) {
    const r = Math.abs(a[i] - b[i]);
    const g = Math.abs(a[i + 1] - b[i + 1]);
    const bl = Math.abs(a[i + 2] - b[i + 2]);
    total += r + g + bl;
    if (Math.max(r, g, bl) > threshold) changed++;
  }
  const pixels = a.length / 4;
  return { fraction: changed / pixels, mean: total / (3 * pixels) };
}

// Use an isolated, unrecorded page so the test's video contains only gameplay.
// width is the width of one frame. Paths and captions stay in capture order.
export async function makeSheet(page, paths, file, labels = [], { columns = 2, width = 480 } = {}) {
  if (!paths.length || !Number.isInteger(columns) || columns < 1 || !Number.isInteger(width) || width < 1) {
    throw new RangeError('A sheet needs frames and positive integer dimensions');
  }
  const frames = await Promise.all(paths.map(async (path, i) => {
    const mime = /\.png$/i.test(path) ? 'image/png' : 'image/jpeg';
    return { src: 'data:' + mime + ';base64,' + await readFile(path, 'base64'), label: String(labels[i] ?? '') };
  }));
  const context = await page.context().browser().newContext({ offline: true });
  try {
    const sheet = await context.newPage();
    const result = await sheet.evaluate(async ({ frames, columns, width }) => {
      const images = await Promise.all(frames.map(async ({ src }) => {
        const image = new Image();
        image.src = src;
        await image.decode();
        return image;
      }));
      const header = 30;
      const heights = images.map(img => Math.round(width * img.height / img.width));
      const rows = [];
      for (let i = 0; i < images.length; i += columns) {
        rows.push(Math.max(...heights.slice(i, i + columns)) + header);
      }
      const canvas = document.createElement('canvas');
      canvas.width = width * Math.min(columns, images.length);
      canvas.height = rows.reduce((sum, h) => sum + h, 0);
      const ctx = canvas.getContext('2d');
      ctx.fillStyle = '#0e1218';
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.font = 'bold 16px system-ui, sans-serif';
      ctx.imageSmoothingQuality = 'high';
      const thumb = document.createElement('canvas');
      const small = thumb.getContext('2d', { willReadFrequently: true });
      const samples = [];
      let y = 0;
      for (const [i, img] of images.entries()) {
        const row = Math.floor(i / columns), x = i % columns * width;
        if (i && x === 0) y += rows[row - 1];
        ctx.fillStyle = '#202a36';
        ctx.fillRect(x, y, width, header);
        ctx.fillStyle = '#ffffff';
        const caption = (i + 1) + '  ' + frames[i].label;
        let end = caption.length;
        while (end && ctx.measureText(caption.slice(0, end)).width > width - 36) end--;
        ctx.fillText(caption.slice(0, end) + (end < caption.length ? '…' : ''), x + 8, y + 21);
        ctx.drawImage(img, x, y + header, width, heights[i]);

        // Sample source pixels only. Send compact byte strings across Playwright.
        const scale = Math.min(1, 160 / Math.max(img.width, img.height));
        thumb.width = Math.max(1, Math.round(img.width * scale));
        thumb.height = Math.max(1, Math.round(img.height * scale));
        small.drawImage(img, 0, 0, thumb.width, thumb.height);
        const data = small.getImageData(0, 0, thumb.width, thumb.height).data;
        let bytes = '';
        for (let j = 0; j < data.length; j += 8192) {
          bytes += String.fromCharCode(...data.subarray(j, j + 8192));
        }
        samples.push({ size: img.width + 'x' + img.height, pixels: btoa(bytes) });
      }
      const url = canvas.toDataURL('image/jpeg', 0.9);
      if (!url.startsWith('data:image/jpeg;base64,')) throw new Error('Could not encode JPEG sheet');
      return { width: canvas.width, height: canvas.height, jpeg: url.split(',')[1], samples };
    }, { frames, columns, width });

    const changes = result.samples.slice(1).map((current, i) => {
      const previous = result.samples[i];
      if (current.size !== previous.size) return null;
      return frameDifference(Buffer.from(previous.pixels, 'base64'), Buffer.from(current.pixels, 'base64'));
    });
    await mkdir(dirname(file), { recursive: true });
    await writeFile(file, Buffer.from(result.jpeg, 'base64'));
    // The HUD can remain visible when the rest of the scene turns solid black.
    const blackFrames=[];
    for (const [idx, sample] of result.samples.entries()) {
      const rgba=Buffer.from(sample.pixels,'base64');
      let black=0;
      for(let i=0;i<rgba.length;i+=4)if(Math.max(rgba[i],rgba[i+1],rgba[i+2])<=8)black++;
      if(black/(rgba.length/4)>.93)blackFrames.push(idx);
    }
    return { file, width: result.width, height: result.height, changes, blackFrames };
  } finally {
    await context.close();
  }
}
