# Salesforce assessment workflows

Replace every angle-bracketed placeholder before running a prompt. Supply an absolute path ending in `.xlsx`.

## Contact data profile

```text
Use $salesforce-data-migration to profile the Contact object through the
<MCP_SERVER> Salesforce MCP connection. Report total Contacts, populated and
missing counts and completeness percentages for FirstName, LastName, Email,
Phone, MobilePhone, AccountId, MailingCountry, and LeadSource. Include the
number of Contacts with no Email, Phone, or MobilePhone, and the number of
populated Email values in excess of the distinct populated Email count. Show
Contact creation counts by UTC calendar month for the last 12 months, including
the current partial month. Use aggregate counts only. Save the results to
<OUTPUT_PATH>.
```

- Verify field visibility and types with the object description. Use `COUNT()` for total records and SOQL field counts or null-filtered counts for completeness. Leave a metric unavailable with a reason when the field is unreadable or the aggregate fails. Calculate completeness as populated divided by total and leave the percentage undefined if the denominator is zero.
- Count Contacts lacking all three contact methods with an AND across the three null tests. Calculate repeated Email occurrences as populated count minus distinct count. Describe it as excess occurrences under Salesforce's comparison rules. Avoid querying or exporting individual email addresses. Keep `LIMIT` out of ungrouped aggregate queries.
- Use matching UTC date bounds for the monthly grouping and a separate window total. Label the current month as partial. Fill empty months with zero after a successful group query. Verify that the monthly sum matches the window total and that populated plus missing matches the overall count for each measured field. Flag inconsistencies that may reflect records changing across queries.
- Put the connection, object, assessment timestamp, and scope in **Summary**. Use **Field Completeness** for counts and percentages and **Created by Month** for the 12 month buckets. Include the contactability and repeated-email counts on **Summary**.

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
