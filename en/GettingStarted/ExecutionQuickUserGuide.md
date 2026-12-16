<!-- app_route: /production-orders/execution -->
<!-- app_label: Execution -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/en/GettingStarted/ExecutionQuickUserGuide/ -->
<!-- canonical_source_title: Execution – Quick User Guide -->

# Execution – Quick User Guide

This guide shows the **essential steps** to perform production using the Execution screen.

> [!NOTE]
>
>For more information and details refer to the full **[Execution](../Domains/Production/Documents/Execution.md)** documentation.

## 1. Select your production order

When you open **Execution**: 

- Make sure the correct organizational unit is selected.
- Select the production order and operation you will work on.  

If nothing is selected, or no production orders are available, the screen will prompt you to choose a **Production order**.

![Empty execution page](Images/ExecutionPageEmptyV2.png "Select a production order")

## 2. Start the operation

You can start work in two ways:

### Option A — Press Start

Tap **Start** to begin timing and working on the operation.

![Execution top controls](Images/ExecutionTop.png "Start / Pause / Stop buttons")

### Option B — Press Produce

Pressing **Produce** will **automatically start the operation**, even if you don’t change the quantity.

## 3. Produce items

1. Enter the number of items you produced (for example, **1**).  
2. Press **Produce**.  
3. The system updates:  
    - Produced quantity  
    - Remaining quantity  

![Execution Step1](Images/ExecutionStep1V2.png)

Repeat whenever more items are completed.

> [!TIP]  
> Review **Instructions** if they appear or whenever needed:  
> - Tap **Instructions** to view assembly steps, visuals, or operation-specific notes.

## 4. Complete quality checklists (if applicable)

[Checklists and quality controls](../Domains/Production/Documents/Execution.md#checklists-and-quality-controls) are simple step-by-step checks that help keep work safe and products correct. A checklist can pop up at the start, during the job, or before you finish, based on how the operation is set up.

1. Follow the steps shown on screen.  
   
    ![Quality checklist](Images/ExecutionStep1ChecklistV2.png "Quality checklist")

2. Complete each step. When you’re done, tap **Finish**.  
3. If you need to do a checklist again:
    1. Open the action menu via the [action button](../Common/UI/ActionButton.md).
    2. Enter the **[Quality](../Domains/Production/Documents/Quality.md)** section.
    3. Tap **Repeat** for the checklist you want to redo.

> [!NOTE]
> You can’t stop the operation if a required checklist isn’t finished.

## 5. Record losses (if applicable)

1. Go to the action menu by clicking the [action button](../Common/UI/ActionButton.md).
2. Enter the **[Loss](../Domains/Production/Documents/Execution.md#loss)** section.  
3. Enter the defective quantity.  
4. Select the loss reason.  
5. Confirm by clicking the yellow **Loss** button.

## 6. Record consumed materials

Use this when materials are used during the operation:

1. Go to the action menu by clicking the [action button](../Common/UI/ActionButton.md).
2. Enter the **[Consumed](../Domains/Production/Documents/Execution.md#consumed)** section.  
3. Scan, type, or select the material.  
4. Enter the quantity consumed.  
5. Confirm.

## 7. Record downtime (if applicable)

1. Go to the action menu by clicking the [action button](../Common/UI/ActionButton.md).
2. Enter the **[Downtime](../Domains/Production/Documents/Execution.md#downtime)** section.
3. Click start and stop to record the interruption period.  
4. Choose the reason for the interruption.  
5. Adjust the times if necessary.  
6. Save.

Use this for any interruption, such as waiting for materials or machine issues.

## 8. Record effort (working time)

1. Go to the action menu by clicking the [action button](../Common/UI/ActionButton.md).
2. Enter the **[Effort](../Domains/Production/Documents/Execution.md#effort)** section if required by your workflow.

![Effort entry](Images/ExecutionEffortPageV2.png "Record effort")

### Current activity:

Tap **Start** → work → tap **Stop**.

### Manual:
Open **Effort**, then enter:  

- Date  
- Start/end time or duration  
- Notes (optional)  

Save the entry. The list of recorded efforts can be found below.

## 9. Finish the operation

When all production work is completed:

1. Verify produced quantity.  
2. Record any losses, downtime, consumed materials, or checklists.  
3. Tap **Stop** to finish the operation.

![Execution controls](Images/ExecutionTopStop.png "Stop to finish the operation")

## Related guides

- [**Maintenance Execution – Quick User Guide**](MaintenanceExecutionQuickUserGuide.md)

