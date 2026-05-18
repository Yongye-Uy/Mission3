import json
import redis
import requests
from django.conf import settings
from django.shortcuts import render

# Homepage view – READ from Redis (Server 02), never touches PostgreSQL
def homepage(request):
    r = redis.Redis(host=settings.REDIS_HOST,
                     port=settings.REDIS_PORT,
                     password=settings.REDIS_PASSWORD,
                     db=0)
    cached_news = r.get('homepage_news')
    news_list = []
    if cached_news:
        news_list = json.loads(cached_news)
    return render(request, 'newspaper/homepage.html', {'news_list': news_list})

# Admin cache panel – sends HTTP POST to Central Service (Server 03)
def admin_cache_panel(request):
    if request.method == 'POST':
        action = request.POST.get('action')   # 'create' or 'expire'
        url = f"{settings.CENTRAL_SERVICE_URL}/{action}-cache"
        try:
            resp = requests.post(url)
            message = f"Cache {action} request sent. Response: {resp.text}"
        except Exception as e:
            message = f"Error contacting central service: {e}"
        return render(request, 'newspaper/cache_panel.html', {'message': message})
    # GET request – just show the panel
    return render(request, 'newspaper/cache_panel.html')