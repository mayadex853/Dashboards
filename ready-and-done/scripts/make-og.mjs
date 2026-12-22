// Regenerates public/og-default.png (the default social-share image).
import sharp from 'sharp';

const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630">
<rect width="1200" height="630" fill="#FAF7F2"/>
<rect width="24" height="630" fill="#1F4D45"/>
<g transform="translate(90,120)"><rect width="96" height="96" rx="20" fill="#1F4D45"/>
<path d="M26 50l15 15 30-33" fill="none" stroke="#FAF7F2" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>
<text x="90" y="330" font-family="Helvetica, Arial, sans-serif" font-weight="800" font-size="104" fill="#1F2B2A">Ready and Done</text>
<text x="90" y="410" font-family="Helvetica, Arial, sans-serif" font-size="40" fill="#1F4D45">Practical Printables for Home, Family &amp; Everyday Life</text>
<text x="90" y="500" font-family="Helvetica, Arial, sans-serif" font-size="34" fill="#B8432A">Less figuring it out. More getting it done.</text>
</svg>`;

await sharp(Buffer.from(svg)).png().toFile(new URL('../public/og-default.png', import.meta.url).pathname);
console.log('wrote public/og-default.png');
