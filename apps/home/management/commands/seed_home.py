from django.core.management.base import BaseCommand

from apps.home.models import (
    CompanyAdvantage,
    AboutCompanyCard,
    FAQ,
)


class Command(BaseCommand):
    help = "Заполнение данных Home"

    def handle(self, *args, **kwargs):

        advantages = [
            {
                "badge": "1 причина",
                "title": "Прозрачный расчёт стоимости",
                "description": "Вы заранее знаете все расходы: стоимость автомобиля, доставку, таможенное оформление и комиссию.",
            },
            {
                "badge": "2 причина",
                "title": "Проверка перед покупкой",
                "description": "Тщательно проверяем историю автомобиля, пробег, техническое состояние и юридическую чистоту.",
            },
            {
                "badge": "3 причина",
                "title": "Покупка напрямую",
                "description": "Работаем с проверенными аукционами и поставщиками без посредников.",
            },
            {
                "badge": "4 причина",
                "title": "Доставка под ключ",
                "description": "Организуем логистику, оформление документов и доставку автомобиля до Кыргызстана.",
            },
        ]

        for item in advantages:
            CompanyAdvantage.objects.get_or_create(
                title=item["title"],
                defaults=item
            )

        cards = [
            {
                "title": "Работаем напрямую с аукционами Кореи",
                "description": "Подбираем автомобили напрямую с проверенных аукционов и дилеров без посредников.",
            },
            {
                "title": "Проверяем техническое состояние и юр. чистоту",
                "description": "Перед покупкой проверяем историю автомобиля, пробег и документы.",
            },
            {
                "title": "Прозрачный расчёт без скрытых платежей",
                "description": "Показываем стоимость автомобиля, доставку и оформление заранее.",
            },
        ]

        for item in cards:
            AboutCompanyCard.objects.get_or_create(
                title=item["title"],
                defaults=item
            )

        faqs = [
            {
                "question": "Сколько стоят ваши услуги?",
                "answer": "Стоимость зависит от автомобиля и набора услуг."
            },
            {
                "question": "Вы работаете только в Бишкеке?",
                "answer": "Нет, работаем по всему Кыргызстану."
            },
            {
                "question": "Вы можете просто оценить автомобиль?",
                "answer": "Да, можем помочь с оценкой автомобиля."
            },
            {
                "question": "Вы помогаете с документами?",
                "answer": "Да, сопровождаем процесс оформления полностью."
            },
            {
                "question": "Можно ли начать без обязательств?",
                "answer": "Да, первичная консультация бесплатна."
            },
        ]

        for item in faqs:
            FAQ.objects.get_or_create(
                question=item["question"],
                defaults=item
            )

        self.stdout.write(
            self.style.SUCCESS("Home данные успешно добавлены")
        )