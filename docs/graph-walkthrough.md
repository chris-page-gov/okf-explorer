# Walk through the Explorer graph

Use two examples to inspect a relationship, filter the graph and open a stack.
A node represents a record or a group. A line between records represents a
relationship. Its arrow shows the direction and its label names the relationship.

## Find who spoke and where the speech was recorded

1. [Open Lord Hendy's Railways Bill contribution in Graph](https://chris-page-gov.github.io/okf-explorer/explore/?bundle=https%3A%2F%2Fchris-page-gov.github.io%2Fokf-hansard%2Fgraph%2Fokf-explorer.json&view=graph#dataset/contribution/lords-2026-11-18-debate-5ee3bf1a-449e-4d6d-a0ce-f725ce734996-f67a48a0-224d-4e60-be4b-04dfc18b977e.md).
   Wait for the relationship index to load. The graph centres on a House
   of Lords contribution about the Railways Bill.
2. In the **Relationships** list below the graph, select the row labelled
   **is attributed to**. In the right-hand card, the **Relationship** tab
   shows the direction from the contribution to the member. The predicate
   is `urn:okf:hansard:vocab:spokenBy`.
3. Check **Authority source** and **Relationship evidence and provenance**.
   The authority source links to the parliamentary debate data. The
   derivation identifies a source field. Use **Source** and **Target** in
   the card to inspect the two endpoints.
4. Select the **is recorded in** row to follow the contribution to its
   debate. Compare it with **has recorded capacity** and **mentions**.
   These labels answer different questions about the same contribution.

Drag the graph background to pan. Use **+** and **−** to zoom, and select the
percentage to reset the view. Use the relationship list if the lines are
close together.

## Filter the view and open a Hansard stack

1. [Open the Hansard graph for “Railways bill”](https://chris-page-gov.github.io/okf-explorer/explore/?bundle=https%3A%2F%2Fchris-page-gov.github.io%2Fokf-hansard%2Fgraph%2Fokf-explorer.json&view=graph&q=Railways+bill#overview).
   Wait for the record index to load. The search is already filled in and
   Explorer groups matching records by type. A count on a stack shows how
   many records it groups.
2. Select the **Contribution** stack once to open it. Select a contribution
   node to read its details. Check the summary below the graph for how many
   members are shown. For a large stack, Explorer shows a limited set of
   members. Open a different stack to switch groups.
3. To narrow the records in scope, open **Facets** in the left panel. Expand
   **publisher family** and select **central government**. The count above
   the graph shows how many records are highlighted and how many are in scope.
4. Select **Keep highlighted** to limit the graph to the highlighted records.
   Use **Undo keep** to restore the previous scope. Clear the facet selection
   with **Clear filters** and remove the search text with **Clear search**.
5. The graph toolbar has display controls of its own. Select **Nodes** and
   use the node-type key to toggle types. In graphs that show **Authority**
   controls, toggle an authority to hide
   or show relationships with that authority. The toolbar's **Relationships**
   control switches the key to relationship groups. Select a group there to
   inspect it.

Use **Copy link to this view** if you want to return to the current graph
state or share it. For search and facet behaviour in more detail, see
[Use Explorer](use-okf-explorer.md).
