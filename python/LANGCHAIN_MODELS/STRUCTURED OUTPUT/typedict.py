from langchain_google_genai import ChatGoogleGenerativeAI
from typing import TypedDict, Annotated
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")

class review(TypedDict):
    summary:str
    pros : list[str] 
    cons : list[str]
    key_theme : list[str]
    sentiments : str

structured_model = model.with_structured_output(review)


result = structured_model.invoke("I recently purchased these wireless headphones, and honestly, I am disappointed with the overall experience. The headphones have a stylish design, comfortable ear cushions, and decent sound quality when they work properly. However, the battery life is terrible and barely lasts four hours despite the advertised 20 hours. The Bluetooth connection frequently disconnects, and the microphone quality is poor during calls. The noise cancellation is almost useless in crowded environments. Additionally, the build quality feels cheap, and the customer support team was unhelpful when I contacted them about these issues. Considering the high price, I expected much better performance. Although the headphones have a few positive features, the disadvantages significantly outweigh the benefits. I would not recommend this product to anyone and regret spending my money on it.")

print(result)