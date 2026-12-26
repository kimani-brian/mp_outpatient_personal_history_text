from odoo import fields, models


class HmsAppointment(models.Model):
    _inherit = 'hms.appointment'

    mp_appetite_text = fields.Char(string='Appetite (Text)')
    mp_sleep_text = fields.Char(string='Sleep (Text)')
    mp_bladder_text = fields.Char(string='Bladder (Text)')
    mp_bowel_text = fields.Char(string='Bowel Habits (Text)')
