# Copyright 2026 Avunu LLC (avu.nu)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from odoo import _, api, models
from odoo.exceptions import ValidationError


class AccountAnalyticLine(models.Model):
    _inherit = "account.analytic.line"

    def _inverse_date_time_end(self):
        """Clock Out sets the duration, in hours, from the two clock times.

        project_timesheet_time_control takes the gap with ``timedelta.seconds``,
        which wraps at a day: a shift over 24 hours loses whole days, and a
        clock out before the clock in reads as a shift of nearly a day. Repair
        lines take the total instead, so the office can correct a time without
        the duration going wrong. Other lines keep the base behaviour.
        """
        repair_lines = self.filtered("repair_order_id")
        hour_uom = self.env.ref("uom.product_uom_hour")
        for line in repair_lines.filtered(
            lambda x: x.date_time and x.date_time_end and x.product_uom_id == hour_uom
        ):
            line.unit_amount = line._duration(line.date_time, line.date_time_end)
        return super(AccountAnalyticLine, self - repair_lines)._inverse_date_time_end()

    @api.constrains("date_time", "date_time_end")
    def _check_repair_clock_out(self):
        """A repair line's Clock Out has to come after its Clock In.

        Only checked when both are set: a running timer has no Clock Out yet.
        """
        for line in self.filtered("repair_order_id"):
            if (
                line.date_time
                and line.date_time_end
                and line.date_time_end <= line.date_time
            ):
                raise ValidationError(_("Clock Out has to be after Clock In."))

    @api.model
    def default_get(self, fields_list):
        """Normalise fields_list to a list.

        Two OCA modules in this stack disagree about the type:
        project_timesheet_time_control's hr.timesheet.switch.action_switch
        hands default_get a ``dict_keys`` (``_fields.keys()``), while
        hr_timesheet_time_control_begin_end's override does
        ``fields_list + ["product_uom_id"]``, which only works on a list.

        The result is a TypeError the first time a technician starts a timer
        on a record with no earlier line to resume -- the resume path copies
        an existing line instead and never calls default_get, so it only
        breaks the very first stint.
        """
        return super().default_get(list(fields_list))
