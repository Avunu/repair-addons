# Copyright 2026 Avunu LLC (avu.nu)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from odoo import api, models


class RepairOrder(models.Model):
    _name = "repair.order"
    _inherit = ["repair.order", "hr.timesheet.time_control.mixin"]

    @api.model
    def _relation_with_timesheet_line(self):
        """Field on account.analytic.line that points back at us.

        Added by repair_timesheet; it is the whole reason the generic mixin
        can drive a timer from a repair order.
        """
        return "repair_order_id"

    @api.depends("timesheet_ids.unit_amount", "timesheet_ids.date_time")
    def _compute_show_time_control(self):
        # The mixin declares no dependencies of its own, so without these the
        # button would keep reading "Start" until the form was reloaded.
        return super()._compute_show_time_control()

    def _timesheet_default_project(self):
        """Project the timer logs to when the technician doesn't pick one.

        A timesheet cannot exist without a project: hr_timesheet skips any
        analytic line that has neither project nor task ("It is not a
        timesheet"), and the time control only recognises running lines whose
        project allows timesheets. Configure one company-wide and starting
        work on a repair order becomes a single tap.
        """
        self.ensure_one()
        return self.company_id.repair_timesheet_project_id

    def button_start_work(self):
        # No default Description. The job ID and vehicle used to be prefixed to
        # every line, which pushed the service it was logged against off the
        # table cell. The line's Service says what the time was for, and the
        # technician types a Description (the wizard requires one).
        result = super().button_start_work()
        result["context"].update(
            {
                "default_project_id": self._timesheet_default_project().id,
                # Set explicitly rather than relying on the client: the wizard
                # reads these to find the technician's previous stint on this
                # same repair order (see hr.timesheet.switch).
                "active_model": self._name,
                "active_id": self.id,
            }
        )
        return result
