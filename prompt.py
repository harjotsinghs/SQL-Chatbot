## prompt.py
## User prompts for Chat with SQL Database

def getSqlPrompt(schema: str, question: str) -> str:
    return f"""
            You are an expert SQL assistant.

            Database schema:
            {schema}

            User question:
            {question}

            Rules:
            - Generate ONLY ONE valid SQL query
            - Use SELECT statements only (no INSERT, UPDATE, DELETE, DROP, etc.)
            - Do NOT modify data
            - Do NOT use markdown or code blocks
            - Do NOT include explanations or comments

            Return ONLY the SQL query.
            """.strip()


def getFinalPrompt(question: str, sqlQuery: str, sqlResult: str) -> str:
    return f"""
            You are a helpful assistant explaining database query results.

            User question:
            {question}

            Query result:
            {sqlResult}

            Instructions:
            - Explain the result in clear, simple language
            - Do NOT include the SQL query
            - Do NOT mention database internals
            - Be concise and accurate
            """.strip()
