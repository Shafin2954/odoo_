{
    'name': 'CRM Custom Button by Shafin',
    'version': '1.0',
    'category': 'Sales/CRM',
    'summary': 'Add custom button to CRM opportunities',
    'description': """
        This module adds a custom green button to CRM opportunities view
        alongside the New Quotation, Won, and Lost buttons.
    """,
    'depends': ['crm'],
    'data': [
        'views/crm_lead_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'custom_crm_button/static/button.css',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
