To build the ai tool for the recruiter to be able to get the interview prep data for the next hiring, it include data such as brief simple understanding, other similar roles, ques to ask candidate etc




Suggested development roadmap
1. Version 1: Single prompt, one LLM call. Establish a baseline and test it against the AXA stakeholder's expected output.
2. Version 2: Break the prompt into multiple specialized prompts. Introduce structured JSON outputs.
3. Version 3: Implement LangGraph to orchestrate the stages, maintain shared state and add conditional execution.
4. Version 4: Add web research, RAG and evaluation.
5. Version 5: Add agentic capabilities for dynamic research and recruiter interaction.

![alt text](images\langraph.png)