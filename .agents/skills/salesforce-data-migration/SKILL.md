---
name: salesforce-data-migration
description: Use Salesforce MCP for read-only migration assessment. Profile object data or map source-to-target fields in Excel, or turn a Salesforce object list or screenshots into a Word migration wave plan based on parent-child dependencies.
---

# Salesforce Data Migration

Choose the reference that matches the request.

- [Excel data profiling](Profiling/profiling.md) covers aggregate SOQL and the profile workbook layout. Keep record-level values out of profiles.
- [Excel semantic field mapping](Mapping/mapping.md) covers mapping evidence and the mapping workbook layout. Preserve the requested source-to-target direction.
- [Word migration wave planning](Wave-Planning/wave-planning.md) covers scoped objects, live lookup metadata, dependency ordering, and cutover checks.

1. Identify the named Salesforce MCP connections, scoped objects, and requested output path. Use the named connections and verify their org identity when exposed. Clarify material ambiguities that the request and available connections do not resolve.
2. Inspect the selected tools' argument schemas and retrieve the relevant live object descriptions. Use Salesforce reads only. If authorization or permissions prevent a required read, name the affected connection and identify which evidence is missing. Keep credentials, OAuth tokens, and callback URLs out of artifacts and the repository.
3. Use the spreadsheet or document skill when available. Save in the requested format and location, reopen the result, and verify the content and layout. Report decisions made from the evidence and any material gaps.
