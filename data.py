class Urls:
    BASE_URLS = "https://qa-scooter.education-services.ru/"


class Questions:
    HOW_MUCH_QUESTION = "Сколько это стоит? И как оплатить?"
    A_FEW_SCOOTER_QUESTION = "Хочу сразу несколько самокатов! Так можно?"
    RENT_TIME_QUESTION = "Как рассчитывается время аренды?"
    SCOOTER_RIGHT_NOW_QUESTION = "Можно ли заказать самокат прямо на сегодня?"
    EXTEND_RENT_OR_RETURN_QUESTION = "Можно ли продлить заказ или вернуть самокат раньше?"
    CHARGE_QUESTION = "Вы привозите зарядку вместе с самокатом?"
    CANCEL_QUESTION = "Можно ли отменить заказ?"
    MKAD_QUESTION = "Я жизу за МКАДом, привезёте?"
    questions_texts = [
        HOW_MUCH_QUESTION,
        A_FEW_SCOOTER_QUESTION,
        RENT_TIME_QUESTION,
        SCOOTER_RIGHT_NOW_QUESTION,
        EXTEND_RENT_OR_RETURN_QUESTION,
        CHARGE_QUESTION,
        CANCEL_QUESTION,
        MKAD_QUESTION,
    ]

class Answers:
    HOW_MUCH_ANSWER = "Сутки — 400 рублей. Оплата курьеру — наличными или картой."
    A_FEW_SCOOTER_ANSWER = "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."
    RENT_TIME_ANSWER = "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."
    SCOOTER_RIGHT_NOW_ANSWER = ("Только начиная с завтрашнего дня. Но скоро станем расторопнее.")
    EXTEND_RENT_OR_RETURN_ANSWER = "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."
    CHARGE_ANSWER = "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."
    CANCEL_ANSWER = "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."
    MKAD_ANSWER = "Да, обязательно. Всем самокатов! И Москве, и Московской области."
    answers_texts = [
        HOW_MUCH_ANSWER,
        A_FEW_SCOOTER_ANSWER,
        RENT_TIME_ANSWER,
        SCOOTER_RIGHT_NOW_ANSWER,
        EXTEND_RENT_OR_RETURN_ANSWER,
        CHARGE_ANSWER,
        CANCEL_ANSWER,
        MKAD_ANSWER,
    ]
