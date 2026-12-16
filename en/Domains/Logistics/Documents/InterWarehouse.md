<!-- app_route: /warehouse/documents/inters --> 
<!-- app_label: Inter warehouse --> 
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/en/Domains/Logistics/Documents/InterWarehouse/ --> 
<!-- canonical_source_title: Inter warehouse -->

# Inter warehouse

An **Inter warehouse** document is used to transfer materials from one warehouse to another. This is useful when stock needs to be moved between locations—for example, sending items from **Main warehouse** to **Central warehouse**, or transferring **components** to a remote storage area.

The transfer process lets you scan or search for materials, choose a destination [warehouse](../Management/Warehouses.md) and [location](../Management/Locations.md), and adjust the quantities being moved. Publishing the document updates stock levels in both warehouses, ensuring each location reflects the correct quantities.

> [!TIP]
> For a full demonstration, see the **[Inter warehouse](https://www.youtube.com/watch?v=xtyKDh7_qgI)** video tutorial.

To access Inter warehouse documents, go to **Logistics / Documents / Inter warehouse** in the [navigation](../../../Common/UI/Navigation.md).

## List of inter warehouse documents

The **Inter warehouse** page displays all transfer documents. You can search for a specific document using the search bar, or filter the list using the left sidebar, which includes:

- **Document dates**
- **View**  
    - *Drafts* — documents created but not yet published  
    - *Committed* — published/confirmed transfers
- **Author**
- **Source warehouse**
- **Destination warehouse**

A color indicator next to each document shows its status:

- **Green** — committed  
- **Gray** — draft

You can click any document to open and review its details.

![InterWarehouse](../Images/InterWarehouse.png)

## Fields

<details open markdown="1">
<summary><strong>Document</strong></summary>

| Field | Description |
|-------|-------------|
| [**Code**](../../../Common/UI/DocumentCodes.md) | System-generated unique identifier for the inter warehouse document. |
| **Document date** | Date when the transfer is registered. |
| [**Source warehouse**](../Management/Warehouses.md) | Warehouse from which the materials will be removed. |
| [**Destination warehouse**](../Management/Warehouses.md) | Warehouse where the materials will be received. |
| **Notes** | Additional remarks related to the document. |

</details>

<details markdown="1">
<summary><strong>Details</strong></summary>

| Field | Description |
|-------|-------------|
| [**Material**](../../Assets/Materials/README.md) | The material being transferred ([product](../../Assets/Materials/Products.md), [semi product](../../Assets/Materials/SemiProducts.md), [raw material](../../Assets/Materials/RawMaterials.md), or [repro material](../../Assets/Materials/ReproMaterials.md)). |
| **Serial number** | The serial number of the unit being transferred. |
| **Best before** | Expiration date (for materials with shelf life). |
| [**Source location**](../Management/Locations.md) | Storage location in the source warehouse. |
| [**Destination location**](../Management/Locations.md) | Storage location where the material will be placed. |
| **Quantity (pc)** | Quantity to be transferred. |

</details>

## Actions

### Create an inter warehouse document

Click the [action button](../../../Common/UI/ActionButton.md) to create a new inter warehouse document.

1. Click **Add new**. Then select the **Source warehouse** and **Destination warehouse**.

    ![InterWarehouseNew](../Images/InterWarehouseNew.png)

2. In the **Details** section, scan or type a **serial number**, **EAN**, or material **name**.  
    - If only one match exists → details autofill immediately.  
    - If multiple matches exist → a selection list appears:

    ![InterWarehouseSearchResults](../Images/InterWarehouseSearchResults.png)

3. Select the correct item, and the system automatically fills all fields.
4. Adjust **Destination location** or **Quantity** if needed.  

    ![InterWarehouseDetails](../Images/InterWarehouseDetails.png)

5. Click **Save** to save the detail. You can add more items by repeating step 3.
6. Click **Save** on the top-left corner to save the transfer document.
7. When the physical transfer is completed at the destination warehouse, open the draft and click **Publish** to confirm the stock movement.

A newly created inter warehouse document appears in **Drafts**. Once published, it moves to **Committed** and stock is transferred immediately.

#### Notes

Each document includes a **Notes** section where you can enter any comments or additional information related to the transaction. Notes are saved together with the document and remain visible both in draft and committed versions.

### Move part of a material request

An inter warehouse document can be created from a [**material request**](../../Production/Documents/MaterialRequests.md). Its lines are listed under **Material request lines not yet transferred**. You can move only some of the materials in one transfer. The rest stays on the request for a later transfer.

1. Open the inter warehouse document.
2. Click the material you want to move.
3. Select the location to move the material from.
4. Save.

The moved material appears at the bottom of the document, under **No parent**. The materials that are not moved stay at the top, under **Material request lines not yet transferred**.

### Create an inter warehouse document from a production order

You can bring the materials needed for a [**production order**](../../Production/Documents/ProductionOrders.md#linked-documents) to the production area by creating an inter warehouse document from the order.

1. Open the production order and go to the **Linked documents** section.
2. Select **+ Empty inter warehouse**.
3. Select all or some of the materials, and enter the location and quantity for each one.
4. Click **Publish**.
5. Repeat steps 2 to 4 for the other materials, if necessary.

The inputs of the production order are shown in the document under **Not Yet Transferred**.

For example, a production order for one table needs 1 table top, 4 legs and 10 screws:

1. Create the first inter warehouse document, and move 10 screws and 2 legs.
2. Create a second inter warehouse document from the same production order. It lists the remaining materials under **Not Yet Transferred**: 1 table top and 2 legs.

The moved materials appear at the bottom of the document, under **No parent**. The materials that have not been moved stay at the top, under **Not Yet Transferred**.

![Inter warehouse document created from a production order](../Images/InterWarehouseProductionOrderLines.png "Inter warehouse document created from a production order")

### Delete an inter warehouse document

Draft documents can be deletedon the edit screen, but only if they contain **no material entries**.

If the draft still includes materials in the **Details** section:

1. Click the material serial number to open the **Edit detail** screen.  
2. Click **Delete** inside the Edit detail window to remove the material.  
3. Repeat this for all remaining materials.

Once the document contains no materials, you can click **Delete** to remove the draft.

> [!NOTE]
> Committed documents **cannot** be deleted.

## Menu

The menu provides additional actions available on this page.

Available actions:

- **Print**
- **Export to PDF**

For details about menu actions, see [**Menu actions**](../../../Common/Concepts/MenuActions.md).


