from django.db import models
from django.conf import settings # 引入設定以取得你的 CustomUser

class Post(models.Model):
    title = models.CharField(max_length=200) # 限長度的文字
    body = models.TextField()               # 不限長度的文字
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,          # 連結到你的自定義使用者
        on_delete=models.CASCADE,          # 如果使用者刪除，他的新聞也一起刪除
    )

    def __str__(self):
        return self.title # 讓管理後台顯示標題而不是 Post object (1)
