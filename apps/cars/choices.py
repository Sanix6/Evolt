CONDITION_NEW = "new"
CONDITION_USED = "used"

CONDITION_CHOICES = (
    (CONDITION_NEW, "Новый"),
    (CONDITION_USED, "С пробегом"),
)

BODY_SEDAN = "sedan"
BODY_SUV = "suv"
BODY_HATCHBACK = "hatchback"
BODY_COUPE = "coupe"

BODY_CHOICES = (
    (BODY_SEDAN, "Седан"),
    (BODY_SUV, "Кроссовер / Внедорожник"),
    (BODY_HATCHBACK, "Хэтчбек"),
    (BODY_COUPE, "Купе"),
)


REQUEST_SELECTION = "selection"
REQUEST_CAR = "car"

REQUEST_TYPE_CHOICES = (
    (REQUEST_SELECTION, "Подбор авто"),
    (REQUEST_CAR, "Заявка на конкретную машину"),
)

STATUS_NEW = "new"
STATUS_IN_PROGRESS = "in_progress"
STATUS_DONE = "done"

STATUS_CHOICES = (
    (STATUS_NEW, "Новая"),
    (STATUS_IN_PROGRESS, "В работе"),
    (STATUS_DONE, "Завершена"),
)
