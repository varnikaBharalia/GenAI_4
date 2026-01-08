from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

# Load environment variables (GROQ_API_KEY)
load_dotenv()

# --------------------------------------------------
# Groq Chat Model
# --------------------------------------------------
model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.5
)

# --------------------------------------------------
# Pydantic Output Schema
# --------------------------------------------------
class Person(BaseModel):
    name: str = Field(..., description="The name of the person")
    age: int = Field(ge=18, description="The age of the person (18 or above)")
    city: str = Field(..., description="The city where the person lives")

# --------------------------------------------------
# Output Parser
# --------------------------------------------------
parser = PydanticOutputParser(pydantic_object=Person)

# --------------------------------------------------
# Prompt Template
# --------------------------------------------------
template = PromptTemplate(
    template=(
        "Give me the name, age, and city of a fictional person from {place}.\n"
        "{format_instructions}"
    ),
    input_variables=["place"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

# --------------------------------------------------
# LCEL Chain
# --------------------------------------------------
chain = template | model | parser

# --------------------------------------------------
# Invoke Chain
# --------------------------------------------------
result = chain.invoke({"place": "India"})
print(result)
print(type(result))
