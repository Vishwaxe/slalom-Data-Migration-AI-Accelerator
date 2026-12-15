# Salesforce semantic field mapping

Replace every angle-bracketed placeholder before running a prompt. Supply an absolute path ending in `.xlsx`.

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
- For visible picklist definitions, compare actual API values and mark values that need a business decision. Flag any unverified restrictions on active values or by record type. If picklists are reviewed, add a **Picklists** sheet for the value-level mappings.
- Use the **Mapping** sheet for the blue source block on the left, grey transformation block in the center, and yellow target block on the right. Include match status, transformation rule, and decision notes in the middle. Use **Summary** for the two named connections, direction, visible field totals, and unresolved decisions. Reconcile coverage using distinct field API names on each side.
