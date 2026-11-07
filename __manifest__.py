# -*- coding: utf-8 -*-

{
  "name" : "InfoSaône - Module Odoo 18 pour Coheliance Formation",
  "version" : "0.1",
  "author" : "InfoSaône / Tony Galmiche",
  "category" : "InfoSaône",
  "description": """
InfoSaône - Module Odoo 18 pour Coheliance Formation
====================================================

InfoSaône - Module Odoo 18 pour Coheliance Formation
""",
  "maintainer": "InfoSaône",
  "website": "http://www.infosaone.com",

  "depends" : [
    "is_coheliance18",
    "account",
  ], 
  "init_xml" : [],            
  "demo_xml" : [],            
  "data" : [
      "views/layouts.xml",
  ],   

   'assets': {
        'web.assets_backend': [
            'is_coheliance_formation18/static/src/scss/styles.scss',
        ],
    },



  "installable": True,         
  "active": False,            
  "application": True,
  "license": "AGPL-3",
}


