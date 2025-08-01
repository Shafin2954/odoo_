from odoo import models, _

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    def action_ninn_button(self):
        """Button action"""
        for lead in self:
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'type': 'success',
                    'message': _('Button00 clicked!'),
                    'sticky': False,
                }
            }
