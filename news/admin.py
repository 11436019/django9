from django.contrib import admin
from .models import Post # 從目前的目錄(.)引入剛寫好的 Post 模型

admin.site.register(Post) # 將 Post 註冊進管理後台'
# Register your models here.
