<!-- app_route: /warehouse/documents/material-analysis --> 
<!-- app_label: Material analysis --> 
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/en/Domains/Logistics/Documents/MaterialAnalysis/ --> 
<!-- canonical_source_title: Material analysis -->

# Material analysis

Material analysis documents list the materials that were received and require analysis or testing based on rules configured in **[Material analysis management](../Management/MaterialAnalysisManagement.md)**. Use this screen to review the required checks, mark materials as passed, and publish the results.

> [!NOTE]
> Material analysis documents can be created automatically when receiving materials. Automatic creation depends on the analysis configured for the material in [**Material analysis management**](../Management/MaterialAnalysisManagement.md) and on the system settings for the relevant material type (products, semi-products, raw materials, or repro materials). See [**Automatic material analysis creation**](../../System/Settings/WarehouseConfiguration.md#automatic-material-analysis-creation).


> [!TIP]
> For a full demonstration, see the **[Material analysis](https://www.youtube.com/watch?v=aJhceUVcusw)** video

To access **Material analysis**, go to **Logistics / Documents / Material analysis** in the [navigation](../../../Common/UI/Navigation.md).

## List of material analysis documents

The list shows all material analysis documents created during receiving for materials with configured analyses. Use search or filters to locate entries by status.

![Material Analysis List](../Images/MaterialAnalysisListV2.png)

## Fields

| Field | Description |
|-------|-------------|
| [**Code**](../../../Common/UI/DocumentCodes.md) | System‑generated identifier of the material analysis document. |
| **Document date** | Date when the analysis document was created. |
| [**Material**](../../Assets/Materials/README.md) | The material under analysis (as defined by the receipt and analysis configuration). |
| **Source** | Serial number of the material received. |
| **Status** | Analysis status: **Not set**, **Passed**, or **Failed**. |

## Review a material analysis

1. Click a document in the draft list to open it.
   
    ![Material Analysis Edit](../Images/MaterialAnalysisEdit.png)

2. Click the **Material** field to select the material to test (if multiple are listed).
   
    ![Material Analysis Edit Material](../Images/MaterialAnalysisEditMaterial.png)

3. Select **Confirm** to pass the test for the selected material and click **Save**. The **Status** changes to **Passed** and the material shows green color on the list.
   
    ![Material Analysis Edit Material Check](../Images/MaterialAnalysisEditMaterialCheck.png)

    - If the test is not passed, leave the check unmarked and click **Save**. The status changes to **Failed** and the material shows red color on the list. If the document is published, it appears as Failed in the Committed list.
    
     ![Material Analysis Edit Failed](../Images/MaterialAnalysisEditFailed.png "Failed material analysis")

4. Once all required checks are complete, click **Publish** to finalize the material analysis document. The document moves to the Committed list.

    ![Material Analysis List Commited](../Images/MaterialAnalysisListCommited.png "List of committed lists")
 
## Checklist analyses

If the analysis uses a checklist, click the material name to open it and answer each question. Select **Finish** to complete the checklist. You can change the answers until you publish the document.

![Material analysis checklist](../Images/MaterialAnalysisChecklist.png "Material analysis checklist")

The **Status** then shows the result. To view the checklist, select the **Status** link.

> [!NOTE]
> Clicking the **Status** link only shows the checklist. To answer it, click the material name.

## Attachments

Use the **Attachments** section to upload and manage files related to the document, such as photos, PDFs, certificates, or supporting records.

For detailed instructions, see [**Attachments**](../../../Common/Concepts/Attachments.md).

## Delete a material analysis

Material analysis documents cannot be deleted.
