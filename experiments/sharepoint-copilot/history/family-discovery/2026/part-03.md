# SharePoint tenant setup and discovery — archived record

[Return to the index](../../../EXPERIMENT_PLAN.md) · [Previous part](part-02.md) · [Next part](part-04.md)

---

<a name="entry-09"></a>

## Track A — SharePoint Word records

<a name="entry-10"></a>

### A0. Tenant and evidence controls

1. Use a new experimental library or folder containing only public,
   non-sensitive OKF derivatives.
2. Confirm the site is searchable, the test users have the intended access and
   Restricted SharePoint Search does not block the knowledge source.
3. Give inherited access to at least two authorised users. Record upload time,
   Agent Builder readiness and first successful discovery. Allow the next daily
   tenant-indexing cycle before classifying a new file as unavailable.
4. Use a licensed maker and licensed querying users for this track. Record the
   exact licence, model, tenant, agent version and test date.
5. Configure the agent with only the experimental SharePoint scope. Disable web
   knowledge and other organisational sources. Enable “Only use specified
   sources”, while recognising that Agent Builder prioritises rather than fully
   excludes general model knowledge.
6. Use fresh chats and synthetic situations. Do not enter real citizen data.

<a name="entry-11"></a>

### A1. Positive extraction control

Retain the completed `Apply for a school place` selected-file result as the
known-good control. Repeat it after any material agent configuration change.

<a name="entry-12"></a>

### A2. Baseline folder discovery

1. Generate the 20 current full Word renditions as profile `word-full-v1`.
2. Upload them to `01-baseline-full-records` with default SharePoint metadata.
3. Add the folder, not individual files, as the agent knowledge source.
4. Run the 48-case test set twice. The user must not name, select or attach a
   file.
5. If folder discovery fails, run the 12 hardest cases against a diagnostic
   agent in which the same 20 files are selected individually. Microsoft says
   it searches the full contents of up to 20 specifically selected files. This
   separates folder ranking problems from document comprehension problems.


---

[Return to the index](../../../EXPERIMENT_PLAN.md)
