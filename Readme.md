
# Next Candidate
> ### Help's You Prepare with your Next Candidate Hire

<a href="https://next-candidate-hire.vercel.app/">
<img width="1000"  alt="download (3) (1)" src="https://github.com/user-attachments/assets/e31735e1-49c6-4858-bab8-9b7829249439" />
</a>


##### **Langchain Version(Single prompt):** https://next-candidate.vercel.app/
##### **Langgraph Version (Currently in Use):** https://next-candidate-hire.vercel.app/  <-- In Use
##### **FastAPI Version:** https://next-candidate-fastapi-langraph.vercel.app/docs

## The Problem
Recruiters often get assigned unfamiliar or niche job roles right before screening calls. Job descriptions are usually packed with jargon, making it hard to quickly tell what the person actually does, which companies to source from, or how to pitch the role on a call.

## The Solution
**Next Candidate** turns a simple job role input into a quick, plain-language hiring brief:
- **Simple breakdown:** Explains the role with an easy analogy so anyone can grasp it fast.
- **Where to look:** Suggests target companies and matching designations.
- **Search help:** Gives ready-to-use Naukri search queries.
- **Call prep:** Writes a short 60-second candidate pitch.

## How It Works
1. Enter a job role (or pick a sample).
2. The app analyzes the role and structures the brief.
3. Review the summary, sourcing ideas, and outreach pitch before calling candidates.

### K-Script (LangGraph Version)
```mermaid
sequenceDiagram
    actor User
    participant UI as templates/index.html
    participant App as app.py
    participant Routes as routes.py
    participant Agent as agent.py (LangGraph)
    participant Prompts as prompts.py
    participant LLM as Gemini API

    Note over App,Routes: Startup (happens once)
    App->>Routes: register_routes(app)

    Note over User,UI: Request starts
    User->>UI: Enters job role & clicks Generate
    UI->>Routes: POST /api/analyze-role { "role": "..." }
    Routes->>Routes: Validate role is not empty
    Routes->>Agent: analyze_job_role(role)

    Note over Agent,LLM: Step 1: Sequential Node
    Agent->>Prompts: layman_messages(role)
    Prompts-->>Agent: [SystemMessage, HumanMessage]
    Agent->>LLM: invoke(layman_messages)
    LLM-->>Agent: AIMessage (layman explanation)
    Agent->>Agent: _extract_text(resp.content) -> saves to RoleState

    Note over Agent,LLM: Step 2: Parallel Fan-Out Nodes
    par target_companies_node
        Agent->>Prompts: target_messages(role, layman_summary)
        Prompts-->>Agent: messages + TargetList schema
        Agent->>LLM: structured_invoke()
        LLM-->>Agent: TargetList
    and naukri_search_node
        Agent->>Prompts: naukri_messages(role, layman_summary)
        Prompts-->>Agent: messages + NaukriQueries schema
        Agent->>LLM: structured_invoke()
        LLM-->>Agent: NaukriQueries
    and pitch_node
        Agent->>Prompts: pitch_messages(role, layman_summary)
        Prompts-->>Agent: messages
        Agent->>LLM: invoke()
        LLM-->>Agent: AIMessage -> _extract_text()
    end

    Agent-->>Routes: Returns final RoleState dict
    Routes-->>UI: HTTP 200 JSON response
    UI->>User: Renders Role Summary, Pitch, Targets & Naukri Queries
```
#### Simplified form (Langchain version)
```mermaid
sequenceDiagram
    actor Recruiter
    participant UI as index.html<br/>(extends base.html)
    participant Routes as routes.py<br/>(registered by app.py)
    participant Agent as agent.py
    participant Prompts as prompts.py
    participant Gemini as Google Gemini API

    Recruiter->>UI: Enters job role & clicks "Generate"
    UI->>UI: Hide hero, show loading spinner
    UI->>Routes: POST /api/analyze-role { "role": "..." }
    
    Routes->>Routes: Validate role is non-empty
    alt role is empty
        Routes-->>UI: 400 Bad Request { "error": "..." }
        UI-->>Recruiter: Show error message
    else role is valid
        Routes->>Agent: analyze_job_role(role)
        Agent->>Prompts: build_role_brief_messages(role)
        Prompts-->>Agent: [SystemMessage, HumanMessage]
        Agent->>Agent: get_role_brief_agent() (@lru_cache + RoleBrief schema)
        Agent->>Gemini: agent.invoke(messages)
        Gemini-->>Agent: Structured RoleBrief object
        Agent-->>Routes: RoleBrief
        Routes-->>UI: 200 OK { role, layman_summary, target_companies, naukri_query, pitch }
        UI->>UI: Hide spinner, populate result cards
        UI-->>Recruiter: Display formatted role briefing
    end

```


### Code Flow
```mermaid
flowchart TD
    %% Styling
    classDef ui fill:#1e1b4b,stroke:#6366f1,stroke-width:1.5px,color:#f4f4f5
    classDef flask fill:#0f172a,stroke:#38bdf8,stroke-width:1.5px,color:#f4f4f5
    classDef ai fill:#052e16,stroke:#34d399,stroke-width:1.5px,color:#f4f4f5
    classDef ext fill:#27272a,stroke:#a1a1aa,stroke-width:1px,color:#f4f4f5

    subgraph Frontend ["Frontend (templates/)"]
        BASE["base.html<br/>Header, Footer, Tailwind, Lucide"]:::ui
        INDEX["index.html<br/>Role input form & JS fetch()"]:::ui
        BASE -->|extends| INDEX
    end

    subgraph Server ["Flask Server"]
        APP["app.py<br/>Creates Flask app"]:::flask
        ROUTES["routes.py<br/>register_routes(app)"]:::flask
        GET_IDX["GET /<br/>render_template('index.html')"]:::flask
        POST_API["POST /api/analyze-role<br/>Validate JSON role"]:::flask

        APP -->|"register_routes(app)"| ROUTES
        ROUTES --> GET_IDX
        ROUTES --> POST_API
    end

    subgraph LangChain ["AI Layer"]
        AGENT["agent.py<br/>analyze_job_role(role)"]:::ai
        CACHE["get_role_brief_agent()<br/>@lru_cache + ChatGoogleGenerativeAI"]:::ai
        PROMPTS["prompts.py<br/>RoleBrief (Pydantic) +<br/>build_role_brief_messages(role)"]:::ai
        ENV[".env<br/>GEMINI_MODEL & API Key"]:::ext
        GEMINI["Google Gemini API<br/>(Structured Output)"]:::ext

        AGENT --> CACHE
        AGENT --> PROMPTS
        ENV -.->|load_dotenv| CACHE
        CACHE -->|"agent.invoke(messages)"| GEMINI
    end

    %% Request / Response Flow
    GET_IDX -->|"Serves HTML"| INDEX
    INDEX -->|"POST /api/analyze-role<br/>{ role }"| POST_API
    POST_API -->|"analyze_job_role(role)"| AGENT
    GEMINI -->|"Returns RoleBrief"| AGENT
    AGENT -->|"brief.model_dump()"| POST_API
    POST_API -->|"JSON response"| INDEX
```






## Run Locally
```bash
pip install -r requirements.txt
# Add GOOGLE_API_KEY (or GEMINI_API_KEY) to .env
python app.py
```

## Authors
- **Developed By:** Priyam Jain
- **Co-Author:** [Priyal Jain](https://github.com/jpriyal3105-hash)


