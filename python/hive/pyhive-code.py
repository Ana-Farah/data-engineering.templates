from pyhive import hive
from getpass import getpass

pwd = getpass('Senha de rede: ')
conn = hive.Connection(host="<hive_load_balancer_host>", 
    port=10000, 
    username="<user>",
    password = pwd,               
    auth = 'LDAP', 
    database = 'default')

cursor_database = conn.cursor()
cursor_table = conn.cursor()

cursor_database.execute("show databases")
all_databases = cursor_database.fetchall()
print(all_databases)

# for database in cursor_database.fetchall():
#     cursor_table.execute(f"use {database[0]}")
#     cursor_table.execute(f"show tables")

    # for table in cursor_table.fetchall():
    #     cursor_table.execute(f"show create table {database[0]}.{table[0]}")

    #     print("#######################################")
    #     for schema in cursor_table.fetchall():
    #         print(schema[0])
            
    #     print(f"MSCK REPAIR TABLE {database[0]}.{table[0]};")