# Part of Odoo. See LICENSE file for full copyright and licensing details.
from lxml import etree
from odoo import models, api


class ProductProduct(models.Model):
	_inherit = "product.product"

	@api.model
	def get_view(self, view_id=None, view_type='form', **options):
		res = super(ProductProduct, self).get_view(view_id=view_id, view_type=view_type, **options)

		# نطبق التعديل فقط على views اللي فيها زر Create
		if view_type in ('list'):
			if not self.env.user.has_group('stock_security_rules.group_stock_hand_editor'):
				doc = etree.XML(res['arch'])
				# إخفاء زر Create
				doc.set('create', 'false')
				res['arch'] = etree.tostring(doc, encoding='unicode')

		return res

	# @api.model
	# def get_view(self, view_id=None, view_type='form', **options):
	# 	res = super(ProductProduct, self).get_view(view_id=view_id, view_type=view_type, **options)
	# 	target_view_id = self.env.ref('stock.product_product_stock_tree').id
	# 	if view_type == 'list' and view_id == target_view_id:
	# 		if not self.env.user.has_group('stock_security_rules.group_stock_hand_editor'):
	# 			doc = etree.XML(res['arch'])
	# 			doc.set('create', 'false')
	# 			doc.set('edit', 'false')
	# 			res['arch'] = etree.tostring(doc, encoding='unicode')
	# 	return res
