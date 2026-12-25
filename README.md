# Casa Grande Hotel Resort & Spa — redesign

Redesign do site do Casa Grande Hotel Resort & Spa (Praia da Enseada, Guarujá), feito a partir do design no Figma: HTML responsivo puro, um HTML por página, um CSS geral + um CSS por página.

## Páginas

- `index.html` — Home (suítes, gastronomia com abas de restaurantes, experiências, Instagram, eventos)
- `o-resort.html` — O Resort
- `estruturas.html` — Estruturas (carrossel de imagens com lightbox)
- `acomodacoes.html` — Acomodações
- `suite.html` + `suite-*.html` — Suítes: Standard, Premium, Premium Varanda, Luxo, Luxo Varanda, Master, Master Varanda e Chalé

## Estrutura

- `css/` — `geral.css` (tokens, nav, footer, componentes) + um CSS por página
- `css-exemplos/` — CSS exportado do Figma, referência de layout (proporções, spacing, fontes)
- `prints/` — prints dos frames do Figma
- `public/` — imagens (WebP), ícones SVG, social cards de SEO em `public/social/`
- `fonts/` — PP Neue World (trial oficial; publicar exige licença web)

## Rodar local

```bash
python3 -m http.server 8000
# abrir http://localhost:8000
```

## Deploy

Vercel, framework "Other", sem build: `vercel.json` com cleanUrls e cache de assets; `.vercelignore` deixa prints, CSS de referência e JPGs originais fora do deploy.

## SEO

Canonical, Open Graph/Twitter com social card próprio por página (inclusive por suíte), JSON-LD Hotel, `sitemap.xml`, `robots.txt`, favicon e manifest.
