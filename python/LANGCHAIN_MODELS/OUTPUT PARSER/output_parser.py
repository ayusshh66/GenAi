from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from pydantic import BaseModel, Field

class output(BaseModel):
    summary : str = Field(description="a brief summary about the review")
    pros : list[str] = Field(description="pros in review")
    cons: list[str] = Field(description="cons in review")
    sentiments : str = Field(description="sentiment of review either negetive, positive or neutral")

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

model = ChatHuggingFace(llm=llm)
struct_ouput= model.with_structured_output(output)



result = struct_ouput.invoke("Hi, who are you?")

print(result)
