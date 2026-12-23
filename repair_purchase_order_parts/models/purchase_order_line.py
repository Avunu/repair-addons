# Copyright 2026 Avunu LLC (avu.nu)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).
from odoo import fields, models


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    def _repair_part_price(self, repair):
        """The price this line's part has on `repair`, and so on its sale order:
        what the vendor charges after discount, per the line's unit of measure,
        in the repair order's currency. The place to add a markup.
        """
        self.ensure_one()
        return self.currency_id._convert(
            self.price_unit_discounted,
            repair.company_id.currency_id,
            repair.company_id,
            self.date_order or fields.Date.context_today(self),
            round=False,
        )

    def write(self, vals):
        """A price the vendor (or the office) corrects after the part was added
        to a repair order follows it there. A price somebody changed on the
        repair order stays.
        """
        if not {"price_unit", "discount"} & vals.keys():
            return super().write(vals)
        # sudo: a purchase user may have no right on repair orders
        moves = (
            self.env["stock.move"]
            .sudo()
            .search(
                [
                    ("created_purchase_line_ids", "in", self.ids),
                    ("repair_id", "!=", False),
                    ("repair_id.state", "!=", "cancel"),
                    ("repair_line_type", "=", "add"),
                ]
            )
            # Several lines behind one part: no single price to follow.
            .filtered(lambda move: len(move.created_purchase_line_ids) == 1)
        )
        following = moves.filtered(
            lambda move: not move.company_id.currency_id.compare_amounts(
                move.price_unit,
                move.created_purchase_line_ids._repair_part_price(move.repair_id),
            )
        )
        res = super().write(vals)
        for move in following:
            move.price_unit = move.created_purchase_line_ids._repair_part_price(
                move.repair_id
            )
        return res
