from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableSequence
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = StrOutputParser()

prompt = PromptTemplate(
    template="generate a joke of 3 lines about {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="explain the {joke} in simple words",
    input_variables=["joke"]
)

joke_chain = RunnableSequence(prompt, model, parser)

parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "explanation": RunnableSequence(prompt2, model, parser)
})

chain = joke_chain | parallel_chain

result = chain.invoke({"topic": "sibling"})

print(result["joke"])