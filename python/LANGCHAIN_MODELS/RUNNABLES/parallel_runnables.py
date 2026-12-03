from langchain_core.runnables import RunnableParallel, RunnableSequence
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv  import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = StrOutputParser()

prompt1 = PromptTemplate(
    template = "make a tweet of 20 characters about \n {topic}",
    input_variables = ["topic"]
)

prompt2 = PromptTemplate(
    template = "make a linked in post of 20 character about \n {topic}, dont give any options",
    input_variables=["topic"]
)

parallel_chain = RunnableParallel({
    "twitter" : RunnableSequence(prompt1 | model | parser),
    "linkedin" : RunnableSequence(prompt2 | model | parser)
})

result = parallel_chain.invoke({"topic" : "i became an ai engineer at amazon"})

print(result["twitter"])

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print(result["linkedin"])