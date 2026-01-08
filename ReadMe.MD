#OUTPUT PARSERS: - 

1) Some LLms are not able to give structured output so we will be doing that using the output parsers.

2) Output Parsers in LangChain help convert raw LLM responses into structured formats like
JSON, CSV, Pydantic models, and more. They ensure consistency, validation, and ease of use in
applications.

3) Types of Output Parsers :-

            1) StrOutputParser: - most simple output parser --> llm response ko lega aur string m convert krke dedega . 
            
            a) This strOutput parser -> Does that it takes the llm response and convert that into the plain text .  we all know that we are given meta  data along with the responses and for the ans we usually do result.content so that we can get the result content only not the meta data . 
           
            b) Why do we prefer strOutputParser insted of reseult. content  : - Let suppose we want to talk to out llm for twice . Firstly out llm give us the detailed report and then i want to send my report to llm again and gove me 5 lines summary . we use chains for this to be done . 

            2) JSONOutputParser :- disadv is that we cant have a schema of my marzi .  

            3) StructuredOutputParser:- data validation is not present  here . schema to mil jata h lekin data ka type nhi hum decide kr skte h -->  ###outdated . 

            4) PydanticOutputParser:- 