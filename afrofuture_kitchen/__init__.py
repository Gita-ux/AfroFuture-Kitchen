import sys
import pymysql

# 1. On force l'utilisation de pymysql comme connecteur
pymysql.install_as_MySQLdb()

# 2. Astuce pour injecter la constante COMMAND manquante demandée par Django
import MySQLdb.constants.FIELD_TYPE
sys.modules['MySQLdb.constants.COMMAND'] = MySQLdb.constants.FIELD_TYPE

# 3. On contourne la restriction de version de MariaDB (XAMPP)
from django.db.backends.mysql import base
base.DatabaseWrapper.mysql_version = (10, 6, 0)

# 4. DOUBLE VERROUILLAGE : On coupe TOUTES les fonctionnalités RETURNING de Django
base.DatabaseFeatures.can_return_rows_from_bulk_insert = False
base.DatabaseFeatures.can_return_columns_from_insert = False
base.DatabaseFeatures.has_select_for_update_of = False