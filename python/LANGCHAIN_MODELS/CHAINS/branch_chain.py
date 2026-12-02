from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

class sentiment_output(BaseModel):
    sentiment : Literal["positive","negative"] = Field(description="sentiment of review positive or negetive")

parser_pydantic= PydanticOutputParser(pydantic_object=sentiment_output)

model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")

parser = StrOutputParser()

prompt1 = PromptTemplate(
    template = "analyze the review and give sentiment as positive or negetive \n {review} \n {format_instruction}",
    input_variables = ["review"],
    partial_variables = {"format_instruction":parser_pydantic.get_format_instructions()}
)

classifier_chain = prompt1 | model | parser_pydantic

prompt2 = PromptTemplate(
    template="write a appropriate response to the positive feedback \n{sentiment}",
    input_variables=["sentiment"]
)

prompt3 = PromptTemplate(
    template="write a appropriate response to the negative feedback \n{sentiment}",
    input_variables=["sentiment"]
)

branch_chain = RunnableBranch(
    (lambda x:x.sentiment == "positive", prompt2 | model | parser),
    (lambda x : x.sentiment == "negative", prompt3 | model | parser),
    RunnableLambda(lambda x : "could not find sentiment")

)

chain = classifier_chain | branch_chain

result = chain.invoke({"review" : "it was a great product"})

print(result)