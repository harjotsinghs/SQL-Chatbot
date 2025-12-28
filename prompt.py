## prompt.py
## User prompts for Chat with SQL Database

from langchain_core.prompts import ChatPromptTemplate


def getSqlPrompt(schema: str, question: str) -> str:
    sqlPrompt = f"""
        Database schema:
        {schema}

        Question:
        {question}

        Write ONLY the SQL query.
    """
    return sqlPrompt

def getFinalPrompt(question: str, sqlQuery: str, sqlResult: str) -> str:
    final_prompt = f"""
        Question: {question}
        SQL Query: {sqlQuery}
        Result: {sqlResult}
        Explain the answer clearly.
    """
    return final_prompt