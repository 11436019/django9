from django.contrib import admin
from django.urls import path,include
from news.views import home_view # 引入你剛寫的服務生

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'), # 當網址是空白（首頁）時，叫 home_view 出來
    path('accounts/', include('django.contrib.auth.urls')),

]
