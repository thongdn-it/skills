# Frontend verification fixture

The React app uses Vite; the Next app uses the App Router. Both share a typed
filter and accessible client panel. React serves its mock API through Vite
middleware in development; Next serves a route handler. Neither uses real data.

~~~sh
npm ci
npm run dev:react
npm run dev:next
~~~

Open ports 4173 and 4174 respectively. Run lint, typecheck, test, build and
test:e2e as listed in the frontend guide. Browser tests cover keyboard input,
narrow and wide layouts, empty results, retry, late responses and automated
accessibility checks with enlarged text. Screenshots and failure traces go to
ignored test-results. Automated checks do not replace a human accessibility
review. Browser and server processes are isolated by Playwright.

For a hosted preview, provide authorized project configuration and an API
implementation for the static React build. The Next health endpoint is
/api/health. Docker requires a separate installed runtime.

For an authorized local Docker check, build with a commit tag and run locally:

~~~sh
docker build -t frontend-fixture:local .
docker run --rm -e FIXTURE_ENABLED=true -p 127.0.0.1:3000:3000 frontend-fixture:local
curl --fail http://127.0.0.1:3000/api/health
~~~

Use the actual commit SHA instead of local for release evidence. The base image
is pinned to a multi-platform manifest digest. Check image contents and restart
the container before recording its digest.
