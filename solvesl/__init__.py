"""Project package init. Allows PyMySQL to act as MySQLdb if needed."""

try:  # optional; only relevant if DATABASE_URL uses mysql/mariadb
    import pymysql
    pymysql.install_as_MySQLdb()
except Exception:
    pass


