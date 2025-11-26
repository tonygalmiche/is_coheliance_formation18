# -*- coding: utf-8 -*-

from odoo import models


class AccountMove(models.Model):
    _inherit = 'account.move'

    def _get_custom_sequence_number(self):
        """
        Surcharge pour ajouter le préfixe 'F' uniquement dans is_coheliance_formation18
        """
        # Récupérer le numéro de base depuis is_coheliance18
        custom_number = super()._get_custom_sequence_number()
        
        # Ajouter le préfixe 'F' pour les factures et avoirs clients et fournisseurs
        if self.move_type in ('out_invoice', 'in_invoice', 'out_refund', 'in_refund') and custom_number and not custom_number.startswith('F'):
            custom_number = 'F' + custom_number
        
        return custom_number
