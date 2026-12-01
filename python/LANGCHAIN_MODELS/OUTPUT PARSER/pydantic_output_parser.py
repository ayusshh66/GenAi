from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-0.5B-Instruct",
    task="text-generation",
    device=-1,
    pipeline_kwargs={
        "max_new_tokens": 100,
        "do_sample": False,
        "return_full_text": False
    }
)

model = ChatHuggingFace(llm = llm)

class output(BaseModel):
    name: str = Field(description="name of the person")
    age : int = Field(gt=18, description="age of the person")
    place : str = Field(description="place where the person belongs to ")
    language : str = Field(description="language the person speaks")


parser = PydanticOutputParser(pydantic_object=output)

template = PromptTemplate(
    template = "generate a name, age, place and langauge of a random {country} person, only one person \n {format_instruction}",
    input_variables=["country"],
    partial_variables = {"format_instruction": parser.get_format_instructions()} # instruct to give only the parameter provided thru pydantic
)

prompt = template.invoke({"country":"Indian"})

result = model.invoke(prompt)

print(result.content)