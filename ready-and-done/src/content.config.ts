import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(), // becomes the H1
    metaTitle: z.string().optional(), // optional shorter <title> (aim for under 60 chars)
    description: z.string().max(160), // meta description
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    keyword: z.string(), // primary keyword, shown in the template for your own reference/tags
    // Product slugs (from src/data/products.json) to feature as "Shop on Etsy" cards under the post.
    // The first one's image is used as the post hero image.
    products: z.array(z.string()).min(1),
    // Optional freebie slug (from src/data/freebies.json). Shows that freebie's signup box instead of the general one.
    freebie: z.string().optional(),
    heroAlt: z.string().optional(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { blog };
