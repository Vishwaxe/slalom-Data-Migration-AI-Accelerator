# Slalom Data Migration AI Accelerator

A Codex skill for Salesforce migration assessment with read-only Salesforce MCP access. The default deliverable is a Slalom-branded microsite for profiling, mapping, or wave planning. Excel and Word are available as optional outputs.

## Get started in Codex

Clone the repository, or open your existing checkout, as a Codex project.

```bash
git clone https://github.com/Vishwaxe/slalom-Data-Migration-AI-Accelerator.git
cd slalom-Data-Migration-AI-Accelerator
```

Make the Salesforce MCP connections for the assessment available in Codex. Start a chat in the project and paste one of the prompts below. Replace the angle-bracketed placeholders with your MCP connection names, scope, and absolute paths for the Slalom brand pack and a new output directory.

## Workflow catalog

| Workflow | Use it for | Guide | Optional template |
| --- | --- | --- | --- |
| Profiling | Record counts, field completeness, and aggregate quality measurements | [Profiling](.agents/skills/salesforce-data-migration/Profiling/profiling.md) | [Excel profile](.agents/skills/salesforce-data-migration/templates/Salesforce%20data%20profile.xlsx) |
| Mapping | Source-to-target field matches, transformation rules, and picklist value mappings | [Mapping](.agents/skills/salesforce-data-migration/Mapping/mapping.md) | [Excel mapping](.agents/skills/salesforce-data-migration/templates/Salesforce%20mapping.xlsx) |
| Wave planning | A parent-before-child load sequence based on an object list or screenshots | [Wave planning](.agents/skills/salesforce-data-migration/Wave-Planning/wave-planning.md) | [Word wave plan](.agents/skills/salesforce-data-migration/templates/Salesforce%20wave%20plan.docx) |

Each guide describes the deliverable structure. The [skill definition](.agents/skills/salesforce-data-migration/SKILL.md) covers workflow selection and verification.

## Slalom microsite output

Each prompt generates an offline HTML report and preserves the corresponding migration template's section and column order. The renderer requires Python 3.9 or later and access to an authorized local Ascent Discovery Slalom brand pack. Open `index.html` in the generated directory and keep the asset folders with it. [Microsite guide](.agents/skills/salesforce-data-migration/Microsite/microsite.md)

## Copy-ready prompts

### Object data profiling

Replace `<object>` with the Salesforce object API name and specify the fields and quality checks you need.

```text
Use $salesforce-data-migration to profile <object> through the <MCP_SERVER>
Salesforce MCP connection. Report total records, populated and missing counts,
and completeness percentages for <fields>. Include <quality_checks>. If a
creation date is available, report creation counts by UTC calendar month for
the last 12 months, including the current partial month. Use aggregate counts
only.

Generate a Slalom-branded microsite at <OUTPUT_DIRECTORY> using the profiling
template structure and the Slalom brand pack at <SLALOM_PACK_DIRECTORY>.
Verify the report against the assessment and check it on desktop and mobile.
```

### Object semantic mapping

Replace `<object>` with the Salesforce object API name. If the objects differ, specify both the source and target object API names.

```text
Use $salesforce-data-migration to create a semantic field mapping for <object>
from <SOURCE_MCP_SERVER> (source) to <TARGET_MCP_SERVER> (target). Describe the
object through both Salesforce MCP connections. Inventory every visible field and
propose mappings based on API name, type, and business meaning. Document
transformations, validation, and fields requiring a migration decision.

Generate a Slalom-branded microsite at <OUTPUT_DIRECTORY> using the mapping
template structure and the Slalom brand pack at <SLALOM_PACK_DIRECTORY>. Keep
the source, transformation, and target columns in that order. Verify the report
against the assessment and check it on desktop and mobile.
```

### Migration wave planning

Attach screenshots or replace the scope placeholder with object names.

```text
Use $salesforce-data-migration to create a migration wave plan for the Salesforce
objects in <ATTACHED_SCREENSHOTS_OR_OBJECT_LIST>. Use <MCP_SERVER> to describe
the scoped objects and verify their parent-child dependencies. Give each object
a sequenced step, show which parents must exist first, flag dependencies outside
scope, and identify relationships that need a later update.

Generate a Slalom-branded microsite at <OUTPUT_DIRECTORY> using the wave plan
template structure and the Slalom brand pack at <SLALOM_PACK_DIRECTORY>.
Verify the report against the assessment and check it on desktop and mobile.
```

## Optional Excel and Word outputs

To request a file, replace the final microsite paragraph in the relevant prompt with an instruction below. Replace `<OUTPUT_FILE>` with an absolute path without the extension.

| Workflow | File output instruction |
| --- | --- |
| Profiling | Save the profile as an Excel workbook at `<OUTPUT_FILE>.xlsx` using the profiling template structure. |
| Mapping | Save the mapping as an Excel workbook at `<OUTPUT_FILE>.xlsx` using the mapping template structure. Keep the blue source, grey transformation, and yellow target columns. |
| Wave planning | Save the plan as a Word document at `<OUTPUT_FILE>.docx` using the wave plan template structure. For legacy Word format, request `<OUTPUT_FILE>.doc`. |
