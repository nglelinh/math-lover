# Login with Mezon on Cloudflare Pages

Optional login for this Jekyll course site, plus a page gate (who must log in to read which pages).
It follows the official Mezon guide: <https://mezon.ai/docs/developer/oauth2/authorization-code-flow/>
(claims: <https://mezon.ai/docs/developer/oauth2/claims-and-id-tokens/>).

GitHub Pages stays as it is (workflow unchanged, `baseurl: /math-lover`, login off).
The Cloudflare Pages build serves the site from the domain root and turns login on.

## What is in the repo

| Path | Purpose |
|---|---|
| `functions/auth/login.js` | `GET /auth/login?return=/path` -> Mezon `/oauth2/auth` with `state` + PKCE `S256`, scope `openid`. State and verifier travel in a short-lived (10 min) AES-GCM-encrypted HttpOnly cookie `mz_tx`. |
| `functions/auth/callback.js` | Checks `state`, `POST /oauth2/token` (form-urlencoded, `client_secret_post`, `code_verifier`), reads `/userinfo`, sets the session cookie, returns to the page. |
| `functions/auth/me.js`, `logout.js` | `GET /auth/me` (who am I), `POST /auth/logout` (clear cookie). |
| `functions/_middleware.js` | The page gate. |
| `functions/_lib/config.js` | **The config file**: public vs login paths, extensions, cookie name. |
| `functions/_lib/mezon.js` | Shared helpers (signing, cookies, path rules). |
| `_includes/mezon-login.html`, `public/js/mezon-login.js`, `public/css/mezon-login.css` | Button / user badge in the header. |
| `login.html` | Public `/login/` page where unauthenticated visitors land. |
| `_config.yml` / `_config.cloudflare.yml` | `mezon_login.enabled` is false on GitHub Pages, true in the Cloudflare build. |
| `_routes.json` | Tells Pages which paths do **not** invoke Functions (`/public/*`, `/img/*`). Keep it consistent with `publicPaths` in the config. |
| `tests/mezon-auth/auth.test.mjs` | Unit tests: `node --test tests/mezon-auth/auth.test.mjs` |

Session: HMAC-signed cookie `mz_session` (HttpOnly, Secure, SameSite=Lax, 7 days, `SESSION_TTL_SECONDS` to change).
It holds only `user_id`, username, display name and avatar. **Email is never stored.** Users are keyed on `user_id`, not `mezon_id`.
`id_token` verification is not needed because the profile comes from `/userinfo` over TLS (the docs allow either).

## Current deployment

- Cloudflare Pages project `math-lover` (direct upload), live at <https://math-lover.pages.dev/>.
- Redeploy from the Mac: `bundle exec jekyll build --config _config.yml,_config.cloudflare.yml && npx wrangler pages deploy _site --project-name math-lover --branch main`
  (run from the repo root so `functions/` is uploaded too).
- Automatic deploys: `.github/workflows/cloudflare-pages.yml` runs on every push to `main` once the repo secret
  `CLOUDFLARE_API_TOKEN` (Cloudflare API token with "Cloudflare Pages: Edit") exists; until then it skips itself.
- Secrets are set with `npx wrangler pages secret put <NAME> --project-name math-lover` (value from stdin).

## One-time setup (only the account owner can do this)

1. **Mezon app and redirect URI.** <https://mezon.ai/developers/applications> -> your app -> **OAuth2** tab:
   - Redirects: add `https://<project>.pages.dev/auth/callback` (exact; add the custom-domain one too if you use one,
     e.g. `https://learn.example.com/auth/callback`; for local tests `http://localhost:8788/auth/callback`).
   - OAuth2 URL Generator -> Scopes: enable `openid`, save.
   - Copy the **Client ID**; **Reset secret** to create the **Client Secret** (needs one redirect saved first).
2. **Create the Cloudflare Pages project** (dashboard -> Workers & Pages -> Create -> Pages -> Import a Git repository -> `nglelinh/math-lover`).
   Docs: <https://developers.cloudflare.com/pages/framework-guides/deploy-a-jekyll-site/>
   - Production branch: `main` (merge this feature branch first)
   - Build command: `bundle exec jekyll build --config _config.yml,_config.cloudflare.yml`
   - Build output directory: `_site`
   - Build env vars: `JEKYLL_ENV=production`, `RUBY_VERSION=3.2.2` (or any 3.x that `bundle install` accepts; the CI uses 3.1)
   The project name decides the domain `https://<project>.pages.dev`. Put that domain into `url:` in `_config.cloudflare.yml`.
3. **Secrets** (project -> Settings -> Variables and Secrets, Production and Preview, choose "Secret" type):
   `MEZON_CLIENT_ID`, `MEZON_CLIENT_SECRET`, `SESSION_SECRET` (random: `openssl rand -base64 48`). Then redeploy.
   Until all three exist the gate is off (site served as-is) and `/auth/*` answers 500 "not configured".
4. **Optional:** custom domain (Pages project -> Custom domains), then add its `/auth/callback` to Mezon.

Preview deployments (`<hash>.<project>.pages.dev`) use a different origin, so login only works there if that exact callback is
registered in Mezon, or if you set `MEZON_REDIRECT_URI` to the production callback (then login returns to production).

## baseurl

GitHub Pages serves under `/math-lover/`, Cloudflare Pages under `/`. `_config.cloudflare.yml` overrides `baseurl: ""` and `imgurl: /img`;
templates already use `{{ site.baseurl }}`. The `/auth/*` endpoints always sit at the domain root, whatever `baseurl` is.
If a lesson still hardcodes `/math-lover/...` it will 404 on Cloudflare; the main build was checked and no such link was found in layouts/includes/plugins.

## Gate rules (`functions/_lib/config.js`)

- `defaultAccess: 'login'` (everything needs login) with public: home `/`, pagination, `/public/`, `/img/`, `robots.txt`, sitemaps, `/login/`, `/auth/`,
  and common asset extensions. Lessons under `/contents/` therefore need a Mezon login.
- Switch to `defaultAccess: 'public'` and list protected prefixes in `loginPaths` instead (e.g. `['/contents/vi/']`). Longest matching rule wins.
- `gateEnabled: false` keeps login available but protects nothing.
- Anonymous page requests get `302 /login/?return=<path>`; other requests get 401. Protected pages are sent with `Cache-Control: private, no-store`.
- The older client-side password gate (`access_gate`) is separate and still on; see the comment in `_config.cloudflare.yml` to switch it off.

## Local test

```bash
cp .dev.vars.example .dev.vars        # fill in real values; git-ignored
bundle exec jekyll build --config _config.yml,_config.cloudflare.yml
npx wrangler pages dev _site --port 8788
node --test tests/mezon-auth/auth.test.mjs
```

## Reuse in another course repo

1. Copy `functions/`, `_routes.json`, `login.html`, `_includes/mezon-login.html`, `public/js/mezon-login.js`, `public/css/mezon-login.css`,
   `.dev.vars.example`, `_config.cloudflare.yml`, and `tests/mezon-auth/`.
2. In its layout: `{% include mezon-login.html %}` in the header; the CSS `<link>` in `<head>` and
   `<script src="{{ site.baseurl }}/public/js/mezon-login.js" defer></script>` before `</body>` (each wrapped in `{% if site.mezon_login.enabled %}`).
3. In `_config.yml`: the `mezon_login:` block (enabled false), and `exclude: [functions, tests, MEZON_LOGIN.md]`, `include: [_routes.json]`.
   Add `.dev.vars` and `.wrangler/` to `.gitignore`.
4. Edit `functions/_lib/config.js` public/login paths for that course and `_routes.json` excludes to match its asset folders.
5. Create a Pages project for it, set the same three secrets (the same Mezon app can be reused: add that project's `/auth/callback` as another redirect, if the portal allows several).

## Limits / unknowns

- The docs do not say whether one app may register several redirect URIs, or whether `http://localhost` is accepted beyond "must begin with http:// or https://".
- Sessions are stateless: logout clears the cookie, but a copied cookie stays valid until it expires. Mezon's end-session and revoke endpoints are not used (no `offline` scope, no refresh token).
- Pages Functions are invoked for every path not excluded in `_routes.json`; static-only Pages traffic is free and unlimited, Functions requests count toward Cloudflare's Functions quota
  (<https://developers.cloudflare.com/pages/functions/routing/>).
- Cloudflare also offers Workers Static Assets as the successor to Pages; this setup uses Pages as requested.
