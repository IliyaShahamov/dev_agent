from django.shortcuts import render
from django.http import JsonResponse
from core.agent_manager import AgentManager

agent_manager = AgentManager()  # Uses mock or OpenAI logic when available

def index(request):
    return render(request, 'generator/index.html')

def generate_code(request):
    if request.method == "POST":
        prompt = request.POST.get("prompt", "").strip()
        if not prompt:
            return JsonResponse({"error": "Prompt is required"}, status=422)
        try:
            spec = agent_manager.generate(prompt)
            return JsonResponse({"spec": spec})
        except Exception as e:
            return JsonResponse({"spec": {"error": str(e)}})
    return JsonResponse({"error": "Invalid request"}, status=400)
