import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://readyanddone.co',
  integrations: [sitemap()],
  build: { inlineStylesheets: 'always' },
});
