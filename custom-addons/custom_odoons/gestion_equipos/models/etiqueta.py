from odoo import fields, models


class Etiqueta(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _description = 'Etiqueta de préstamo'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    descripcion = fields.Char(string='Descripción')
    prestamo_ids = fields.Many2many(
        comodel_name='equipo.prestamos.prestamo',
        relation='equipo_prestamos_prestamo_etiqueta_rel',
        column1='etiqueta_id',
        column2='prestamo_id',
        string='Préstamos',
    )
