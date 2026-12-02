# models/Marca.py
from odoo import fields, models


class Marca(models.Model):
    _name = 'equipo.marcas'
    _description = 'Marca de Equipos'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Marca')
    descripcion = fields.Char(string='Descripción de la Marca')
    