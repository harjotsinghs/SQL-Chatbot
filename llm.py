## llm.py
## LLM utilities for Chat with SQL Database

import prompt
import db
import config
from langchain_groq import ChatGroq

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
    print("sql-prompt", sqlPrompt)
    sql = llm.invoke(sqlPrompt).content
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
