@echo off
mysql -u root -pSuryansh@422 < sql\schema.sql
mysql -u root -pSuryansh@422 < sql\indexes.sql
mysql -u root -pSuryansh@422 < sql\procedures.sql
mysql -u root -pSuryansh@422 < sql\triggers.sql
echo "Database reset complete."
