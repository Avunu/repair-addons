<!-- odoo-nix:begin header -->

<div align="center">

<img src="repair_customer_reference/static/description/icon.svg" width="80" alt="">

# Avunu repair addons

Stages, vehicles, labor and purchasing for Odoo repair orders

[![CI](https://github.com/Avunu/repair-addons/actions/workflows/ci.yml/badge.svg?branch=18.0)](https://github.com/Avunu/repair-addons/actions/workflows/ci.yml)
[![License: AGPL-3](https://img.shields.io/badge/license-AGPL--3-blue)](LICENSE)
[![Odoo 18.0](https://img.shields.io/badge/Odoo-18.0-blue)](https://github.com/odoo/odoo/tree/18.0)
[![Documentation](https://img.shields.io/badge/docs-docs.avunu.net-blue)](https://docs.avunu.net/repair-addons/)

</div>

<!-- odoo-nix:end header -->

## Overview

These addons extend Odoo's Repairs app and the modules of [OCA/repair](https://github.com/OCA/repair) for a working repair shop.

<!-- odoo-nix:begin addons -->

## Addons

### [Repair Customer Reference](repair_customer_reference/README.md)

`repair_customer_reference`

A sale order has a Customer Reference (`client_order_ref`), the customer's own PO
number. This module gives the repair order the same field, so a repair tied to a
customer PO can carry it from the start, and copies it to the quotation created from the
repair.

### [Repair Fleet Vehicle](repair_fleet_vehicle/README.md)

`repair_fleet_vehicle`

Links repair orders to customer vehicles for a mechanic / repair-shop workflow on Odoo
18 Community.

### [Repair Order Template Services](repair_order_template_service/README.md)

`repair_order_template_service`

Extends OCA `repair_order_template` so templates can carry **service lines** (from OCA
`repair_service`) in addition to spare parts.

### [Repair Purchase Order Parts](repair_purchase_order_parts/README.md)

`repair_purchase_order_parts`

Lets a repair order be built before its parts are on hand: add a purchase order's lines
to an existing repair order's Parts in one click, once that purchase order exists (e.g.
from a NAPA/EDI PDF import).

### [Repair Service Sale Order Sync](repair_service_so_sync/README.md)

`repair_service_so_sync`

OCA `repair_service` pushes service (labor) lines to the sale order only at "Create
Quotation" time — services added, changed, or removed on the repair order **afterwards**
never reach the customer-facing quotation.

### [Repair Stages](repair_stage/README.md)

`repair_stage`

Configurable kanban stages for repair orders, the same way Project, CRM and Maintenance
have stages. Each stage belongs to one core repair status (`state`); several stages can
share a status. The core workflow keeps running off `state` alone, so stock
reservations, parts availability and the Confirm / Start / End buttons behave exactly as
before.

### [Repair Timesheet Time Control](repair_timesheet_time_control/README.md)

`repair_timesheet_time_control`

Glue between OCA's `repair_timesheet` (which links timesheet lines to a repair order)
and `project_timesheet_time_control` (which provides the start/stop timer). Neither
knows about the other: the timer ships wired to projects and tasks only, and the repair
order's Timesheets tab is manual entry. This module puts **Start Timer / Stop Timer** on
the repair order itself.

<!-- odoo-nix:end addons -->

<!-- odoo-nix:begin installation -->

## Installation

In a project built with [odoo-nix](https://github.com/Avunu/odoo-nix):

```sh
odoo module add Avunu/repair-addons 18.0-release
```

Anywhere else, clone the repository and add it to your `addons_path`:

```sh
git clone --branch 18.0-release https://github.com/Avunu/repair-addons.git
```

Each addon is also a zip and a wheel on the [releases page](https://github.com/Avunu/repair-addons/releases).

The addons build on others from [OCA/fleet](https://github.com/OCA/fleet), [OCA/project](https://github.com/OCA/project) and [OCA/repair](https://github.com/OCA/repair). Each addon's `__manifest__.py` lists what it needs.

<!-- odoo-nix:end installation -->

<!-- odoo-nix:begin support -->

## Support

- Documentation: [docs.avunu.net/repair-addons/](https://docs.avunu.net/repair-addons/)
- Bug reports and questions: [GitHub issues](https://github.com/Avunu/repair-addons/issues)
- E-mail: <mail@avu.nu>

<!-- odoo-nix:end support -->

<!-- odoo-nix:begin development -->

## Development

```sh
direnv allow         # or: nix develop --no-pure-eval
devenv up            # PostgreSQL, Odoo and Mailpit
odoo db provision    # a database with every addon here installed
odoo test repair_customer_reference
```

Pull requests go to `18.0`. The managed files, checks and release flow are described in the [standards documentation](https://docs.avunu.net/odoo-nix/docs/standards/).

<!-- odoo-nix:end development -->

<!-- odoo-nix:begin license -->

## License

AGPL-3, Copyright (c) Avunu LLC → [LICENSE](LICENSE)

<!-- odoo-nix:end license -->
