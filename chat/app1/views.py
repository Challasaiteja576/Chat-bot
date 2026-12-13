import os
from dotenv import load_dotenv
from django.shortcuts import render
from langchain_groq import ChatGroq

load_dotenv()

def user_chat(request):
    if request.method == "POST":
        q = request.POST.get("question")

        model1 = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0,
            api_key=os.getenv("GROQ_API_KEY")
        )

        ans = model1.invoke(q)
        return render(request, 'home.html', {'ans': ans.content})

    return render(request, 'home.html')