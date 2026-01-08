# Chains are used in the strOutputParser -  what we do is that we convert alg alg steps into a pipeline 

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Groq Chat Model
model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.5
)

# Prompt 1: Detailed report
template_1 = PromptTemplate(
    template="Write a detailed report on {topic}.",
    input_variables=["topic"]
)

# Prompt 2: 5-line summary
template_2 = PromptTemplate(
    template=(
        "Generate exactly 5 concise lines summarizing the text below:\n\n{text}"
    ),
    input_variables=["text"]
)

# Parsers creation 
parser = StrOutputParser()

# Creating a chian 
chain = template_1 | model | parser | template_2 | model | parser

cresult = chain.invoke({"topic": "black holes in space"})
print(cresult)