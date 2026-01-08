
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain.output_parsers import StructuredOutputParser, ResponseSchema


load_dotenv()

# Groq Chat Model
model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.5
)

# Creation of schema 
schema = [
    ResponseSchema(name = 'fact_1',description='a interesting fact 1 about the topic'),
    ResponseSchema(name = 'fact_2',description='a interesting fact 2 about the topic'),
    ResponseSchema(name = 'fact_3',description='a interesting fact 3 about the topic'),
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template = "Give 3 facts about the {topic}\n. {format_instructions}",
    input_variables = ['topic'],
    partial_variables= {'format_instructions': parser.get_format_instructions()}
)


chain = template |model | parser
result = chain.invoke({'topic':'space exploration'})
print(result)

# prompt = template.invoke({'topic':'space exploration'})
# result = model.invoke(prompt)
# final_result = parser.parse(result.content)
# print(final_result)