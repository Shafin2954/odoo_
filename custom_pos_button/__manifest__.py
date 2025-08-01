{
    'name': 'Custom POS Button by Shafin',
    'version': '1.0',
    'category': 'Point of Sale',
    'summary': 'Adds a custom button in POS menu',
    'description': """
        This module adds a custom button to the Point of Sale menu.
    """,
    'depends': ['point_of_sale'],
    'assets': {
        'point_of_sale.assets': [
            'custom_pos_button/static/src/xml/CustomButton.xml',
            'custom_pos_button/static/src/js/CustomButton.js',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
