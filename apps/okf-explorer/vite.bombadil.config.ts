import type { ServerResponse } from 'node:http';
import { defineConfig, mergeConfig } from 'vitest/config';
import baseConfig from './vite.config.ts';
import { getOnsFacetFixtureResponse } from './tests/ui/fixtures/ons-facets.fixture.ts';
import relationshipComparison from './tests/ui/fixtures/relationship-comparison.fixture.json' with { type: 'json' };

function sendJson(response: ServerResponse, body: string, status = 200) {
  response.statusCode = status;
  response.setHeader('content-type', 'application/json; charset=utf-8');
  response.end(body);
}

const fixtureMiddleware = {
  name: 'bombadil-fixtures',
  enforce: 'pre' as const,
  configureServer(server: import('vite').ViteDevServer) {
    server.middlewares.use((request, response, next) => {
      const pathname = new URL(request.url ?? '/', 'http://localhost').pathname;
      if (pathname === '/__bombadil__/relationships/okf-bundle.json') {
        return sendJson(response, JSON.stringify(relationshipComparison));
      }
      const prefix = '/__bombadil__/ons';
      if (pathname !== prefix && !pathname.startsWith(`${prefix}/`)) return next();
      void getOnsFacetFixtureResponse(pathname.slice(prefix.length) || '/')
        .then(({ body, status }) => sendJson(response, body, status))
        .catch(next);
    });
  }
};

export default defineConfig(mergeConfig(baseConfig, { plugins: [fixtureMiddleware] }));
