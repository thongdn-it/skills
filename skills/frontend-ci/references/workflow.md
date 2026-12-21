# Application CI example

Adapt scripts to the project. This example assumes npm, a committed lockfile,
Node 22, and a Playwright script named test:e2e. Place the YAML in
.github/workflows/app-ci.yml in the application repository. Pin actions to
reviewed commit SHAs according to repository policy.

~~~yaml
name: App checks
on: [pull_request, push]
permissions:
  contents: read
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '22'
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm run typecheck
      - run: npm run test
      - run: npm run build
      - run: npx playwright install --with-deps chromium
      - run: npm run test:e2e
      - uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: browser-report
          path: playwright-report/
          retention-days: 7
          if-no-files-found: ignore
~~~

A preview job must depend on checks and use a separately configured protected
environment. Restrict secrets to trusted events and authorized branches.
Do not run untrusted PR code with deployment credentials. Verify environment
protection in GitHub before relying on it. Production requires separate approval.

The complete gated example is in [app-ci.yml](app-ci.yml). Copy it into the application
repository after reviewing its scripts and configuring the protected preview
environment. Set the repository variable PREVIEW_ENABLED only after authorizing
the project and branch.
Configure the Vercel project variables and token in that environment. The job
requires successful checks and a push to develop. Verify the actual deployment
SHA and URL after a permitted run. Missing configuration fails before deployment.
