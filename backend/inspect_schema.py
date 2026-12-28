from sqlalchemy import inspect
from database import engine

inspector = inspect(engine)

with open("schema_report.txt", "w", encoding="utf-8") as file:

    tables = inspector.get_table_names()

    for table in tables:
        file.write(f"\n{'=' * 60}\n")
        file.write(f"TABLE: {table}\n")
        file.write(f"{'=' * 60}\n")

        for column in inspector.get_columns(table):
            file.write(
                f"{column['name']} | {column['type']} | "
                f"Nullable: {column['nullable']} | "
                f"Default: {column['default']}\n"
            )

        file.write(f"Foreign Keys: {inspector.get_foreign_keys(table)}\n")
        file.write(f"Unique Constraints: {inspector.get_unique_constraints(table)}\n")

print(f"Schema report generated for {len(tables)} tables.")