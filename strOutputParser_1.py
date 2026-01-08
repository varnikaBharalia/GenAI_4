# Ques: -  Let suppose we want to talk to out llm for twice . Firstly out llm give us the detailed report and then i want to send my report to llm again and gove me 5 lines summary . 


from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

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

# Step 1: Generate report
# We can write invoke and format as well
prompt_1 = template_1.invoke({"topic": "black holes in space"})
result_1 = model.invoke(prompt_1)

# Step 2: Generate summary from report
prompt_2 = template_2.invoke({"text": result_1.content})
result_2 = model.invoke(prompt_2)

# Output
print("\n===== Detailed Report =====\n")
print(result_1.content)

print("\n===== 5-Line Summary =====\n")
print(result_2.content)

# git -> withpit stroutput 