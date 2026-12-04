import { defineConfig, mergeConfig } from 'vitest/config';
import baseConfig from './vite.config.ts';
import { getOnsFacetFixtureResponse } from './tests/ui/fixtures/ons-facets.fixture.ts';

const onsFixtureMiddleware = {
  name: 'bombadil-ons-facet-fixture',
  enforce: 'pre' as const,
  configureServer(server: import('vite').ViteDevServer) {
    server.middlewares.use((request, response, next) => {
      const pathname = new URL(request.url ?? '/', 'http://localhost').pathname;
      const prefix = '/__bombadil__/ons';
      if (pathname !== prefix && !pathname.startsWith(`${prefix}/`)) return next();
      void getOnsFacetFixtureResponse(pathname.slice(prefix.length) || '/')
        .then(({ body, status }) => {
          response.statusCode = status;
          response.setHeader('content-type', 'application/json; charset=utf-8');
          response.end(body);
        })
        .catch(next);
    });
  }
};

export default defineConfig(mergeConfig(baseConfig, { plugins: [onsFixtureMiddleware] }));
