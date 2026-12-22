import raw from '../data/freebies.json';
import { bySlug } from './products';

export interface Freebie {
  slug: string; title: string; subtitle: string; metaTitle: string; description: string;
  keyword: string; intro: string; button: string; product: string; productPitch: string;
  action: string; emailField: string;
}
// Only freebies with a Kit form action are live; the rest stay hidden until you add their action URL.
export const freebies = (raw as Freebie[]).filter((f) => f.action);
export const freebieBySlug = (s: string) => freebies.find((f) => f.slug === s);
export const freebieImages = import.meta.glob<{ default: ImageMetadata }>('/src/assets/freebies/*.webp', { eager: true });
export const freebieImage = (f: Freebie) => freebieImages[`/src/assets/freebies/${f.slug}.webp`]?.default;
export const freebieProduct = (f: Freebie) => bySlug(f.product);
