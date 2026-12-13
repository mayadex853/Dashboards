import raw from '../data/products.json';
import type { ImageMetadata } from 'astro';
import { site } from '../config';
import { categories } from './categories';

export type Product = (typeof raw)[number];

export const products: Product[] = raw as Product[];

const images = import.meta.glob<{ default: ImageMetadata }>('/src/assets/products/*.jpg', { eager: true });

export function productImage(p: Product): ImageMetadata | undefined {
  return images[`/src/assets/products/${p.image}`]?.default;
}

/** Direct listing URL if set in products.json, otherwise a search inside the ReadyAndDone Etsy shop. */
export function etsyUrl(p: Product): string {
  return p.url || `${site.etsyShop}?search_query=${encodeURIComponent(p.title)}`;
}

export const bySlug = (slug: string) => products.find((p) => p.slug === slug);
export const featured = () => products.filter((p) => p.featured);
export const price = (p: Product) => `$${p.price.toFixed(2).replace(/\.00$/, '')}`;

export function grouped() {
  return categories.map((c) => ({
    ...c,
    groups: c.groups
      .map((g) => ({
        name: g,
        items: products.filter((p) => p.category === c.slug && p.group === g),
      }))
      .filter((g) => g.items.length),
  }));
}
