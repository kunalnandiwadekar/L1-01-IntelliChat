from langchain_groq import ChatGroq
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from config import (
    API_KEY,
    MODEL_NAME,
    TEMPERATURE,
    MAX_HISTORY
)


class Chatbot:

    def __init__(self):
        self.history = []

        self.llm = ChatGroq(
            api_key=API_KEY,
            model=MODEL_NAME,
            temperature=TEMPERATURE
        )

        self.system_prompt = """
        You are a helpful and professional AI assistant.

        Keep responses concise and clear.
        Answer in 2-4 sentences unless asked for details.
        Use conversation history when relevant.
        Do not invent facts or personal information.
        If unsure, clearly say so.
        Explain technical concepts in simple language.
        """

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{question}")
        ])

        self.chain = self.prompt | self.llm

    def chat(self, question):

        response = self.chain.invoke({
            "history": self.history,
            "question": question
        })

        self.history.append(("human", question))
        self.history.append(("ai", response.content))

        self.history = self.history[-MAX_HISTORY:]

        return response.content

    def clear_history(self):
        self.history.clear()