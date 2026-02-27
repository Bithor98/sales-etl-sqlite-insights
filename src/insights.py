from __future__ import annotations
import sqlite3
import pandas as pd
from pathlib import Path

def run_queries_to_markdown(
    db_path: str,
    queries_path: str,
    out_md: str = "reports/insights.md"
) -> str:

    Path(out_md).parent.mkdir(parents=True, exist_ok=True)

    # Leer SQL y limpiar comentarios
    with open(queries_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    cleaned_sql = []
    for line in lines:
        line = line.strip()
        if not line.startswith("--") and line != "":
            cleaned_sql.append(line)

    sql_text = " ".join(cleaned_sql)

    statements = [s.strip() for s in sql_text.split(";") if s.strip()]

    lines_out = []
    lines_out.append("# Sales ETL — Insights Report\n")
    lines_out.append("> Generated automatically from SQLite queries.\n")

    with sqlite3.connect(db_path) as con:
        for i, stmt in enumerate(statements, start=1):
            lines_out.append(f"## Query {i}\n")
            lines_out.append("```sql\n" + stmt + ";\n```\n")

            df = pd.read_sql_query(stmt, con)
            lines_out.append(df.to_markdown(index=False) + "\n")

    Path(out_md).write_text("\n".join(lines_out), encoding="utf-8")
    return out_md