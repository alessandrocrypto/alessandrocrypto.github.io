const cards = document.querySelectorAll('.info-card');

if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
  cards.forEach((card) => {
    card.addEventListener('pointermove', (event) => {
      const bounds = card.getBoundingClientRect();
      card.style.setProperty('--x', `${event.clientX - bounds.left}px`);
      card.style.setProperty('--y', `${event.clientY - bounds.top}px`);
    }, { passive: true });
  });
}

// Orthographic projection keeps the globe's land, lights and grid on one
// rotating sphere. The SVG remains visible if JS/data loading is unavailable.
const globeArt = document.querySelector('.hero-art');
const globeImage = globeArt?.querySelector('img[src="assets/globe.svg"]');

if (globeArt && globeImage && 'IntersectionObserver' in window) {
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const rad = Math.PI / 180;
  const tilt = 14 * rad;
  const sinTilt = Math.sin(tilt);
  const cosTilt = Math.cos(tilt);
  const centerX = 350;
  const centerY = 260;
  const radius = 216;
  const revolutionMs = 60000;
  const frameIntervalMs = 1000 / 30;
  const gridLines = [];
  let landPoints;
  let canvas;
  let context;
  let background;
  let frame = 0;
  let elapsed = 0;
  let previousTime = 0;
  let previousDraw = 0;
  let inView = false;
  let loading = false;

  const surfacePoint = (lon, lat) => {
    const latitude = lat * rad;
    const longitude = lon * rad;
    return [Math.sin(latitude), Math.cos(latitude), Math.sin(longitude), Math.cos(longitude)];
  };

  for (let lat = -75; lat <= 75; lat += 15) {
    const line = [];
    for (let lon = -180; lon <= 180; lon += 3) line.push(surfacePoint(lon, lat));
    gridLines.push(line);
  }
  for (let lon = -180; lon < 180; lon += 30) {
    const line = [];
    for (let lat = -90; lat <= 90; lat += 3) line.push(surfacePoint(lon, lat));
    gridLines.push(line);
  }

  const projected = [0, 0, 0];
  const project = (point, sinAngle, cosAngle) => {
    const [sinLat, cosLat, sinLon, cosLon] = point;
    const sinDelta = sinLon * cosAngle - cosLon * sinAngle;
    const cosDelta = cosLon * cosAngle + sinLon * sinAngle;
    projected[0] = centerX + radius * cosLat * sinDelta;
    projected[1] = centerY - radius * (sinLat * cosTilt - cosLat * cosDelta * sinTilt);
    projected[2] = sinLat * sinTilt + cosLat * cosTilt * cosDelta;
    return projected;
  };

  const draw = () => {
    const angle = (22 + elapsed / revolutionMs * 360) * rad;
    const sinAngle = Math.sin(angle);
    const cosAngle = Math.cos(angle);
    context.clearRect(0, 0, 700, 540);
    context.beginPath();
    context.arc(centerX, centerY, radius, 0, Math.PI * 2);
    context.fillStyle = background;
    context.fill();
    context.strokeStyle = 'rgba(144,220,226,.36)';
    context.lineWidth = 1;
    context.stroke();

    context.beginPath();
    for (const line of gridLines) {
      let drawing = false;
      for (const point of line) {
        const [x, y, depth] = project(point, sinAngle, cosAngle);
        if (depth <= 0.02) { drawing = false; continue; }
        if (drawing) context.lineTo(x, y);
        else context.moveTo(x, y);
        drawing = true;
      }
    }
    context.strokeStyle = 'rgba(118,203,211,.13)';
    context.lineWidth = .8;
    context.stroke();

    const dim = new Path2D();
    const medium = new Path2D();
    const bright = new Path2D();
    for (const point of landPoints) {
      const [x, y, depth] = project(point, sinAngle, cosAngle);
      if (depth <= .04) continue;
      const path = depth > .67 ? bright : depth > .34 ? medium : dim;
      const dotRadius = .78 + .45 * depth;
      path.moveTo(x + dotRadius, y);
      path.arc(x, y, dotRadius, 0, Math.PI * 2);
    }
    context.fillStyle = 'rgba(121,208,213,.34)';
    context.fill(dim);
    context.fillStyle = 'rgba(149,226,228,.55)';
    context.fill(medium);
    context.fillStyle = 'rgba(169,241,240,.76)';
    context.fill(bright);

    context.beginPath();
    context.arc(centerX, centerY, radius, 0, Math.PI * 2);
    context.strokeStyle = 'rgba(178,235,237,.15)';
    context.lineWidth = 7;
    context.stroke();
  };

  const shouldRun = () => context && inView && !document.hidden && !motion.matches;
  const tick = (time) => {
    frame = 0;
    if (!shouldRun()) return;
    if (previousTime) elapsed = (elapsed + time - previousTime) % revolutionMs;
    previousTime = time;
    if (!previousDraw || time - previousDraw >= frameIntervalMs - 1) {
      draw();
      previousDraw = time;
    }
    frame = requestAnimationFrame(tick);
  };

  const sync = () => {
    if (motion.matches) {
      globeArt.classList.remove('globe-live');
    } else if (context) {
      globeArt.classList.add('globe-live');
    }
    if (shouldRun()) {
      if (!frame) frame = requestAnimationFrame(tick);
    } else {
      if (frame) cancelAnimationFrame(frame);
      frame = 0;
      previousTime = 0;
      previousDraw = 0;
    }
  };

  const loadGlobe = async () => {
    if (loading || context || motion.matches) return;
    loading = true;
    try {
      const response = await fetch('assets/globe-points.json');
      if (!response.ok) throw new Error('Globe data unavailable');
      landPoints = (await response.json()).map(([lon, lat]) => surfacePoint(lon, lat));
      canvas = document.createElement('canvas');
      canvas.className = 'globe-canvas';
      canvas.width = 700;
      canvas.height = 540;
      canvas.setAttribute('aria-hidden', 'true');
      context = canvas.getContext('2d', { alpha: true });
      if (!context) throw new Error('Canvas unavailable');
      background = context.createRadialGradient(centerX, centerY, 20, centerX, centerY, radius);
      background.addColorStop(0, 'rgba(26,74,85,.23)');
      background.addColorStop(.8, 'rgba(18,52,64,.18)');
      background.addColorStop(1, 'rgba(101,203,210,.1)');
      globeImage.after(canvas);
      draw();
      sync();
    } catch {
      // The original SVG remains as the safe visual fallback.
    } finally {
      loading = false;
    }
  };

  const observer = new IntersectionObserver(([entry]) => {
    inView = entry.isIntersecting;
    if (inView) loadGlobe();
    sync();
  });
  observer.observe(globeArt);
  document.addEventListener('visibilitychange', sync);
  motion.addEventListener('change', () => { loadGlobe(); sync(); });
}
