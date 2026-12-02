from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model1 = ChatGoogleGenerativeAI("gemini-3.1-flash-lite")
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
model2 = ChatHuggingFace(llm=llm)

prompt1 = PromptTemplate(
    template="generate a note about following text \n {text}",
    input_variables=["text"]
)

prompt2 = PromptTemplate(
    template="generate 5 question answer quiz about following note \n {text}",
    input_variables=["text"]
)

prompt3 = PromptTemplate(
    template = "merge note and quiz into single document \n notes-> {notes} and quiz -> {quiz}",
    input_variables=["notes","quiz"]
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    "notes" : prompt1 | model1 | parser,
    "quiz" : prompt2 | model2 | parser
})



