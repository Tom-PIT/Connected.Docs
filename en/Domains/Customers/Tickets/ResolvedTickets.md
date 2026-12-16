<!-- app_route: /customer-support/resolved-tickets -->
<!-- app_label: Resolved tickets -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/en/Domains/Customers/Tickets/ResolvedTickets/ -->
<!-- canonical_source_title: Resolved tickets -->

# Resolved tickets

The **Resolved tickets** screen provides an overview of tickets that have completed their lifecycle.  
It is used to review completed work, inspect ticket history, and optionally reopen tickets if further action is required.

To access this screen, go to **Customers / Tickets / Resolved tickets** in the [navigation](../../../Common/UI/Navigation.md).

## Resolved tickets list

The list displays all tickets with status **Resolved**.

![Resolved tickets list](../Images/ResolvedTicketsList.png)

Each ticket row shows:

- Ticket number and subject
- Resolution date
- Desk the ticket belongs to

Clicking on a ticket title opens the full ticket detail view.

### Filters

Resolved tickets can be filtered using the left panel:

- **Date**
- **Desk**
- **Tags**
- **Reason resolved**

## Fields

| Field | Description |
|-----|------------|
| **Subject** | Short title describing the resolved issue |
| **Number** | Unique ticket identifier |
| **[Desk](../Management/Desks.md)** | Desk the ticket belongs to |
| **Channel** | Origin of the ticket (**Web**, **Phone**, **Email**) |
| **Author** | User who created the ticket |
| **Assigned** | User who handled the ticket |
| **[Tags](Tickets.md#fields)** | Classification labels |
| **Priority** | Ticket priority level (**Low**, **Normal**, **High**) |
| **Created** | Ticket creation timestamp |
| **Activated** | Timestamp when ticket became active |
| **Resolved** | Timestamp when ticket was resolved |

## Review a resolved ticket

Opening a resolved ticket displays the same detailed view as active tickets, including:

- Ticket metadata
- Description and attachments
- Full comment history
- Audit trail

Most fields are read-only; you can still update selected options (such as **Subject**, **Description**, **Priority**, etc.), add comments, and use actions via the [action button](../../../Common/UI/ActionButton.md).

## Reopen a ticket

From the ticket detail view, reopen a resolved ticket via the [action button](../../../Common/UI/ActionButton.md).

Available options include:

- **Save as New**
- **Save as Active**

![Reopen ticket options](../Images/TicketsMoveTicketsButton.png)

When reopened:

- The ticket is removed from the **Resolved tickets** list
- It reappears in the **[Tickets](Tickets.md)** screen
- Its status is updated accordingly

## Menu

Menu actions are available through the **Menu** button in the top-right corner of the page.

### List menu

The list menu provides actions for the currently displayed list.

Available actions:

- **Export** exports the resolved tickets list to a **CSV** file.

### Document menu

The document menu provides actions for the currently opened ticket.

![Ticket menu](../Images/TicketsMenu.png)

Available actions:

- **Subscribe/Unsubscribe to ticket**
- **View subscribers**
- **Share**
- **Record effort**

> [!NOTE]
> Manage your per‑desk notification preferences in [**Notification settings**](../Management/NotificationsSettings.md).

For details about menu actions, see [**Menu actions**](../../../Common/Concepts/MenuActions.md).