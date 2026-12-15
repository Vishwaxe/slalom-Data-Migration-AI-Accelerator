# Slalom microsite output

Use this guide when a profiling, mapping, or wave planning request specifies a microsite or HTML report. The existing workflow guide defines the scope, query evidence, reconciliation, and section order. Choose one workflow per generated report.

## Brand assets and output

Use the Slalom pack from the Ascent Discovery UI generation skill. Resolve an authorized local checkout or installed pack before rendering. The pack directory is `plugins/ascent-discovery/skills/utilities-ui-generation/branding/packs/slalom` in [Slalom's enterprise skills repository](https://github.com/Slalom/slalom-enterprise-skills). Consult its component catalog, web typography, and accessibility guidance. The renderer uses the pack's Slalom Sans webfonts, wordmark, CSS, and JavaScript directly.

Prepare a JSON input containing the verified results, then run the renderer with Python 3.9 or later.

```text
python <SKILL_DIRECTORY>/Microsite/render.py --input <RESULTS_JSON> --brand-pack <SLALOM_PACK_DIRECTORY> --output <NEW_OUTPUT_DIRECTORY>
```

Open `index.html` in the output directory. Keep the sibling asset directories when moving the report. The renderer reads a local assessment file and writes the microsite with its assets. It can be opened offline. Keep Salesforce credentials and record-level values out of the input and the report. Store the assessment JSON and generated output outside the public source repository.

## Shared input

Supply a JSON object with the following fields and the keys for the chosen workflow. Each table row is an ordered array. Use JSON `null` for an unavailable cell and a numeric zero for a measured zero. Percentages are numbers from 0 to 100 or `null`.

| Key | Value |
| --- | --- |
| `workflow` | `profiling`, `mapping`, or `wave-planning` |
| `title` | Report title |
| `metadata` | Rows of `[label, value]` for the verified object, org and MCP connection, assessment timestamp, and relevant scope or coverage. For mapping, include direction and field coverage. |
| `gaps` | Optional list of statements about evidence that was unavailable or provisional |

### Profiling inputs

| Key | Rows or values |
| --- | --- |
| `metrics` | `[metric, count, share_percent]` rows for visible records and applicable quality checks |
| `fields` | `[field_label, api_name, populated, missing, percent_populated]` rows |
| `months` | `[utc_month, count, period_status]` rows. Flag the partial month where applicable. |
| `reconciliation` | `[metric, count]` rows for period total, independent Salesforce period count, and their difference |
| `definitions` | List of metric definitions, scope notes, and reasons for unavailable measures |

The profile keeps totals and the monthly section alongside each other on wide screens. A Slalom MetricBars view supplements the full completeness table using the first five measured fields.

### Mapping inputs

| Key | Rows or values |
| --- | --- |
| `fields` | `[source_api_name, source_label, source_type, action, rule, target_api_name, target_label, target_type, target_required]` rows |
| `picklists` | Optional `[source_api_name, source_value_label, source_api_value, source_default, rule, target_api_name, target_value_label, target_api_value, target_default]` rows |
| `decisions` | Optional list of unresolved decisions |

The three table groups follow the workbook's source, transformation, and target order. The web palette uses Slalom Blue, neutral gray, and Cyan, with labeled headers. A wide table scrolls within its own region on narrow screens.

### Wave planning inputs

| Key | Rows or values |
| --- | --- |
| `waves` | Ordered objects, each with `name`, `exit_condition`, and `steps`. A step is `[step_and_object_api_name, parent_resolution_and_load_action]`. |
| `release_gates` | List of release gate descriptions |
| `prerequisites` | `[child_object, required_lookup, external_parent]` rows |
| `deferred_updates` | List of deferred links, holds, and activation checks |
| `sources` | List of evidence or reference descriptions |

The plan keeps the wave summary, release gates, object load order, and dependencies in the Word template's order. Slalom PhaseExplorer enhances plans with three to six waves. Other wave counts use stacked sections with the same content.

## Verify the report

Compare the rendered counts, rows, lookup dependencies, and evidence gaps with the assessment. Check that the logo and webfonts load from the output folder. Review table labels, keyboard access, and narrow-screen scrolling. Reopen `index.html` from disk to verify the handoff.
