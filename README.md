# Slalom Data Migration AI Accelerator

A Codex skill for Salesforce migration assessment with read-only Salesforce MCP access. It produces Excel profiles and field mappings, and Word migration wave plans.

1. Clone this repository and open it as a Codex project.
2. Make the Salesforce MCP connections for your assessment available in Codex.
3. Invoke `$salesforce-data-migration` with one of these prompts. Replace the placeholders with your MCP server names and output path.

   - [Contact data profiling](.agents/skills/salesforce-data-migration/references/workflows.md#contact-data-profile)
   - [Account field mapping](.agents/skills/salesforce-data-migration/references/workflows.md#account-semantic-mapping)
   - [Migration wave planning from screenshots or an object list](.agents/skills/salesforce-data-migration/references/wave-planning.md)

The [skill definition](.agents/skills/salesforce-data-migration/SKILL.md) also supports other Salesforce objects when you specify the fields to profile or the objects to map.
