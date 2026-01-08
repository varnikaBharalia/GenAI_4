# When ever we use json output parser we need to add additional instruction during prompt creation . ans the instruction is told by the parser . get_instruction method . and we call partial variable during prompt creation because its failed during runtime. 
 

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

# Groq Chat Model
model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.5
)

parser = JsonOutputParser()

# Prompt 1: Detailed report
template_1 = PromptTemplate(
    template="Give me name , age and city of a fictional person \n . {format_instructions}",
    input_variables=[],
    partial_variables= {
        'format_instructions': parser.get_format_instructions()
    }
)

prompt = template_1.format()
# print(prompt)

result = model.invoke(prompt)
# print(result)

final_esult = parser.parse(result.content)
print(final_esult)
print(type(final_esult))
print(final_esult['name'])

# # We can do this using the chain as well  - json output parser
# chain = template_1 | model | parser
# cresult = chain.invoke({})
# print(cresult)


# DISADVANTAGE: - 
# 1) You can't decide the schema structure. it is done by the parser only
# 2) You have to add additional instruction during prompt creation using get_instruction method of the parser
# 3) You have to call partial variable during prompt creation because its failed during runtime.
