## llm.py
## LLM utilities for Chat with SQL Database

import prompt
import db
import config
from langchain_groq import ChatGroq
import re

FORBIDDEN_KEYWORDS = [
    "insert", "update", "delete", "drop", "truncate",
    "alter", "create", "replace", "merge", "call",
    "grant", "revoke", "commit", "rollback"
]

def cleanSql(sql: str) -> str:
    sql = re.sub(r"```sql", "", sql, flags=re.IGNORECASE)
    sql = re.sub(r"```", "", sql)
    return sql.strip()

def  isSafeSelect(sql: str) -> bool:
    if not sql:
        return False
    
    sqlClean = sql.strip().lower()

    # Must start with SELECT or WITH
    if not (sqlClean.startswith("select") or sqlClean.startswith("with")):
        return False
    
    #Block multiple statements
    if ";" in sqlClean[:-1]:
        return False
    
     # Block forbidden keywords
    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", sqlClean):
            return False
        
    return True

def prepareSql(sql: str) -> str:
    sql = cleanSql(sql)
    if not isSafeSelect(sql):
        raise ValueError("Unsafe SQL query detected. Only SELECT queries are allowed.")
    
    return sql


def getLLM():
    return ChatGroq(
        groq_api_key=config.apiKey,
        model_name=config.modelName,
        temperature=config.temperature
    )

def getSqlQueryFromLLM(question: str) -> str:
    llm = getLLM()
    schema = db.getTableSchema()
    sqlPrompt = prompt.getSqlPrompt(schema=schema, question=question)
    rawSql = llm.invoke(sqlPrompt).content
    sql = prepareSql(rawSql)
    print("sql", sql)
    return sql

def getResultFromLLM(question: str) -> str:
    llm = getLLM()
    sql = getSqlQueryFromLLM(question)
    result = db.getSqlQueryResponse(sqlQuery=sql)
    # result = sql_query_tool.run(sql)
    print("result", result)

    final_prompt = prompt.getFinalPrompt(question=question, sqlQuery=sql, sqlResult=result)
    answer = llm.invoke(final_prompt).content
    print("answer", answer)
    return answer
