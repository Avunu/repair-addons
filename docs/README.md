---
title: "Avunu repair addons"
description:
  "Odoo 18.0 modules for the Repairs app: configurable stages, customer vehicles from
  Fleet, service lines on templates and quotations, a work timer on the repair order,
  and parts taken from purchase orders."
---

Odoo 18.0 modules for the Repairs app: configurable stages, customer vehicles from
Fleet, service lines on templates and quotations, a work timer on the repair order, and
parts taken from purchase orders. They are built and maintained by
[Avunu LLC](https://avunu.net) and published for anyone to use. They extend Odoo's core
`repair` module and the modules in [OCA/repair](https://github.com/OCA/repair).

Installing `repair_fleet_vehicle` widens Fleet officers' access. Core Fleet limits them
to the vehicles they drive, which suits company cars but not a shop's customer vehicles,
so the addon adds rules that let officers reach every vehicle, odometer reading and
service log; their access rights and the multi-company rules still apply.

OCA `repair_service` adds service lines to repair orders so they can be added to the
sale order, and OCA `repair_timesheet` links timesheet lines to a repair order. The
service and time addons here build on them.

<!-- odoo-nix:begin addons -->

<!-- prettier-ignore-start -->

## Addons

### [Repair Customer Reference](repair_customer_reference.md)

`repair_customer_reference`

A sale order has a Customer Reference (`client_order_ref`), the customer's own PO
number. This module gives the repair order the same field, so a repair tied to a
customer PO can carry it from the start, and copies it to the quotation created from the
repair.

### [Repair Fleet Vehicle](repair_fleet_vehicle.md)

`repair_fleet_vehicle`

Links repair orders to customer vehicles for a mechanic / repair-shop workflow on Odoo
18 Community.

### [Repair Order Template Services](repair_order_template_service.md)

`repair_order_template_service`

Extends OCA `repair_order_template` so templates can carry **service lines** (from OCA
`repair_service`) in addition to spare parts.

### [Repair Purchase Order Parts](repair_purchase_order_parts.md)

`repair_purchase_order_parts`

Lets a repair order be built before its parts are on hand: add a purchase order's lines
to an existing repair order's Parts in one click, once that purchase order exists (e.g.
from a NAPA/EDI PDF import).

### [Repair Service Sale Order Sync](repair_service_so_sync.md)

`repair_service_so_sync`

OCA `repair_service` pushes service (labor) lines to the sale order only at "Create
Quotation" time — services added, changed, or removed on the repair order **afterwards**
never reach the customer-facing quotation.

### [Repair Stages](repair_stage.md)

`repair_stage`

Configurable kanban stages for repair orders, the same way Project, CRM and Maintenance
have stages. Each stage belongs to one core repair status (`state`); several stages can
share a status. The core workflow keeps running off `state` alone, so stock
reservations, parts availability and the Confirm / Start / End buttons behave exactly as
before.

### [Repair Timesheet Time Control](repair_timesheet_time_control.md)

`repair_timesheet_time_control`

Glue between OCA's `repair_timesheet` (which links timesheet lines to a repair order)
and `project_timesheet_time_control` (which provides the start/stop timer). Neither
knows about the other: the timer ships wired to projects and tasks only, and the repair
order's Timesheets tab is manual entry. This module puts **Start Timer / Stop Timer** on
the repair order itself.

<!-- prettier-ignore-end -->

<!-- odoo-nix:end addons -->

## Branches

`develop` is the default branch and where pull requests go. Its code targets Odoo 18.0,
the series named in `.odoo-series`. `18.0` follows `develop` automatically (a workflow
fast-forwards it after every push) and is the branch to install or pin. When a newer
Odoo series is maintained, it gets its own branch (`19.0`, …) and changes flow up to it
from `develop`.

## Install

Requires Odoo 18.0 and a PostgreSQL database. Pick the module or modules you want; each
pulls in the modules it depends on (see below), and those must be on your `addons_path`
first.

With a plain Odoo checkout, clone this repository on its `18.0` branch and add it to the
addons path:

```sh
git clone --branch 18.0 https://github.com/Avunu/repair-addons.git
odoo-bin --addons-path=odoo/addons,/path/to/repair-addons,<your other addons paths> \
  -d <database> -i <module> --stop-after-init
```

With [odoo-nix](https://github.com/Avunu/odoo-nix), add the repository from the dev
shell. `odoo module add` accepts an `owner/repo` and a branch, adds it as a submodule,
and the addons path is regenerated from the folders present (run `direnv reload`
afterwards):

```sh
odoo module add Avunu/repair-addons 18.0
```

Add the OCA repositories your modules need the same way, for example
`odoo module add OCA/repair 18.0`.

## Dependencies

Each module's `__manifest__.py` is the source of truth. Besides Odoo core modules
(`repair`, `purchase`, `purchase_repair`), the modules depend on the following. The OCA
repositories listed are the 18.0 branches; clone the ones your chosen modules need.

| Module                          | Needs from OCA or others                                                                                                                                                    | Python packages |
| ------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- |
| `repair_stage`                  | none beyond core                                                                                                                                                            | none            |
| `repair_fleet_vehicle`          | `fleet_vehicle_ownership` ([OCA/fleet](https://github.com/OCA/fleet))                                                                                                       | none            |
| `repair_customer_reference`     | none beyond core                                                                                                                                                            | none            |
| `repair_order_template_service` | `repair_order_template` and `repair_service` ([OCA/repair](https://github.com/OCA/repair))                                                                                  | none            |
| `repair_service_so_sync`        | `repair_service` ([OCA/repair](https://github.com/OCA/repair))                                                                                                              | none            |
| `repair_timesheet_time_control` | `repair_timesheet` and `base_repair_config` ([OCA/repair](https://github.com/OCA/repair)), `project_timesheet_time_control` ([OCA/project](https://github.com/OCA/project)) | none            |
| `repair_purchase_order_parts`   | none beyond core                                                                                                                                                            | none            |

`repair_timesheet_time_control` also works with modules it does not require: with
`hr_timesheet_begin_end` and `hr_timesheet_time_control_begin_end`
([OCA/timesheet](https://github.com/OCA/timesheet)) installed, stopped timers show
clock-in and clock-out hours, and with `repair_fleet_vehicle` installed, the timer's
prefilled description names the vehicle.

## Development

The repository carries its own development environment, built by
[odoo-nix](https://github.com/Avunu/odoo-nix) in addons mode. OCB and the repositories
these modules depend on are flake inputs pinned in `flake.lock`, and the Python
environment is locked in `nix/`. You need Nix with flakes, and optionally direnv.

```sh
git clone https://github.com/Avunu/repair-addons.git && cd repair-addons
direnv allow                  # or: nix develop --no-pure-eval
devenv up                     # PostgreSQL, Odoo and Mailpit
odoo db provision             # a database with every module here installed
odoo test repair_fleet_vehicle
```

After `nix flake update`, or when a module gains a `depends` or a Python requirement,
run `odoo project relock` and commit `flake.lock` and `nix/`. A new dependency on
another repository also needs its input and an `externalSources` entry in `flake.nix`.
See odoo-nix's
[A repository of addons](https://github.com/Avunu/odoo-nix/blob/main/docs/scaffolding/addons-repository.md).

## Tests

Odoo runs a module's tests when you install or update it with `--test-enable`. Select a
module's tests with a `--test-tags` filter and use a throwaway database:

```sh
odoo-bin -c odoo.conf -d <testdb> -i <module> \
  --test-enable --test-tags /<module> --stop-after-init
```

Every module has automated tests. `repair_stage` also includes a browser tour of the
repairs board (dragging cards between stages) that runs after install; Odoo skips it
when it cannot find a Chrome or Chromium browser.

## Licence

Every module is licensed under the
[GNU Affero General Public License v3.0 or later](https://github.com/Avunu/repair-addons/blob/18.0/LICENSE).
The licence of each module is also stated in its `__manifest__.py` (`AGPL-3`, Odoo's
identifier for version 3). No module vendors third-party code.

## Provenance

These modules were first developed in a private Avunu project and imported here.
