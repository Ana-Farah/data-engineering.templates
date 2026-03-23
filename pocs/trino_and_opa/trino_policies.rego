package trino
import future.keywords.in
import future.keywords.if
import future.keywords.contains

default allow := true

trace := input.action.resource.column

column_resource := input.action.resource.column

is_admin if {
  input.context.identity.user == "admin"
}

# column_masking := {"expression": "NULL"} if {
#   not is_admin
#   column_resource.catalogName == "sqlserver"
#   column_resource.schemaName == "dbo"
#   column_resource.tableName == "pii_fake_test"
#   column_resource.columnName == "telefone"
# }

column_to_mask := {
    {"catalog": "sqlserver", "schema": "dbo", "table": "pii_fake_test", "column": "email"},
    {"catalog": "sqlserver", "schema": "dbo", "table": "pii_fake_test", "column": "endereco"},
    {"catalog": "sqlserver", "schema": "dbo", "table": "pii_fake_test", "column": "nome"}
}

column_masking := {"expression": expression} if {
    not is_admin
    some column in column_to_mask
    column_resource.catalogName == column.catalog
    column_resource.schemaName == column.schema
    column_resource.tableName == column.table
    column_resource.columnName == column.column

    # Expressão de mascaramento que aplica para qualquer coluna dentro do conjunto definido
    expression := sprintf("cast('****' || substring(%s, -3) as %s)", [column_resource.columnName, column_resource.columnType])
}
