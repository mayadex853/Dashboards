import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://readyanddone.co',
  integrations: [sitemap({ filter: (page) => !page.includes('/thanks') })],
  build: { inlineStylesheets: 'always' },
});
