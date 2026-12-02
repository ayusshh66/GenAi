from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

class sentiment_output(BaseModel):
    sentiment : Literal["postitve","negetive"] = Field(description="sentiment of review positive or negetive")

parser_pydantic= PydanticOutputParser(pydantic_object=sentiment_output)

model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")

parser = StrOutputParser()

prompt1 = PromptTemplate(
    template = "analyze the review and give sentiment as positive or negetive \n {review} \n {format_instruction}",
    input_variables = ["review"],
    partial_variables = {"format_instruction":parser_pydantic.get_format_instructions()}
)

chain = prompt1 | model | parser_pydantic

result = chain.invoke({"review" : "it was a terrible product"})

print(result)