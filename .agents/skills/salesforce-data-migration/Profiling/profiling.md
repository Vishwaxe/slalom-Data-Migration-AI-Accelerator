# Salesforce data profiling

Replace every angle-bracketed placeholder before running a prompt. Supply an absolute path ending in `.xlsx`.

## Workbook template

Start each profile with a copy of [Salesforce data profile.xlsx](../templates/Salesforce%20data%20profile.xlsx). It follows the single-sheet layout of the Contact profile and can be filled for any Salesforce object.

- Update the title and enter the Salesforce org, connected user when known, MCP source, object API name, and UTC extract timestamp. Save the populated copy to the requested output path.
- Record the total number of visible records. Use the quality-check rows for metrics that fit the object and the request. Keep a share formula only where the count can meaningfully be divided by the total. Define distinct counts, excess occurrences, and any object-specific quality metrics beside the results or in **Definitions**.
- Fill **Field completeness** with each selected field’s label, API name, and populated count. Extend the table and copy its missing-count and percentage formulas when more rows are needed. Keep unavailable counts blank and explain the gap. Enter zero when Salesforce returned a measured zero.
- Use **Records created by month** for 12 UTC calendar months when the object exposes a usable creation date. Mark the current month as partial, enter the separate Salesforce count for the same window, and verify that the reconciliation difference is zero. If the date field or query is unavailable, explain why that section is blank.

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
- Put the contactability, distinct email, and excess email counts in **Record totals and quality checks**. Calculate excess email occurrences from the populated Email count minus the distinct populated Email count.
