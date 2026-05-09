from django.shortcuts import render
from django.http import JsonResponse
from deep_translator import GoogleTranslator

LANGUAGES = {
    'en': 'English', 'hi': 'Hindi', 'te': 'Telugu', 'ta': 'Tamil',
    'fr': 'French', 'de': 'German', 'es': 'Spanish', 'it': 'Italian',
    'pt': 'Portuguese', 'ru': 'Russian', 'ja': 'Japanese', 'ko': 'Korean',
    'zh-CN': 'Chinese (Simplified)', 'ar': 'Arabic', 'bn': 'Bengali',
    'ur': 'Urdu', 'nl': 'Dutch', 'sv': 'Swedish', 'tr': 'Turkish', 'pl': 'Polish',
}


def index(request):
    return render(request, 'translator/index.html', {'languages': LANGUAGES})


def translate(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'}, status=405)
    text = request.POST.get('text', '').strip()
    target = request.POST.get('target', 'hi')
    if not text:
        return JsonResponse({'error': 'No text provided'}, status=400)
    try:
        result = GoogleTranslator(source='auto', target=target).translate(text)
        return JsonResponse({'translated': result, 'detected': 'Auto detected'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
