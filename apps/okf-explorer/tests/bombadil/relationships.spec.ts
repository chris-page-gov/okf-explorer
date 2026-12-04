import { always, eventually } from '@antithesishq/bombadil';
import { actions, extract, registerCustomAction, type ActionTemplate } from '@antithesishq/bombadil/browser';
import { noUncaughtExceptions } from '@antithesishq/bombadil/browser/defaults/properties';
import fixture from '../ui/fixtures/relationship-comparison.fixture.json' with { type: 'json' };

export { noUncaughtExceptions };

const views = 'nav[aria-label="Views"]';
const graph = 'svg.graph';
const rightPanel = '.right-panel';
const expectedEdges = fixture.relationships.map(relationship => ({
  id: relationship.id,
  key: `${relationship.source}>${relationship.target}:${relationship.kind}`,
  status: relationship.assertion_status
}));

const explorer = extract(({ document, window, navigationHistory }) => {
  const url = new URL(window.location.href);
  const title = document.querySelector('.title-block > p')?.textContent?.trim() ?? '';
  const settled = title === fixture.title && !document.querySelector('[aria-busy="true"]');
  const edges = Array.from(document.querySelectorAll<SVGPathElement>(`${graph} .edge-hit[data-edge]`)).map(hit => ({
    key: hit.getAttribute('data-edge') ?? '',
    status: hit.previousElementSibling?.getAttribute('data-relationship-status') ?? ''
  }));
  const details = Array.from(document.querySelectorAll(`${rightPanel} dl dt`)).map(term => ({
    term: term.textContent?.trim() ?? '',
    value: term.nextElementSibling?.textContent?.trim() ?? ''
  }));
  return {
    settled,
    title,
    view: url.searchParams.get('view') ?? 'reader',
    route: decodeURIComponent(url.hash.slice(1)),
    relationship: url.searchParams.get('inspect.relationship') ?? '',
    graphVisible: Boolean(document.querySelector(graph)),
    linksVisible: Boolean(document.querySelector('.links-view')),
    edgeCount: edges.length,
    edges,
    details,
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

export const fixtureSettles = always(() =>
  explorer.current.settled || eventually(() => explorer.current.settled).within(15, 'seconds')
);

export const declaredRelationshipsReachGraph = always(() => {
  const state = explorer.current;
  if (!state.settled || state.view !== 'graph') return true;
  if (!state.graphVisible || state.edgeCount !== fixture.relationships.length) return false;
  return expectedEdges.every(expected => state.edges.some(edge =>
    edge.key === expected.key && edge.status === expected.status
  ));
});

export const selectedRelationshipDetailsMatchFixture = always(() => {
  const state = explorer.current;
  if (!state.settled || !state.relationship) return true;
  const id = state.relationship.startsWith('id:') ? state.relationship.slice(3) : '';
  const relationship = fixture.relationships.find(item => item.id === id);
  if (!relationship) return false;
  const value = (term: string) => state.details.find(item => item.term === term)?.value ?? '';
  return value('Type') === relationship.kind
    && value('Source route') === relationship.source
    && value('Target route') === relationship.target
    && value('Assertion ID') === relationship.id
    && value('Assertion status') === relationship.assertion_status
    && (!relationship.rule || value('Rule') === relationship.rule);
});

export const inspectRelationshipsAndViews = actions((): ActionTemplate[] => {
  const state = explorer.current;
  if (!state.settled) return ['Wait'];
  return [
    'Reload',
    ...(state.canGoBack ? ['Back' as const] : []),
    ...['Graph', 'Reader', 'Links'].filter(view => view.toLowerCase() !== state.view)
      .map(view => activate(`${views} button`, view)),
    ...(state.graphVisible ? expectedEdges.filter(edge => state.relationship !== `id:${edge.id}`)
      .map(edge => activate(`${graph} .edge-hit[data-edge=${JSON.stringify(edge.key)}]`, '')) : [])
  ];
});
