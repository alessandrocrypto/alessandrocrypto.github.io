import * as pdfjs from './vendor/pdfjs/pdf.min.js';

const main = document.querySelector('.reader-main');
const scroll = document.querySelector('#reader-scroll');
const pages = document.querySelector('#reader-pages');
const status = document.querySelector('#reader-status');
const currentInput = document.querySelector('#reader-page-input');
const totalOutput = document.querySelector('#reader-total');
const fitButton = document.querySelector('#reader-fit');
const zoomOut = document.querySelector('#reader-zoom-out');
const zoomIn = document.querySelector('#reader-zoom-in');

pdfjs.GlobalWorkerOptions.workerSrc = new URL('./vendor/pdfjs/pdf.worker.min.js', import.meta.url).href;

let book;
let slots = [];
let zoom = 1;
let generation = 0;
let activeRenders = 0;
let scrollFrame = 0;
let lastViewportWidth = 0;
const visible = new Set();
const queued = new Set();
const queue = [];
const rendered = new Map();
const tasks = new Map();

function pageWidth() {
  return Math.round(Math.min(860, Math.max(200, scroll.clientWidth - 36)) * zoom);
}

function setWidths() {
  pages.style.setProperty('--sheet-width', `${pageWidth()}px`);
  zoomOut.disabled = zoom <= 0.75;
  zoomIn.disabled = zoom >= 2;
}

function currentPage() {
  if (!slots.length) return 1;
  const center = scroll.scrollTop + scroll.clientHeight / 2;
  let low = 0;
  let high = slots.length - 1;
  while (low < high) {
    const middle = Math.ceil((low + high) / 2);
    if (slots[middle].offsetTop <= center) low = middle;
    else high = middle - 1;
  }
  return low + 1;
}

function updateCounter() {
  if (document.activeElement !== currentInput) currentInput.value = currentPage();
}

function goToPage(number) {
  if (!book) return;
  const page = Math.min(book.numPages, Math.max(1, Number(number) || 1));
  currentInput.value = page;
  scroll.scrollTo({ top: slots[page - 1].offsetTop - 12, behavior: 'instant' });
  schedule(page);
}

function releaseDistantPages() {
  if (rendered.size <= 8) return;
  for (const [number, canvas] of rendered) {
    if (rendered.size <= 8) break;
    if (visible.has(number)) continue;
    canvas.remove();
    rendered.delete(number);
  }
}

function schedule(number) {
  if (!book || !visible.has(number) || queued.has(number) || rendered.has(number) || tasks.has(number)) return;
  queued.add(number);
  queue.push(number);
  pump();
}

async function pump() {
  if (!book || activeRenders >= 2 || !queue.length) return;
  const number = queue.shift();
  queued.delete(number);
  if (!visible.has(number) || rendered.has(number)) {
    pump();
    return;
  }
  activeRenders++;
  const version = generation;
  let canvas;
  try {
    const page = await book.getPage(number);
    if (version !== generation || !visible.has(number)) return;
    const sheet = slots[number - 1].querySelector('.reader-sheet');
    const base = page.getViewport({ scale: 1 });
    const viewport = page.getViewport({ scale: sheet.clientWidth / base.width });
    const pixelRatio = Math.min(window.devicePixelRatio || 1, 2, Math.sqrt(4000000 / (viewport.width * viewport.height)));
    canvas = document.createElement('canvas');
    canvas.width = Math.floor(viewport.width * pixelRatio);
    canvas.height = Math.floor(viewport.height * pixelRatio);
    canvas.setAttribute('role', 'img');
    canvas.setAttribute('aria-label', `${main.dataset.page} ${number}`);
    sheet.append(canvas);
    const context = canvas.getContext('2d', { alpha: false });
    const task = page.render({
      canvas,
      canvasContext: context,
      viewport,
      transform: pixelRatio === 1 ? null : [pixelRatio, 0, 0, pixelRatio, 0, 0],
    });
    tasks.set(number, task);
    await task.promise;
    if (version !== generation) return;
    rendered.set(number, canvas);
    releaseDistantPages();
    if (number === 1) status.hidden = true;
  } catch (error) {
    if (error?.name !== 'RenderingCancelledException') {
      console.error('PDF page rendering failed', error);
      if (number === 1) status.textContent = main.dataset.error;
    }
  } finally {
    tasks.delete(number);
    if (version !== generation || !rendered.has(number)) canvas?.remove();
    activeRenders--;
    if (version !== generation && visible.has(number)) schedule(number);
    pump();
  }
}

function changeZoom(next) {
  if (!book) return;
  const page = currentPage();
  zoom = Math.min(2, Math.max(0.75, next));
  generation++;
  for (const task of tasks.values()) task.cancel();
  for (const canvas of rendered.values()) canvas.remove();
  rendered.clear();
  queue.length = 0;
  queued.clear();
  setWidths();
  goToPage(page);
  for (const number of visible) schedule(number);
}

const observer = new IntersectionObserver(entries => {
  for (const entry of entries) {
    const number = Number(entry.target.dataset.page);
    if (entry.isIntersecting) {
      visible.add(number);
      schedule(number);
    } else {
      visible.delete(number);
    }
  }
  releaseDistantPages();
}, { root: scroll, rootMargin: '900px 0px' });

scroll.addEventListener('scroll', () => {
  if (scrollFrame) return;
  scrollFrame = requestAnimationFrame(() => {
    scrollFrame = 0;
    updateCounter();
  });
}, { passive: true });

currentInput.addEventListener('change', () => goToPage(currentInput.value));
currentInput.addEventListener('keydown', event => {
  if (event.key === 'Enter') {
    goToPage(currentInput.value);
    currentInput.blur();
  }
});
zoomOut.addEventListener('click', () => changeZoom(zoom - 0.25));
zoomIn.addEventListener('click', () => changeZoom(zoom + 0.25));
fitButton.addEventListener('click', () => changeZoom(1));

new ResizeObserver(() => {
  if (!book || scroll.clientWidth === lastViewportWidth) return;
  lastViewportWidth = scroll.clientWidth;
  changeZoom(zoom);
}).observe(scroll);

try {
  const task = pdfjs.getDocument({
    url: main.dataset.pdf,
    cMapUrl: new URL('./vendor/pdfjs/cmaps/', import.meta.url).href,
    cMapPacked: true,
    standardFontDataUrl: new URL('./vendor/pdfjs/standard_fonts/', import.meta.url).href,
    wasmUrl: new URL('./vendor/pdfjs/wasm/', import.meta.url).href,
  });
  book = await task.promise;
  totalOutput.value = book.numPages;
  currentInput.max = book.numPages;
  const fragment = document.createDocumentFragment();
  for (let number = 1; number <= book.numPages; number++) {
    const slot = document.createElement('section');
    slot.className = 'reader-page';
    slot.dataset.page = number;
    slot.setAttribute('aria-label', `${main.dataset.page} ${number}`);
    slot.innerHTML = `<div class="reader-sheet"></div><div class="reader-page-number">${number}</div>`;
    slots.push(slot);
    fragment.append(slot);
  }
  setWidths();
  pages.append(fragment);
  for (const slot of slots) observer.observe(slot);
  lastViewportWidth = scroll.clientWidth;
  visible.add(1);
  schedule(1);
} catch (error) {
  console.error('PDF loading failed', error);
  status.textContent = main.dataset.error;
}
