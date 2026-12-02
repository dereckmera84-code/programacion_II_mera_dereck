# models/equipo.py
from odoo import fields, models


class Equipo(models.Model):
    _name = 'equipo.prestamos.equipo'
    _description = 'Equipo disponible para préstamo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de inventario')
    categoria = fields.Selection([
        ('motos', 'Motos'),
        ('autos', 'Autos'),
        ('todo_terreno', 'Todo Terreno'),
        ('otro', 'Otro'),
    ], string='Categoría')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('prestado', 'Prestado'),
        ('mantenimiento', 'En mantenimiento'),
    ], string='Estado', default='disponible')