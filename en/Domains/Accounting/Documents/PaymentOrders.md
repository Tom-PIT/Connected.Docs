<!-- app_route: /accounting/bank/payment-orders -->
<!-- app_label: Payment orders -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/en/Domains/Accounting/Documents/PaymentOrders/ -->
<!-- canonical_source_title: Payment orders -->

# Payment orders
The **Payment orders** screen is used to create and manage outgoing payment instructions to external recipients, such as suppliers or service providers. Payment orders represent an intention to pay and track the lifecycle of a payment from draft to paid status.

**Payment orders** include details about the payer, recipient, amount, and payment purpose. They help ensure that payments are properly documented and tracked within the accounting system.

To access this screen, go to **Accounting / Bank / Payment orders** in the [navigation](../../../Common/UI/Navigation.md).

> [!NOTE]
> * Payment orders are typically created after receiving supplier invoices.
> * Publishing a payment order does not automatically execute a bank transaction.

## List view
The list view displays payment orders and provides filters to help manage them.

![Payment orders list](../Images/PaymentOrdersList.png "Payment orders list")

Available filters:

* **Document date**
* **View**

    * Draft
    * Unpaid
    * Paid
* **Organization bank account**

Each row shows the document identifier, recipient, date, and amount.

## Status flow
Payment orders follow a simple lifecycle:

1. **Draft**

    * Payment order is being prepared
    * Fields can be edited

2. **Unpaid**

    * Payment order has been published
    * Payment is pending

3. **Paid**

    * Payment has been completed

## Fields
<details open markdown="1">
<summary><strong>Document</strong></summary>

| Field           | Description                                               |
| --------------- | --------------------------------------------------------- |
| [**Code**](../../../Common/UI/ActionButton.md) | Unique identifier of the payment order.                   |
| **Document date**   | Date the payment order is created.                        |
| **Due date**        | Date by which the payment should be executed (mandatory). |
| **Payment date**    | Date the payment was executed.                            |
| **Amount**          | Payment amount.                                           |
| [**Currency**](../../../Common/Management/Currencies.md) | Currency of the payment (for example Euro).                      |
| **Purpose code**    | Code describing the payment purpose (mandatory).          |
| **Payment purpose** | Textual description of the payment purpose (mandatory).   |

</details>

<details markdown="1">
<summary><strong>Payer</strong></summary>

| Field                     | Description                                     |
| ------------------------- | ----------------------------------------------- |
| [**Organization bank account**](../../Sales/Management/OrganizationBankAccounts.md) | Bank account used to pay the amount.            |
| **Reference type**            | Reference type used by the payer (mandatory).   |
| **Reference number**          | Reference number used by the payer (mandatory). |

</details>

<details markdown="1">
<summary><strong>Recipient</strong></summary>

| Field            | Description                                             |
| ---------------- | ------------------------------------------------------- |
| **Type**             | Recipient type (for example Company).                          |
| [**Recipient**](../../../Common/Management/BusinessDirectory.md) | Business receiving the payment (mandatory).             |
| [**Bank account**](../../../Common/Management/BankAccounts.md) | Recipient bank account (mandatory).                     |
| **Reference type**   | Reference type required by the recipient (mandatory).   |
| **Reference number** | Reference number required by the recipient (mandatory). |

</details>

## Actions

### Create a payment order
1. Click the [action button](../../../Common/UI/ActionButton.md) to create a new payment order
2. Enter the required document, payer, and recipient information
3. Click **Publish** to move the payment order from *Draft* to *Unpaid*

    ![Payment order – draft](../Images/PaymentOrderNew.png "Payment order – draft")

### Edit a payment order
You can edit a payment order while it is in **Draft** status.

- Open the payment order from the list
- Update document fields (dates, amount, currency, purpose) and payer/recipient details
- Click **Save** to apply changes

Published (Unpaid/Paid) payment orders restrict editing to preserve accounting integrity.

### Mark as paid
When a payment order is in **Unpaid** status, it can be marked as paid.

1. Open an unpaid payment order
2. Click **Mark as paid**
3. The payment order status changes to **Paid**

    ![Payment order – unpaid](../Images/PaymentOrderUnpaid.png "Payment order – unpaid")

## Delete a payment order

Payment orders can be deleted while in **Draft** status.

Once published, deletion may be restricted to preserve accounting integrity.

> [!IMPORTANT]
> Deleting payment orders that are already unpaid or paid may affect payment tracking and auditability.

## Menu

This page includes menu actions in two places.

Menu actions are available through the **Menu** button located in the top-right corner of the list or document page.

### List menu

The list menu provides actions for the currently displayed list.

Available action:

- **Turn on/off export mode**

### Document menu

The document menu provides actions for the currently opened document.

Available action:

- **Export to XML**

For details about menu actions, see [**Menu actions**](../../../Common/Concepts/MenuActions.md).
