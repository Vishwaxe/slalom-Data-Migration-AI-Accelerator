# Slalom Data Migration AI Accelerator

A Codex skill for Salesforce migration assessment with read-only Salesforce MCP access. It produces Excel profiles and field mappings, Word migration wave plans, or a Slalom-branded microsite for any of the three workflows.

## Get started in Codex

Clone the repository, or open your existing checkout, as a Codex project.

```bash
git clone https://github.com/Vishwaxe/slalom-Data-Migration-AI-Accelerator.git
cd slalom-Data-Migration-AI-Accelerator
```

Make the Salesforce MCP connections for the assessment available in Codex. Start a chat in the project and paste one of the prompts below. Replace the angle-bracketed placeholders with your MCP connection names, scope, and absolute output path.

## Workflow catalog

| Workflow | Use it for | Guide | Optional template |
| --- | --- | --- | --- |
| Profiling | Record counts, field completeness, and aggregate quality measurements | [Profiling](.agents/skills/salesforce-data-migration/Profiling/profiling.md) | [Excel profile](.agents/skills/salesforce-data-migration/templates/Salesforce%20data%20profile.xlsx) |
| Mapping | Source-to-target field matches, transformation rules, and picklist value mappings | [Mapping](.agents/skills/salesforce-data-migration/Mapping/mapping.md) | [Excel mapping](.agents/skills/salesforce-data-migration/templates/Salesforce%20mapping.xlsx) |
| Wave planning | A parent-before-child load sequence based on an object list or screenshots | [Wave planning](.agents/skills/salesforce-data-migration/Wave-Planning/wave-planning.md) | [Word wave plan](.agents/skills/salesforce-data-migration/templates/Salesforce%20wave%20plan.docx) |

Each guide describes the deliverable structure. The [skill definition](.agents/skills/salesforce-data-migration/SKILL.md) covers workflow selection and verification.

## Slalom microsite output

Ask for a microsite and provide an output directory for any workflow. Codex applies the same evidence and validation checks and preserves the template's section and column order. It generates an offline HTML report with Slalom styling and local assets. The renderer requires Python 3.9 or later and access to an authorized local Ascent Discovery Slalom brand pack. [Microsite guide](.agents/skills/salesforce-data-migration/Microsite/microsite.md)

To use a prompt below for a microsite, replace the last output instruction with this format request.

```text
Generate the deliverable as a Slalom-branded microsite at <OUTPUT_DIRECTORY>.
Use the corresponding migration template structure and the Ascent Discovery
Slalom brand pack at <SLALOM_PACK_DIRECTORY>. Verify the report against the
assessment and check it on desktop and mobile.
```

## Copy-ready prompts

### Object data profiling

Use an output path ending in `.xlsx`. Replace `<object>` with the Salesforce object API name and specify the fields and quality checks you need.

```text
Use $salesforce-data-migration to profile <object> through the <MCP_SERVER>
Salesforce MCP connection. Report total records, populated and missing counts,
and completeness percentages for <fields>. Include <quality_checks>. If a
creation date is available, report creation counts by UTC calendar month for
the last 12 months, including the current partial month. Use aggregate counts
only. Save the results to <OUTPUT_PATH>.
```

### Object semantic mapping

Use an output path ending in `.xlsx`. Replace `<object>` with the Salesforce object API name. If the objects differ, specify both the source and target object API names.

```text
Use $salesforce-data-migration to create a semantic field mapping for <object>
from <SOURCE_MCP_SERVER> (source) to <TARGET_MCP_SERVER> (target). Describe the
object through both Salesforce MCP connections. Inventory every visible field and
propose mappings based on API name, type, and business meaning. Document
transformations, validation, and fields requiring a migration decision. Save
the workbook to <OUTPUT_PATH>. Use blue source columns on the left, grey
transformation columns in the middle, and yellow target columns on the right.
```

### Migration wave planning

Attach screenshots or replace the scope placeholder with object names. Use an output path ending in `.docx` or `.doc` for legacy Word format.

```text
Use $salesforce-data-migration to create a migration wave plan for the Salesforce
objects in <ATTACHED_SCREENSHOTS_OR_OBJECT_LIST>. Use <MCP_SERVER> to describe
the scoped objects and verify their parent-child dependencies. Give each object
a sequenced step, show which parents must exist first, flag dependencies outside
scope, and identify relationships that need a later update. Save the plan as a
Word document at <OUTPUT_PATH>.
```
