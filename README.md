# Cat Hand Game

A simple WebAssembly-powered cat paw clicker game built with AssemblyScript.

## Setup

```bash
npm install
npm run build
npm start
```

## Deploy to Netlify

1. Connect your GitHub repo to Netlify
2. Netlify will automatically detect the config from `netlify.toml`
3. Build command: `npm install && npm run build`
4. Publish directory: `public`

## Tech Stack

- **AssemblyScript** - TypeScript-like language that compiles to WebAssembly
- **WebAssembly** - For high-performance game logic
- **Vanilla JS** - For DOM manipulation and WASM loading
- **Netlify** - For deployment
