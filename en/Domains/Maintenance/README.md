<!-- app_route: /sitemap/maintenance -->
<!-- app_label: Maintenance domain -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/en/Domains/Maintenance/ -->
<!-- canonical_source_title: Maintenance domain -->

# Maintenance

The **Maintenance** domain provides a dedicated workspace to plan, execute, and analyze equipment maintenance. It centralizes how maintenance processes are defined, how orders are created and carried out, and how performance is measured for continuous improvement.

Use this domain to:

- Plan preventive maintenance and schedule recurring work
- Execute curative maintenance for reported malfunctions
- Track operations, resources, inputs, and checklists during maintenance
- Review indicators to assess reliability and responsiveness

To access the Maintenance domain, navigate to **Maintenance** in the [navigation](../../Common/UI/Navigation.md).

![Maintenance Domain Sitemap](Images/MaintenanceDomainSitemap.png "Maintenance Domain Sitemap")

> [!NOTE]
> The available domains depend on each company’s configuration and business model.

## What is included in the Maintenance domain?

![Maintenance Domain Overview](Images/MaintenanceDomainOverviewV2.png "Maintenance Domain overview")

The domain is structured into functional areas for daily work and analysis:

- [**Documents**](#documents) – Create and manage maintenance activities and their lifecycle
- [**Management**](#management) – Configure shared structures and code lists used by maintenance
- [**Analytics**](#analytics) – Monitor performance and reliability using built-in analytics

## Documents

The **Documents** section contains the maintenance activities and their lifecycle:

- **[Maintenance orders](Documents/MaintenanceOrders.md)** – Define and execute planned or curative maintenance based on a selected maintenance process and version. Supports operations, resources, inputs, and quality checks.
- **[Maintenance execution](Documents/MaintenanceExecution.md)** – Perform active maintenance operations, record work performed and material consumption, complete quality checks, record effort, and view instructions.
- **[Maintenance schedule](Documents/MaintenanceSchedule.md)** – Configure recurring execution patterns (time- or counter-based) that automatically generate maintenance orders.
- **[Reported malfunctions](Documents/ReportedMalfunctions.md)** – Capture equipment issues from the field; curative maintenance orders are created from reported malfunctions.
- **[Maintenance calendar](Documents/MaintenanceCalendar.md)** – Calendar view of planned and active maintenance, with filters by organization unit, resource, and order status.
- **[Resource work hours & counters](Documents/ResourceWorkHours&Counters.md)** – Configure working hours windows and usage counters (for example, pieces, meters, grams, hours) used by schedules and count-based maintenance.

> [!TIP]
> See [**How to create a maintenance order**](Documents/MaintenanceOrderCreate.md) for a step-by-step guide of the creation of these documents.

## Management

Configure shared structures used by maintenance. The Maintenance domain leverages common code lists that are shared with [**Production**](../Production/README.md).

![Maintenance Domain Management](Images/MaintenanceDomainManagement.png "Maintenance Domain management")

- **[Processes](../Production/Management/Processes.md)** – Define process steps and versions used to execute maintenance operations.
- **[Organization units](../Production/Management/OrganizationUnits.md)** – Define operational units (for example, maintenance departments, service teams).
- **[Resources](../Resources/Management/Resources.md)** – Manage human and non-human resources (technicians, tools, equipment).
- **[Checklists](../Quality/Management/Checklists.md)** – Create and categorize checklists used during maintenance operations.
- **[Configuration](Management/MaintenanceConfiguration.md)** – Maintenance settings, such as document numbering.
- **[Job positions](../Production/Management/JobPositions.md)** – Roles that employees can perform in maintenance and production workflows.
- **[Measure units](../../Common/Management/MeasureUnits.md)** – Units of measure used across maintenance.
- **[Protocol operation instance templates](../Production/Management/ProtocolOperationsInstanceTemplates.md)** – Reusable operation templates that can be inserted into maintenance processes.

Use these code lists to drive maintenance workflows and execution across orders and schedules.

> [!TIP]
> See all management entries in the **[Management Index](../../ManagementIndex.md)**.


## Analytics

Monitor performance and reliability using built-in analytics.

![Maintenance Domain Analytics](Images/MaintenanceDomainAnalytics.png "Maintenance Domain analytics")

- **[Maintenance KPIs](Analytics/MaintenanceKPIs.md)** – KPI cards and detailed lists for MTBF, detection time, repair time, effort, and workload breakdown.

## Typical workflow

### 1. Planning

Schedules generate planned maintenance orders automatically. Reported malfunctions start curative work.

### 2. Order creation

A maintenance order is created from a maintenance process and version.

### 3. Execution

Operators execute operations per the selected process. Effort, inputs, non-human resources and checklists are recorded.

### 4. Completion

Orders move through **Pending → Active → Closed**.

### 5. Analysis

Maintenance KPIs show reliability and responsiveness, such as MTBF and repair time.

> [!NOTE]
> Detailed chapters for each page (orders, schedule, malfunctions, calendar, indicators) are available and provide step-by-step guidance. This page serves as the domain overview.

## Maintenance and other domains

| Area | Interaction |
|------|-------------|
| **[Customers](../Customers/README.md)** | Support tickets can be linked to maintenance orders or issues. |
| **[Logistics](../Logistics/README.md)** | Spare parts and maintenance stock flow through logistics. |
| **[Production](../Production/README.md)** | Shares processes, organization units, resources, and checklists. |
| **[Quality](../Quality/README.md)** | Checklists are used during maintenance operations. |
| **[Resources](../Resources/README.md)** | Maintenance activities consume resource time and availability. |
| **[System](../System/README.md)** | Provides access control and shared configuration. |
