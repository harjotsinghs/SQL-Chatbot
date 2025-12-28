## db.py
## Database utilities for Chat with SQL Database

from langchain_community.tools import QuerySQLDatabaseTool
from langchain_community.tools import InfoSQLDatabaseTool
from pathlib import Path
import sqlite3
from sqlalchemy import create_engine
from langchain_community.utilities.sql_database import SQLDatabase
import config

def getDatabase():
    # if config.dbUri == config.LocalDb:
        db_path = (Path(__file__).resolve().parent / "student.db").absolute()
        print(db_path)
        creator = lambda: sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        engine = create_engine("sqlite:///", creator=creator)
        return SQLDatabase(engine)

    # if not (mysql_host and mysql_user and mysql_password and mysql_db):
    #     st.error("Please provide all MySQL details")
    #     st.stop()

    # engine = create_engine(
    #     f"mysql+mysqlconnector://{mysql_user}:{mysql_password}@{mysql_host}/{mysql_db}"
    # )
    # return SQLDatabase(engine)

def getTableSchema() -> str:
    db = getDatabase()
    tables = db.get_usable_table_names()
    sqlSchemaTool = InfoSQLDatabaseTool(db=db)
    return sqlSchemaTool.run(", ".join(tables))

def getSqlQueryResponse(sqlQuery: str):
    db = getDatabase()
    getSqlQueryTool = QuerySQLDatabaseTool(db=db)
    result = getSqlQueryTool.run(sqlQuery)
    print("SQL Query Result:", result)

    return result

def main():
    # sql_query = "SELECT name FROM STUDENT WHERE Marks > 85;"
    # getSqlQueryResponse(sql_query)
    table_name = "STUDENT"
    getTableSchema(table_name)



if __name__ == "__main__":
     main()