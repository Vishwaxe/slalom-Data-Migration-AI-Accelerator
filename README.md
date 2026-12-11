# Slalom Data Migration AI Accelerator

A Codex skill for two read-only Salesforce migration assessment tasks. It uses Salesforce MCP to profile an object's data or map its schema to an object in another org and saves the results as an Excel workbook.

1. Clone this repository and open it as a Codex project.
2. Make the Salesforce MCP connections for your assessment available in Codex.
3. Invoke `$salesforce-data-migration` and paste a [Contact profiling or Account mapping prompt](.agents/skills/salesforce-data-migration/references/workflows.md). Replace the placeholders with your MCP server names and output path.

The [skill definition](.agents/skills/salesforce-data-migration/SKILL.md) also supports other Salesforce objects when you specify the fields to profile or the objects to map. Keep generated workbooks in the destination you specify for the assessment.
