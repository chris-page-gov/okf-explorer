import { always, eventually } from '@antithesishq/bombadil';
import { actions, extract, registerCustomAction, type ActionTemplate } from '@antithesishq/bombadil/browser';
import { noUncaughtExceptions } from '@antithesishq/bombadil/browser/defaults/properties';

import { onsFacetFixtureRecords } from '../ui/fixtures/ons-facets.fixture.ts';

export { noUncaughtExceptions };

const geography = '[data-facet-key="geography_level"]';
const toolbar = '.exploration-toolbar';
const views = 'nav[aria-label="Views"]';
const graph = '[aria-label="Large corpus graph"]';
const details = '[data-panel="details"]';
const recordPrefix = 'dataset/ons-record-';
const publisherRoute = 'publisher/office-for-national-statistics';

const explorer = extract(({ document, window, navigationHistory }) => {
  const url = new URL(window.location.href);
  const route = decodeURIComponent(url.hash.slice(1));
  const summary = document.querySelector(`${toolbar} .toolbar-summary strong`)?.textContent?.trim() ?? '';
  const counts = /^(\d+) highlighted \/ (\d+) in scope$/.exec(summary);
  const toolbarButtons = Array.from(document.querySelectorAll<HTMLButtonElement>(`${toolbar} button:not(:disabled)`));
  const fixtureLoaded = document.querySelector('.title-block > p')?.textContent?.trim() === 'ONS facet interaction fixture';
  const search = document.querySelector('.retrieval-control .search-input');
  const geographyToggle = document.querySelector(`${geography} .facet-toggle:not(:disabled)`);
  const isLoading = summary === 'Updating…' || summary === 'Choose a facet value'
    || Boolean(document.querySelector('.retrieval-control .search-status, .status[role="status"]'));

  return {
    route,
    view: url.searchParams.get('view') ?? 'reader',
    exploration: url.searchParams.get('explore'),
    negativeControl: url.searchParams.has('bombadil-negative'),
    fixtureLoaded,
    settled: fixtureLoaded && Boolean(search) && !isLoading,
    highlighted: counts ? Number(counts[1]) : null,
    total: counts ? Number(counts[2]) : null,
    summary,
    detail: document.querySelector(`${details} .detail h2`)?.textContent?.trim() ?? '',
    canOpenGeography: geographyToggle?.getAttribute('aria-expanded') === 'false',
    values: Array.from(document.querySelectorAll<HTMLButtonElement>(`${geography} .facet-values [data-facet-value]`))
      .map(button => button.dataset.facetValue ?? ''),
    canKeep: toolbarButtons.some(button => button.textContent?.trim() === 'Keep unhighlighted'),
    undoLabel: toolbarButtons.find(button => button.textContent?.trim().startsWith('Undo keep ('))?.textContent?.trim() ?? '',
    graphRoutes: Array.from(document.querySelectorAll(`${graph} .graph-node-label`))
      .map(label => label.getAttribute('data-label-route') ?? '')
      .filter(value => value !== route && (value.startsWith(recordPrefix) || value === publisherRoute))
      .slice(0, 4),
    canRecenter: url.searchParams.has('graph.center')
      && Array.from(document.querySelectorAll(`${details} button:not(:disabled)`))
        .some(button => button.textContent?.trim() === 'Graph'),
    canGoBack: navigationHistory.back.some(entry => {
      const previous = new URL(entry.url);
      return previous.origin === url.origin && previous.pathname === url.pathname;
    })
  };
});

const activate = registerCustomAction('activate', async (document, _window, selector: string, label: string) => {
  const element = Array.from(document.querySelectorAll(selector))
    .find(candidate => !label || candidate.textContent?.trim() === label);
  if (!element || element.matches(':disabled')) throw new Error(`Explorer control unavailable: ${label || selector}`);
  if (element instanceof HTMLElement) element.click();
  else element.dispatchEvent(new MouseEvent('click', { bubbles: true }));
});

export const exploreFacetsAndGraph = actions((): ActionTemplate[] => {
  const state = explorer.current;
  if (!state.settled) return ['Wait'];

  return [
    'Reload',
    ...(state.canGoBack ? ['Back' as const] : []),
    ...(state.canOpenGeography ? [activate(`${geography} .facet-toggle`, '')] : []),
    ...state.values.map(value => activate(`${geography} .facet-values [data-facet-value=${JSON.stringify(value)}]`, '')),
    ...(state.canKeep ? [activate(`${toolbar} button`, 'Keep unhighlighted')] : []),
    ...(state.undoLabel ? [activate(`${toolbar} button`, state.undoLabel)] : []),
    activate(`${views} button`, state.view === 'graph' ? 'Reader' : 'Graph'),
    ...(state.canRecenter ? [activate(`${details} button`, 'Graph')] : []),
    ...state.graphRoutes.map(route => activate(`${graph} .graph-node-label[data-label-route=${JSON.stringify(route)}]`, ''))
  ];
});

type GeographySelection = { geography_level?: string[] };
type Exploration = {
  preview: GeographySelection;
  reductions: { mode: 'remove' | 'keep'; selection: GeographySelection }[];
};

function readExploration(raw: string | null): Exploration {
  return raw ? JSON.parse(raw) : { preview: {}, reductions: [] };
}

const fixtureTitles = new Map(onsFacetFixtureRecords.map(record => [record.route, record.title]));

export const fixtureSettles = always(() =>
  explorer.current.settled || eventually(() => explorer.current.settled).within(15, 'seconds')
);

export const recordDetailsMatchRoute = always(() => {
  const { settled, route, detail } = explorer.current;
  return !settled || !route.startsWith(recordPrefix) || detail === fixtureTitles.get(route);
});

export const countsMatchFixture = always(() => {
  const state = explorer.current;
  // Explorer renders the count toolbar after a selection or reduction.
  if (!state.settled || (!state.exploration && !state.summary)) return true;
  const { preview, reductions } = readExploration(state.exploration);
  const scoped = onsFacetFixtureRecords.filter(record => reductions.every(({ mode, selection }) =>
    Boolean(selection.geography_level?.includes(record.facetValues.geography_level)) === (mode === 'keep')
  ));
  const selection = preview.geography_level ?? [];
  const highlighted = scoped.filter(record => selection.includes(record.facetValues.geography_level)).length;
  // Exercise the same property with a deliberately wrong count after a real facet action.
  const total = scoped.length + (state.negativeControl && selection.length ? 1 : 0);
  return state.total === total && state.highlighted === highlighted;
});
