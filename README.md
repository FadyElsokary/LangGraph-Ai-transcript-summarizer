# 🤖 AI Meeting Assistant
> Transform your meeting transcript notes into clear summaries 
> and action items automatically using AI!
---
## 💡 What Does It Do?
You give it **raw meeting notes** and it gives you back:
- 📝 A **clean summary** of the meeting
- ✅ A list of **action items** to follow up on
---
## 🧠 How It Works
Built using **LangGraph** and **LangChain** with a local LLM (**phi3:mini**) running on **Ollama**.
The assistant runs a smart workflow:

START

↓

🧠 Agent Node → checks what needs to be done

↓

📝 Summarize Node → reads notes and writes a summary

↓

✅ Action Items Node → extracts all action items

↓

END → returns results to user

---
## The **Agent Node** uses a **Conditional Edge** to decide:
- Is the summary done? → go to Summarize Node
- Are action items done? → go to Action Items Node  
- Is everything done? → go to END
---
## 🛠️ Tech Stack
| Technology | Purpose |
|------------|---------|
| **LangGraph** | Workflow and graph management |
| **LangChain** | LLM interaction and prompt templates |
| **Ollama** | Run LLM locally |
| **phi3:mini** | The LLM model used |
| **Python** | Programming language |
---
---
## 👤 Author
**Fady Elsokary**  
Built as part of an AI Engineering project
---
## 📌 Notes
- This project runs **100% locally** using Ollama
- No API keys needed!
- Make sure Ollama is running before starting the assistant
