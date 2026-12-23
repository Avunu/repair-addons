# Copyright 2026 Avunu LLC (avu.nu)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).
from odoo import models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    def _repair_price_can_change(self):
        """Whether a new price on the repair order's part still reaches this
        line: not once its order is cancelled or locked, or it is invoiced."""
        self.ensure_one()
        return (
            self.order_id.state != "cancel"
            and not self.order_id.locked
            and not self.invoice_lines
        )
