# Salesforce migration wave planning

## Ready-to-paste prompt

```text
Use $salesforce-data-migration to create a migration wave plan for the Salesforce
objects in <ATTACHED_SCREENSHOTS_OR_OBJECT_LIST>. Use <MCP_SERVER> to describe
the scoped objects and verify their parent-child dependencies. Give each object
a sequenced step, show which parents must exist first, flag dependencies outside
scope, and identify relationships that need a later update. Save the plan as a
Word document at <OUTPUT_PATH>.
```

Attach screenshots or replace the scope placeholder with object names. Supply an absolute output path ending in `.docx` or, when legacy Word format is needed, `.doc`.

## Word template

Start each plan with a copy of [Salesforce wave plan.docx](../templates/Salesforce%20wave%20plan.docx). It follows the layout of `DataMigrationWavePlan-AI-Headless360-slalom811.doc`, with a wave summary, release gates, object load order, and a cutover dependencies table.

- Replace the opening placeholders with the assessment date, unique object count, MCP connection, org role, and any gaps in schema coverage.
- Add one summary row per wave with its object count and exit condition. Under **Object load order**, copy the wave subheading and table for each wave. Enter one row per scoped object, with the ordered step, object API name, lookup evidence, and load action.
- Fill in the release gates, required out-of-scope parents, any deferred references or holds, and the evidence used to make those decisions. Remove unused template rows and placeholders before saving.
- Save the populated copy to the requested path. If the requested deliverable ends in `.doc`, export it in legacy Word format and verify it reopens.

## Verify the scope and metadata

- Treat attachments as scope evidence. Transcribe the selected, visible objects, deduplicate screenshot overlaps, and resolve display labels to API names using Salesforce describe. Verify ambiguous or clipped names and report any uncertain scope. Read only through the requested connection.
- Collect reference fields, reference targets, and requiredness for each scoped object. Use the metadata actually exposed by the tool. Read parent-side child relationships when useful to cross-check a dependency. Record whether the connection describes the source, destination, or only the org used for reference. If a describe is unavailable after retry or reauthorization, mark affected rows and assumptions as provisional.

## Sequence parent records and resolve exceptions

- Represent each required, single-target relationship as a parent-before-child dependency. Schedule required parents before every dependent step even within a wave. Resolve polymorphic references by the actual record type, and resolve hierarchies top down. Provision or map required out-of-scope parents before loading the dependent records. Keep them visible as prerequisites.
- Review optional references that are populated or needed by the destination workflow. Resolve them before load where possible. When links go forward across waves or create a cycle, defer only relationships that can be omitted on create and updated later. Otherwise hold the affected records pending an approved load or generation method. Identify junctions and applications that require both sides of the relationship.
- Confirm where supported business processes generate records such as order summaries, billing items, invoices, or payment applications. Validate target feature availability, API writeability, and automation in a rehearsal. For price books, map the target standard price book and load standard entries before custom entries for each product and currency. For payment history, distinguish data migration from capture, refund, and settlement activity.

## Deliver and verify the plan

- Use a summary for the ordered waves and exit criteria, an object-level table for step and lookup evidence, and a short list of external prerequisites and deferred updates. Include the verified MCP scope and what remains to validate in the target. Let dependencies determine the number and composition of waves.
- Reconcile the unique scoped object count with the table. Verify required parents precede dependent steps or have a stated prerequisite or hold. Include ID crosswalk, orphan, count, and relevant financial or inventory reconciliation checks.
- Save and reopen the requested file. When the user requests `.doc`, use an actual legacy Word export and verify the result. If conversion is unavailable, report the limitation and provide the verified `.docx` file.
