from django.db import models
from django.db.models import Max


class CompanyAdvantage(models.Model):
    badge = models.CharField(
        max_length=100,
        verbose_name="Бейдж",
        help_text="Например: 1 причина"
    )
    title = models.CharField(
        max_length=255,
        verbose_name="Заголовок"
    )
    description = models.TextField(
        verbose_name="Описание"
    )

    class Meta:
        verbose_name = "Преимущество компании"
        verbose_name_plural = "Преимущества компании"

    def __str__(self):
        return self.title
    

class AboutCompanyCard(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Заголовок"
    )
    description = models.TextField(
        verbose_name="Описание"
    )
    image = models.ImageField(
        upload_to="about_company/",
        verbose_name="Изображение"
    )

    class Meta:
        verbose_name = "Карточка о компании"
        verbose_name_plural = "Карточки о компании"


    def __str__(self):
        return self.title
    

class FAQ(models.Model):
    question = models.CharField(
        max_length=255,
        verbose_name="Вопрос"
    )
    answer = models.TextField(
        verbose_name="Ответ"
    )
    class Meta:
        verbose_name = "Частый вопрос"
        verbose_name_plural = "Частые вопросы"

    def __str__(self):
        return self.question