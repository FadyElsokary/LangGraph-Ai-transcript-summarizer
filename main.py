from src.graph import app
# Hardcoded transcript
transcript = """
Meeting Transcript - AI Cake Making Project
Date: November 2024
Participants: Sarah (PM), John (Dev), Lisa (Chef)
Sarah: Okay everyone, lets get started. 
Today we are discussing how to build an AI agent 
that helps people make cakes.
John: So basically we need to build an agent that 
takes a cake recipe as input and guides the user 
step by step through the baking process.
Lisa: From a chef perspective, the most important 
thing is the order of steps. The AI needs to know 
that you cant put the cake in the oven before 
mixing the ingredients.
Sarah: Good point Lisa. John can you make sure 
the agent understands the order of operations?
John: Yes I will make sure the agent has a 
step by step planner tool. I will have it 
done by next Friday.
Lisa: Also we need the AI to know about 
ingredient substitutions. For example if someone 
doesnt have butter, the agent should suggest 
olive oil or coconut oil instead.
Sarah: Great idea! Lisa can you prepare a list 
of all possible ingredient substitutions by 
Wednesday?
John: I also think we need a timer tool in the 
agent so it can tell the user when to check 
the cake in the oven.
Sarah: Yes! And we need to test it with at least 
5 different cake recipes before launch.
John: I can set up the testing framework by 
next Monday.
Sarah: Perfect. So to summarize our next steps, 
we need the agent built, substitutions list ready, 
and testing done before the end of the month.
Lisa: Agreed! I am also going to look into 
integrating a nutrition calculator so the AI 
can tell users the calories per slice.
Sarah: Love that idea Lisa! Lets add that to 
the roadmap. Okay I think we covered everything, 
lets meet again next week to check progress.
John: Sounds good!
Lisa: See you all then!
"""

def main():
    # 1. get notes from user
   # notes = input("Enter your meeting notes: ")
    
    # 2. set initial state
    initial_state = {
        "notes"        : transcript,
        "summary"      : "",
        "action_items" : [],
        "messages"     : []
    }
    
    # 3. run the graph
    result = app.invoke(initial_state)
    
    # 4. print results
    print("\n=== SUMMARY ===")
    print(result["summary"])
    print("\n=== ACTION ITEMS ===")
    print(result["action_items"])
    
if __name__ == "__main__":
    main()