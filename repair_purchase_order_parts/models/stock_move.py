# Copyright 2026 Avunu LLC (avu.nu)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).
from odoo import models


class StockMove(models.Model):
    _inherit = "stock.move"

    def write(self, vals):
        """Core sends a part's price to the sale order only when it creates the
        line there; a price set on the repair order later follows too."""
        res = super().write(vals)
        if "price_unit" in vals:
            self._update_repair_sale_order_line_price()
        return res

    def _prepare_repair_so_line_vals(self):
        vals = super()._prepare_repair_so_line_vals()
        if vals.get("price_unit"):
            # A price unlike the technical one is one set by hand to the sale
            # order. Without this it takes the price for its own, and replaces it
            # with the product's sales price when the quantity changes.
            vals["technical_price_unit"] = 0.0
        return vals

    def _update_repair_sale_order_line_price(self):
        for move in self:
            line = move.sale_line_id
            if (
                move.repair_id
                and move.repair_line_type == "add"
                and not move.repair_id.under_warranty
                and line
                and line._repair_price_can_change()
            ):
                line.price_unit = move.price_unit

    def action_add_from_purchase_order_repair(self):
        """Control-row button in the repair order's Parts list.

        Mirrors the core action_add_from_catalog_repair trampoline: a
        control-row button's `self` is an empty stock.move recordset, so
        the parent repair order is resolved from context instead.
        """
        repair_order = self.env["repair.order"].browse(self.env.context.get("order_id"))
        return repair_order.action_add_parts_from_purchase_order()
