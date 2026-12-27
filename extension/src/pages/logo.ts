import { LOGOS } from '../platforms/logos.ts';
import type { PlatformId } from '../types.ts';

const SVG = 'http://www.w3.org/2000/svg';

/** A site's logo. It takes its colour from the nearest element with `data-platform`. */
export function logo(id: PlatformId): SVGElement {
  const svg = document.createElementNS(SVG, 'svg');
  const path = document.createElementNS(SVG, 'path');
  svg.setAttribute('viewBox', '0 0 24 24');
  svg.setAttribute('aria-hidden', 'true');
  path.setAttribute('d', LOGOS[id] ?? '');
  svg.append(path);
  return svg;
}
