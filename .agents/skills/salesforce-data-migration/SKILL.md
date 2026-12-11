---
name: salesforce-data-migration
description: Profile Salesforce object data with aggregate queries or build a semantic source-to-target schema mapping across Salesforce orgs using Salesforce MCP. Use for migration assessments that need an Excel workbook, including Contact data quality profiling and Account field mapping.
---

# Salesforce Data Migration

Use [workflows.md](references/workflows.md) for the ready-to-paste prompts, query guidance, and workbook layouts. Read the section for the requested workflow.

1. Identify the requested MCP connection names, object API names, and workbook destination. For a mapping, preserve the requested source and target direction. Use the named connections for Salesforce calls and verify each connection's org identity when the tool exposes it. Ask for a missing connection or mapping direction only if the request and available connections leave it ambiguous.
2. Inspect the selected MCP tools' argument schemas. Retrieve the live object description through each relevant connection. Use Salesforce reads only. If an MCP authorization or permissions failure prevents a required read, name the affected connection and the missing evidence. Keep OAuth credentials, tokens, and callback URLs out of the workbook and repository.
3. For profiling, use SOQL aggregates for completeness, duplicates, and record volume. Keep record-level values out of the workbook. For mapping, use both live schemas, including relationships and picklists where available. State the evidence behind proposed mappings and mark unresolved decisions.
4. Create the requested `.xlsx` workbook. Use the spreadsheet skill if available. Save to the requested path and verify that the saved workbook opens and contains the expected sheets, values, and formatting. Summarize the evidence and any unreadable fields or unverified metadata.
