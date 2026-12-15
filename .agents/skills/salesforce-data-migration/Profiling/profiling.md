# Salesforce data profiling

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
