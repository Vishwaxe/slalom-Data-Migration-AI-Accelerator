# Salesforce semantic field mapping

Replace every angle-bracketed placeholder before running a prompt. Supply an absolute path ending in `.xlsx`.

## Workbook template

Start each field mapping with a copy of [Salesforce mapping.xlsx](../templates/Salesforce%20mapping.xlsx), based on the layout and style of `Account-Mapping-Codex.xlsx`. Save the populated copy to the requested output path.

- In **Mapping**, identify the source and target objects and MCP connections, record the UTC metadata date, and summarize field counts, coverage, and unresolved decisions above the table.
- Keep source field metadata in blue on the left, the action and transformation or validation rule in grey in the middle, and target field metadata and requiredness in yellow on the right. Extend the formatted rows as needed and fit long transformation text.
- Use **Picklist Values** when the mapping includes picklists. Compare source and target API values, labels, and defaults, then enter any translation or validation rule in the grey column. Note unavailable picklist metadata in the mapping.

## Account semantic mapping

```text
Use $salesforce-data-migration to create a semantic Account field mapping from
<SOURCE_MCP_SERVER> (source) to <TARGET_MCP_SERVER> (target). Describe Account
through both Salesforce MCP connections. Inventory every visible field and
propose mappings based on API name, type, and business meaning. Document
transformations, validation, and fields requiring a migration decision. Save
the workbook to <OUTPUT_PATH>. Use blue source columns on the left, grey
transformation columns in the middle, and yellow target columns on the right.
```

- Inventory the visible fields on both sides. Record API name, label, data type, length or precision, and relationship target when exposed. Record target field requiredness and createability when exposed. Label unverified metadata, including any record-type or field-access restrictions.
- Start with matching API names, then check type compatibility and semantics. Use labels, help text, relationship targets, and picklists as evidence for non-exact matches. Mark each row as direct, transform, review, source only, target only, or excluded. State the decision needed if several matches are plausible. Check target-required fields that have no source for a default, derivation, or migration prerequisite.
- Resolve Salesforce record IDs using an external ID or source-to-target crosswalk. Document dependencies such as loading parent Accounts before resolving `ParentId` and mapping owners to target users. Treat Salesforce-generated identifiers and audit fields as excluded from routine writes. Map compound address components where exposed and flag differences in Person Account, currency, or record-type configuration where relevant.
- For visible picklist definitions, compare actual API values and mark values that need a business decision on **Picklist Values**. Flag any unverified restrictions on active values or by record type.
- Reconcile the coverage totals in **Mapping** using distinct field API names on each side.
