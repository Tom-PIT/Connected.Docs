<!-- app_route: /sitemap/quality -->
<!-- app_label: Quality domain -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/en/Domains/Quality/ -->
<!-- canonical_source_title: Quality domain -->

# Quality

The **Quality** domain provides a focused workspace to visualize and manage operational **checklists** used across production and maintenance. It centralizes how checklists are defined (via templates), executed by operators, and reviewed for compliance and traceability.

Use this domain to:

- Monitor active checklist executions on the shop floor or in maintenance
- Review and analyze completed checklists for compliance and continuous improvement
- Access and maintain the checklist definitions used in day-to-day operations

To access the Quality domain, navigate to **Quality** in the [navigation](../../Common/UI/Navigation.md).

![Quality Sitemap](Images/QualitySitemap.png "Quality Sitemap")

> [!NOTE]
> The available domains depend on each company’s configuration and business model.

## What is included in the Quality domain?

![Quality Domain Overview](Images/QualityDomainOverview.png "Quality Domain overview")

The domain is structured into two functional areas:

- **Views** – Operate and analyze real-time and historical checklist executions.
- **Management** – Configure and maintain checklist definitions used by production and maintenance.

> [!TIP]
> See [**How to create a quality checklist**](Management/ChecklistCreate.md) for a step-by-step guide of the creation of these documents.

## Views

The views section focuses on monitoring active and completed quality executions

  - [**Active checklists**](Views/ActiveChecklists.md) – View all checklists currently in progress or awaiting completion. Typical columns include checklist name, process/asset, assignee, start time, due date, and status. Common actions: open the record, continue execution, or mark as completed (subject to permissions).
  - [**Completed checklists**](Views/CompletedChecklists.md) – Review finished checklists with outcomes, timestamps, responsible users, and any recorded nonconformities. Supports filtering (date ranges, processes, business units, results) and exporting for audits.

![Quality Domain Views](Images/QualityDomainViews.png "Quality Domain views")
## Management

- The [**Checklists**](../Quality/Management/Checklists.md) code list lets you manage checklist templates (structure, steps, criteria, and thresholds).
- The [**Measure units**](../../Common/Management/MeasureUnits.md) code list allows you to define units of measure used in checklist criteria (for example, temperature in °C, pressure in bar). 

![Quality Domain Management](Images/QualityDomainManagementV2.png "Quality Domain Management")

> [!TIP]
> See all management entries in the **[Management Index](../../ManagementIndex.md)**.

## Quality and other domains

| Area | Interaction |
|------|-------------|
| **[Maintenance](../Maintenance/README.md)** | Checklists are used during maintenance operations. |
| **[Production](../Production/README.md)** | Quality and process checklists are used during execution. |
