# -*- coding: utf-8 -*-
{
	'name': 'Stock Access Control Extension',
	'summary': 'Manage visibility of create and edit actions in stock reports based on user groups.',
	'description': """
Stock Access Control
===================
This module restricts the visibility of the "Create" (جديد) and "Edit" (القلم) 
buttons on the stock on hand report. Only users belonging to the specified 
security group will be able to see and interact with these actions.
    """,
	'author': 'Your Name / Company',
	'website': 'https://www.yourwebsite.com',
	'category': 'Inventory/Warehouse',
	'version': '18.0.1.0.0',
	'license': 'LGPL-3',

	# Core dependencies required for this module to work
	'depends': [
		'base',
		'stock',
	],

	'data': [
		'security/security_groups.xml',
		'views/product_product.xml',
	],

	'installable': True,
	'application': False,
	'auto_install': False,
}