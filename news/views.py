from django.shortcuts import render

def home_view(request):
    # render 的意思就是「渲染/擺盤」
    # 它會把 request(請求) 跟 home.html(模板) 結合，然後回傳給瀏覽器
    return render(request, 'home.html')

