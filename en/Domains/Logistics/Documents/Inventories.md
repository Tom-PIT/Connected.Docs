<!-- app_route: /warehouse/documents/inventories --> 
<!-- app_label: Inventories --> 
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/en/Domains/Logistics/Documents/Inventories/ --> 
<!-- canonical_source_title: Inventories -->

# Inventories

An **Inventory** document is used to verify and correct stock quantities at a specific warehouse location. It compares the **theoretical stock** stored in the system with the **actual stock** physically present on the shelves. If differences are found, you can update the quantities and publish the document to adjust the stock levels accordingly.

Inventory checks are performed per location and show all materials stored there, along with indicators of missing or excess items. You can open the **Stock view by location** or the **Stock view by serial number** directly from related screens to understand how stock levels were formed. Minimum and maximum thresholds shown in summaries can be configured in the **[Stock boundaries](../Management/StockBoundaries.md)** code list.

> [!TIP]
> For a full demonstration, see the **[Inventory](https://www.youtube.com/watch?v=Rc4qqTdxKn8)** video tutorial.

To access Inventories, go to **Logistics / Documents / Inventories** in the [navigation](../../../Common/UI/Navigation.md).

## List of inventory documents

The **Inventories** page displays all inventory documents.  
You can filter the list using the left sidebar, which includes:

- **Document dates**
- **View**  
    - *Drafts* — documents created but not yet published  
    - *Committed* — published inventory adjustments
- **Author**
- **Warehouse**

A color indicator next to each document shows its status:

- **Green** — committed  
- **Gray** — draft

Click any document to open and review its contents.

**List view example:**

![Inventories](../Images/Inventories.png "Inventories list")

## Fields

<details open markdown="1">
<summary><strong>Document</strong></summary>

| Field | Description |
|-------|-------------|
| [**Code**](../../../Common/UI/DocumentCodes.md) | System-generated unique identifier for the inventory document. |
| **Document date** | Date when the inventory count is performed or recorded. |
| [**Warehouse**](../Management/Warehouses.md) | Warehouse where the inventory verification is taking place. |
| [**Location**](../Management/Locations.md) | Specific location within the selected warehouse that is being verified. |

</details>

<details markdown="1">
<summary><strong>Details</strong></summary>

| Field | Description |
|-------|-------------|
| [**Material**](../../Assets/Materials/README.md) | The material stored at the selected location ([product](../../Assets/Materials/Products.md), [semi product](../../Assets/Materials/SemiProducts.md), [raw material](../../Assets/Materials/RawMaterials.md), or [repro material](../../Assets/Materials/ReproMaterials.md)). |
| **Location** | Storage location where the inventory is being performed. |
| **Theoretical (quantity)** | Quantity currently recorded in the system. |
| **Actual (quantity)** | Physically verified quantity (editable). |

</details>

## Actions

### Create an inventory document

Click the action button to create a new inventory document.

1. Click **Add new** to create a new inventory session. 

2. Select a warehouse and location. The system automatically loads all materials recorded at that location. 

    ![InventoryNew](../Images/InventoryNew.png "New inventory document")


3. The **Summary** section displays the current inventory status:

    - **Non allocated** — materials that have not yet been counted
    - **Missing** — materials where the actual quantity is lower than the theoretical quantity
    - **Excess** — materials where the actual quantity is higher than the theoretical quantity

4. In the **Details** section, the **Actual** column shows **0** by default. Edit the values in this column to reflect the real number found physically at the location. When an actual value is lower or higher than the theoretical value, it will be reflected in the **Missing** and **Excess** sections of the **Summary**.

    ![InventoryEdit](../Images/InventoryEdits.png)

    The **Theoretical** quantity is read-only. Only the **Actual** quantity can be edited.

5. Once all materials have been checked and actual values are entered, the **Non allocated** section of the **Summary** will turn green and show **0**.

6. Click **Publish** to confirm the inventory. This action adjusts the system stock levels to match the actual physical quantities.

A newly created inventory document appears in **Drafts**. Once published, it moves to **Committed** and stock levels are corrected.

 > [!NOTE]
 > The values shown under **Missing** and **Excess** indicate how many **different materials** have discrepancies. They do not represent the number of missing or extra pieces, only the number of materials affected.

## Edit an inventory document

In the list view, click on a document **Code** to open it. In **Draft** status, you can modify header fields and details as needed. You can also use the menu options to print or export the document in PDF format.

#### Notes

Use the **Notes** section to record any comments related to the inventory process.

### Delete an inventory document

- Click **Delete** in the edit screen to remove a **draft** inventory document. After confirmation, the document is removed from the system without affecting inventory.
- Committed inventory documents **cannot** be deleted or reversed.

## Menu

The menu provides additional actions available on this page.

Available actions:

- **Print**
- **Export to PDF**

For details about menu actions, see [**Menu actions**](../../../Common/Concepts/MenuActions.md).
