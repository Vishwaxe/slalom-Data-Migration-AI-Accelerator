---
name: salesforce-data-migration
description: Use Salesforce MCP for read-only data profiling, source-to-target field mapping, and dependency-based migration wave planning. Deliver the assessment as Excel, Word, or a Slalom-branded HTML microsite.
---

# Salesforce Data Migration

Use this skill to assess Salesforce data before migration. All Salesforce MCP access in this workflow is read-only.

## Workflow selection

Read the guide for each workflow the user requests. Each guide defines the deliverable structure and workflow checks.

| Workflow | Use when the user needs | Guide | Optional template |
| --- | --- | --- | --- |
| Profiling | Record counts, completeness, duplicates, or other aggregate data quality measures for an object. | [Profiling guide](Profiling/profiling.md) | [Salesforce data profile.xlsx](templates/Salesforce%20data%20profile.xlsx) |
| Mapping | Source-to-target field matches, transformation rules, or picklist mappings. | [Mapping guide](Mapping/mapping.md) | [Salesforce mapping.xlsx](templates/Salesforce%20mapping.xlsx) |
| Wave planning | A load sequence based on parent-child dependencies for objects supplied in a list or screenshots. | [Wave planning guide](Wave-Planning/wave-planning.md) | [Salesforce wave plan.docx](templates/Salesforce%20wave%20plan.docx) |

For a microsite, also read the [Slalom microsite guide](Microsite/microsite.md). It uses the same assessment evidence and deliverable structure.

## Workflow

### Phase 1 — Confirm scope

1. Identify the requested workflow, Salesforce MCP connection names, object API names or scope inputs, and output path and format.
2. Preserve the requested source-to-target direction for mapping. For wave planning, identify the org being described and its role in the migration when known. Ask only when missing information materially affects the assessment.

### Phase 2 — Gather Salesforce evidence

1. Inspect the available MCP tools and verify the org identities against the named connections when exposed. Retrieve the live object descriptions needed for the chosen workflow.
2. Use aggregate SOQL for profiling and keep record-level values out of the workbook. For mapping, compare the two described schemas. For wave planning, verify lookup targets and requiredness for the scoped objects.
3. If a required read fails, identify the connection and the missing evidence. Mark affected counts, mappings, or dependencies as unavailable or provisional. Keep credentials, OAuth tokens, and callback URLs out of artifacts and the repository.

### Phase 3 — Build the deliverable

Follow the structure in the selected guide. Use the spreadsheet or document skill when available. Record the org or connection, assessed scope, and evidence behind conclusions. Save the deliverable at the requested path in the requested format.

For HTML output, prepare the verified results in the [microsite input format](Microsite/microsite.md) and run [the renderer](Microsite/render.py) with the authorized Slalom brand pack. Return the generated `index.html` and identify its output folder.

### Phase 4 — Verify and hand off

Reopen the saved file and check its content and layout. For profiles, reconcile counts and any monthly totals. For mappings, reconcile field coverage and flag unresolved rules. For wave plans, reconcile the scoped object list and verify that each required parent precedes its child or is recorded as a prerequisite or hold. In the handoff, state what was verified and identify any remaining gaps.

For a microsite, verify that the brand assets load locally and that the tables and any wave navigation remain usable at narrow viewport widths.
