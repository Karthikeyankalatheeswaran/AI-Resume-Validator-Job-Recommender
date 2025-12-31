import requests
import re
from django.conf import settings
from django.shortcuts import render
from openai import OpenAI


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.OPENAI_API_KEY,
)


def generate_with_meta(text):
    try:
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {settings.GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "llama-3.3-70b-versatile",  # Meta
            "temperature": 0.7,
            "max_tokens": 100,
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "You are a professional resume assistant.\n\n"
                        "Rewrite the following text for the 'About Me' section of a resume. "
                        "Only return a single polished version that is 3–4 concise and professional lines about the candidate.\n\n"
                        "Do NOT include explanations, headings, multiple versions, or career objectives. "
                        "Just rewrite the paragraph professionally and naturally.\n\n"
                        "Please rewrite the following for use in the 'About Me' section of a professional resume. "
                        "Avoid reasoning or providing multiple options. Just respond with the text:\n\n"
                        f"{text}")
                }
            ]
        }

        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"Groq Error: {str(e)}"



def generate_with_google(text):
    try:
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {settings.GROQ_API_KEY_2}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "gemma2-9b-it",  # Google
            "temperature": 0.8,
            "max_tokens": 100,
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "You are a professional resume assistant.\n\n"
                        "Rewrite the following text for the 'About Me' section of a resume. "
                        "Only return a single polished version that is 3–4 concise and professional lines about the candidate.\n\n"
                        "Do NOT include explanations, headings, multiple versions, or career objectives. "
                        "Just rewrite the paragraph professionally and naturally.\n\n"
                        "Please rewrite the following for use in the 'About Me' section of a professional resume. "
                        "Return only a single polished version in 3–4 concise lines. "
                        "Avoid reasoning or providing multiple options. Just respond with the text:\n\n"
                        f"{text}")
                }
            ]
        }

        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"Groq Error: {str(e)}"



def generate_with_deepseek(text):
    try:
        completion = client.chat.completions.create(
            model="openai/gpt-4o-mini",  #OPENAI
            messages=[
                {
                    "role": "user",
                    "content": (
                        "You are a professional resume assistant.\n\n"
                        "Rewrite the following text for the 'About Me' section of a resume. "
                        "Only return a single polished version that is 3–4 concise and professional lines about the candidate.\n\n"
                        "Do NOT include explanations, headings, multiple versions, or career objectives. "
                        "Just rewrite the paragraph professionally and naturally.\n\n"
                        "Rewrite the following in a professional tone for the 'About Me' section of a resume. "
                        "Keep it concise, clear, and limited to 3–4 lines. "
                        "Do not explain or provide options. Just respond with the rewritten result:\n\n"
                        f"{text}"
                    )
                }
            ],
            max_tokens=150,
            temperature=0.6
        )

        return completion.choices[0].message.content.strip()

    except Exception as e:
        return f"OpenRouter Error: {str(e)}"




def about_view(request):
    if request.method == "POST":
        input_text = request.POST.get("about_me")

        # Call each API
        groq_output = generate_with_meta(input_text)
        google_output = generate_with_google(input_text)
        deepseek_output = generate_with_deepseek(input_text)

        return render(request, "aboutme/result.html", {
            "original": input_text,
            "groq_output": groq_output,
            "google_output": google_output,
            "deepseek_output": deepseek_output
        })

    return render(request, "aboutme/index.html")