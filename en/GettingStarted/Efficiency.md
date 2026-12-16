<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/en/GettingStarted/Efficiency/ -->
<!-- canonical_source_title: Improving production efficiency -->

# Improving production efficiency

This guide explains, in simple steps, how to track production work and improve results. You will record what was done (materials used, outputs, loss, downtime, effort) and then use clear reports and KPIs to find bottlenecks and decide what to fix first.

```mermaid
flowchart LR
  A[Define processes tags] --> B[Execute record] --> C[Review KPIs and Summaries] --> D[Act on findings]
```

**Goal:** record actual work (consumed, loss, downtime, effort) and review KPIs and summaries to find bottlenecks.

## Prerequisites

- Processes and resources: **[Processes](../Domains/Production/Management/Processes.md)**, **[Inputs](../Domains/Production/Management/Inputs.md)**, **[Outputs](../Domains/Production/Management/Outputs.md)**
- Classification tags: **[Loss classification tags](../Domains/Production/Management/LossClassificationTags.md)**, **[Downtime tags](../Domains/Production/Management/DowntimeTags.md)**
- People and roles: **[Job positions](../Domains/Production/Management/JobPositions.md)**, **[Human resources](../Domains/Production/Management/HumanResources.md)**
- (Optional) Warehouse locations for materials: **[Warehouse locations](../Domains/Production/Management/WarehouseLocations.md)**

## Steps

<!-- app_route: /management/processes -->
<!-- app_label: Processes -->

### 1. Define processes and standards
- Open **[Processes](../Domains/Production/Management/Processes.md)** and define operations, inputs, outputs, and expected cycle times.
- Ensure **[Inputs](../Domains/Production/Management/Inputs.md)** and **[Outputs](../Domains/Production/Management/Outputs.md)** exist for all materials and products.

![List of inputs](../Domains/Production/Images/InputsList.png "List of inputs")

> [!NOTE]
> Clear process definitions enable accurate consumption and performance calculations during execution.

<!-- app_route: /production.management -->
<!-- app_label: Production management -->

### 2. Prepare tags and resources
- Add **[Loss classification tags](../Domains/Production/Management/LossClassificationTags.md)** for scrap, rework, quality issues.
- Add **[Downtime tags](../Domains/Production/Management/DowntimeTags.md)** for equipment stops and delays.
- Verify **[Human resources](../Domains/Production/Management/HumanResources.md)** and **[Non-human resources](../Domains/Production/Management/NonHumanResources.md)** as needed.

![List of loss classification tags](../Domains/Production/Images/LossClassificationTags.png "List of loss classification tags")

> [!TIP]
> Keep the tag list short and meaningful so operators can select correct reasons quickly.

<!-- app_route: /production-orders/execution -->
<!-- app_label: Execution -->

### 3. Record execution
- Use **[Execution](../Domains/Production/Documents/Execution.md)** to record:
    - Consumed materials
    - Produced outputs
    - Loss (scrap/rework) with reasons
    - Downtime with reasons
    - Effort (labor time)

![Record execution events](../Domains/Production/Images/ExecutionProductionScreen.png "Record execution events")


> [!TIP]
> Use **Linked documents** in Production orders to trace consumption per order, then compare recorded use with **[Stock](../Domains/Logistics/Views/Stock.md)** and movement documents (**[Inter warehouse](../Domains/Logistics/Documents/InterWarehouse.md)**, **[Move serial](../Domains/Logistics/Documents/MoveSerial.md)**) to confirm differences and identify causes.

<!-- app_route: /sitemap/production.analytics -->
<!-- app_label: Production analytics -->

### 4. Review KPIs and summaries
- Open analytics to evaluate performance:
    - **[Production KPIs](../Domains/Production/Analytics/ProductionKPIs.md)** — overview of throughput, efficiency, and quality
    - **[Loss Summary](../Domains/Production/Analytics/LossSummary.md)** — scrap and rework by reason and period
    - **[Downtime Summary](../Domains/Production/Analytics/DowntimeSummary.md)** — equipment stops by reason and duration
    - **[Equipment Summary](../Domains/Production/Analytics/EquipmentSummary.md)** — performance per machine/line
    - **[Organization Unit Loss](../Domains/Production/Analytics/OrganizationUnitLoss.md)** — loss by organizational unit
    - **[Organization Unit Downtime](../Domains/Production/Analytics/OrganizationUnitDowntime.md)** — downtime by organizational unit

![Loss summary](../Domains/Production/Images/LossSummaryView.png "Loss summary")

> [!TIP]
> - Filter by time range and unit, then compare top reasons to prioritize improvements.
>
> - For cost insights: 
>   - In the list of closed **[Production orders](../Domains/Production/Documents/ProductionOrders.md)**, review unit cost with arrows indicating change vs. previous order. 
>   - Open **[Work items costs](../Domains/Resources/Views/WorkItemsCosts.md)** to compare unit cost trends per order and see the cost breakdown of Materials, Effort, and Expenses with charts (Cost, Distribution, Performance).

### 5. Act on findings
- Update process standards or training if frequent loss reasons appear.
- Schedule maintenance or adjust planning for recurring downtime.
- Adjust material flow or stock locations if consumption variances are high.

> [!TIP]
>
> - Keep data entry simple (preset tags, defaults) to improve operator adoption.
> - Review KPIs regularly (that is, weekly); act on one improvement at a time.
> - Revisit tags quarterly to merge duplicates and keep reasons actionable.

## Example: Improving efficiency in a packaging line
A mid-size packaging branch noticed high scrap and frequent short stops.

1. Define processes and tags
    - Set expected time per unit/batch in Operations, defined on **[Human resources](../Domains/Production/Management/HumanResources.md)** and **[Non‑human resources](../Domains/Production/Management/NonHumanResources.md)**; ensured all **[Inputs](../Domains/Production/Management/Inputs.md)**/**[Outputs](../Domains/Production/Management/Outputs.md)** were set.
    - Created concise tags: Loss = "Label misprint", "Seal defect"; Downtime = "Printer jam", "Film change".
2. Record execution for one week
    - Operators logged consumed film and labels, outputs, and selected loss/downtime reasons per batch in **[Execution](../Domains/Production/Documents/Execution.md)**.
3. Review KPIs and summaries
    - **[Loss Summary](../Domains/Production/Analytics/LossSummary.md)** showed 3.2% scrap driven by "Label misprint" on the afternoon shift.
    - **[Downtime Summary](../Domains/Production/Analytics/DowntimeSummary.md)** highlighted frequent "Printer jam" totaling 2.4 hours/week.
    - Checked unit cost trends in **[Work items costs](../Domains/Resources/Views/WorkItemsCosts.md)** and the closed list in **[Production orders](../Domains/Production/Documents/ProductionOrders.md)** to confirm material cost impact.
4. Act on findings
    - Trained operators on label alignment; replaced worn printer rollers.
    - Adjusted replenishment to pre-stage film rolls to reduce changeover time.
5. Validate results
    - Next month: scrap dropped to 1.1%; downtime from jams fell by 60%. Throughput improved by 8%.