"""Словарь для открытого детектора YOLO-World / YOLOE: что именно искать на картинке.

YOLO-World/YOLOE не ограничен 80 классами COCO: он ищет всё, что вы назвали словами.
Названия нужны по-английски (модель понимает их через CLIP), русский перевод — для интерфейса.
Не добавляйте синонимы («bag» и «handbag» одновременно): модель будет путаться между ними.
Чем точнее и «зрительнее» слово, тем лучше результат.

Важно: этот список — весь «мир» open-vocab модели. Если объекта здесь нет, он не будет найден.
Для конкретного набора картинок лучше сузить словарь через переменную окружения VOCAB.
"""
from typing import Dict, List, Tuple

DEFAULT_VOCAB: List[Tuple[str, str]] = [
    # одежда, обувь и аксессуары
    ("hat", "Шляпа"), ("top hat", "Цилиндр"), ("straw hat", "Соломенная шляпа"),
    ("cap", "Кепка"), ("party hat", "Праздничный колпак"), ("jester hat", "Шутовской колпак"),
    ("handbag", "Сумка"), ("shoulder bag", "Сумка через плечо"), ("tote bag", "Сумка-тоут"),
    ("wicker bag", "Плетёная сумка"), ("shopping bag", "Пакет с покупками"),
    ("briefcase", "Портфель"), ("suitcase", "Чемодан"), ("backpack", "Рюкзак"),
    ("umbrella", "Зонт"), ("glasses", "Очки"), ("sunglasses", "Солнечные очки"),
    ("goggles", "Защитные очки / лыжная маска"), ("shoe", "Обувь"), ("boots", "Ботинки"),
    ("hiking boots", "Туристические ботинки"), ("tie", "Галстук"), ("bra", "Бюстгальтер"),
    ("swimming flippers", "Ласты"), ("diving mask", "Маска для дайвинга"),
    ("boxing gloves", "Боксёрские перчатки"),

    # книги, бумага, канцелярия
    ("book", "Книга"), ("old book", "Старая книга"), ("stack of books", "Стопка книг"),
    ("notebook", "Блокнот"), ("folder", "Папка"), ("paper", "Бумага"),
    ("old paper", "Старая бумага / пергамент"), ("stack of papers", "Стопка бумаг"),
    ("envelope", "Конверт"), ("newspaper", "Газета"), ("pen", "Ручка"), ("pencil", "Карандаш"),
    ("picture frame", "Рамка"), ("empty picture frame", "Пустая рамка"),
    ("paint palette", "Палитра"), ("rolled paper", "Свёрнутая бумага / чертёж"),
    ("cardboard tube", "Картонная труба"), ("magazine holder", "Журнальный / документальный органайзер"),
    ("desk organizer", "Настольный органайзер"), ("pen holder", "Стаканчик для ручек"),

    # ёмкости и упаковка
    ("bottle", "Бутылка"), ("glass bottle", "Стеклянная бутылка"), ("plastic bottle", "Пластиковая бутылка"),
    ("jar", "Банка"), ("tin can", "Консервная банка"), ("cardboard box", "Картонная коробка"),
    ("open cardboard box", "Открытая картонная коробка"), ("gift box", "Подарочная коробка"),
    ("barrel", "Бочка"), ("sack", "Мешок"), ("bucket", "Ведро"), ("basket", "Корзина"),
    ("spray can", "Баллончик"), ("package", "Свёрток"), ("parcel", "Посылка"),
    ("chest", "Сундук"), ("treasure chest", "Сундук с сокровищами"),
    ("tube", "Тюбик"), ("paper bag", "Бумажный пакет"), ("tape roll", "Рулон ленты"),

    # посуда и кухня
    ("cup", "Чашка"), ("mug", "Кружка"), ("bowl", "Миска"), ("wooden bowl", "Деревянная миска"),
    ("plate", "Тарелка"), ("jug", "Кувшин"), ("pitcher", "Кувшин / молочник"),
    ("teapot", "Чайник для заварки"), ("kettle", "Чайник"), ("vase", "Ваза"),
    ("wine glass", "Бокал"), ("fork", "Вилка"), ("knife", "Нож"), ("kitchen knife", "Кухонный нож"),
    ("spoon", "Ложка"), ("pan", "Сковорода"), ("pot", "Кастрюля"),
    ("cutting board", "Разделочная доска"), ("microwave", "Микроволновка"),

    # бытовая техника, электроника, инструменты
    ("telephone", "Телефон"), ("rotary phone", "Дисковый телефон"),
    ("mobile phone", "Мобильный телефон"), ("laptop", "Ноутбук"), ("speaker", "Колонка"),
    ("flashlight", "Фонарик"), ("battery", "Батарейка"), ("clock", "Часы"),
    ("alarm clock", "Будильник"), ("wall clock", "Настенные часы"), ("watch", "Наручные часы"),
    ("lamp", "Лампа"), ("light bulb", "Лампочка"), ("camera", "Фотоаппарат"),
    ("headphones", "Наушники"), ("keyboard", "Клавиатура"), ("computer mouse", "Мышь"),
    ("webcam", "Веб-камера"), ("tv", "Телевизор"), ("remote control", "Пульт"),
    ("VR headset", "VR-шлем"), ("tape recorder", "Катушечный магнитофон"),
    ("harmonica", "Губная гармошка"), ("electric drill", "Электродрель"),
    ("computer fan", "Компьютерный кулер"), ("electric fan", "Вентилятор"),
    ("clothes iron", "Утюг"), ("fire extinguisher", "Огнетушитель"),
    ("jumper cables", "Провода для прикуривания"), ("hammer", "Молоток"),
    ("nails", "Гвозди"), ("metal hook", "Металлический крюк"), ("toolbox", "Ящик с инструментами"),
    ("hard hat", "Строительная каска"), ("scales", "Весы"), ("compass", "Компас"),

    # мебель и интерьер
    ("chair", "Стул"), ("office chair", "Офисное кресло"), ("table", "Стол"),
    ("sofa", "Диван"), ("bed", "Кровать"), ("shelf", "Полка"),
    ("hanger", "Вешалка"), ("mirror", "Зеркало"),

    # музыка, игры, игрушки, праздник
    ("accordion", "Аккордеон"), ("guitar", "Гитара"), ("saxophone", "Саксофон"),
    ("microphone", "Микрофон"), ("hookah", "Кальян"), ("toy", "Игрушка"),
    ("teddy bear", "Плюшевый мишка"), ("balloon dog", "Фигурка из шариков"),
    ("ball", "Мяч"), ("beach ball", "Пляжный мяч"), ("volleyball", "Волейбольный мяч"),
    ("table tennis paddle", "Ракетка для настольного тенниса"), ("shuttlecock", "Волан"),
    ("stacking toy", "Пирамидка"), ("scissors", "Ножницы"), ("key", "Ключ"),
    ("keychain", "Брелок"), ("candle", "Свеча"), ("ribbon bow", "Бант"),
    ("party streamer", "Серпантин / лента"), ("confetti", "Конфетти"),
    ("archery target", "Мишень"), ("incense stick", "Благовоние"),
    ("heart pillow", "Подушка-сердце"), ("piggy bank", "Копилка"),
    ("dumbbell", "Гантель"), ("sponge", "Губка"), ("towel", "Полотенце"),
    ("crystal", "Кристалл / минерал"), ("pine cone", "Шишка"),
    ("folding fan", "Складной веер"), ("hourglass", "Песочные часы"),
    ("matches", "Спички"), ("matchbox", "Коробок спичек"), ("pincushion", "Игольница"),
    ("CD", "CD-диск"), ("banknotes", "Пачка банкнот"),
    ("pills", "Таблетки"), ("pill bottle", "Баночка для таблеток"), ("blister pack", "Блистер с таблетками"),
    ("stack of stones", "Стопка камней"), ("flat stones", "Плоские камни"),

    # растения
    ("flower", "Цветок"), ("flower bouquet", "Букет цветов"),
    ("lotus flower", "Цветок лотоса"), ("sunflower", "Подсолнух"),
    ("lavender", "Лаванда"), ("lily of the valley", "Ландыш"),
    ("potted plant", "Комнатное растение"),

    # фрукты
    ("apple", "Яблоко"), ("banana", "Банан"), ("orange", "Апельсин"), ("lemon", "Лимон"),
    ("pear", "Груша"), ("peach", "Персик"), ("grape", "Виноград"), ("strawberry", "Клубника"),
    ("watermelon", "Арбуз"), ("pineapple", "Ананас"), ("kiwi", "Киви"), ("cherry", "Вишня"),
    ("plum", "Слива"), ("apricot", "Абрикос"), ("raspberry", "Малина"), ("blueberry", "Черника"),

    # овощи
    ("cabbage", "Капуста"), ("carrot", "Морковь"), ("onion", "Лук"), ("tomato", "Помидор"),
    ("cucumber", "Огурец"), ("bell pepper", "Болгарский перец"), ("broccoli", "Брокколи"),
    ("potato", "Картофель"), ("eggplant", "Баклажан"), ("zucchini", "Кабачок"),
    ("pumpkin", "Тыква"), ("garlic", "Чеснок"), ("corn", "Кукуруза"), ("lettuce", "Салат"),
    ("beet", "Свёкла"), ("radish", "Редис"), ("green peas", "Зелёный горошек"),
    ("mushroom", "Гриб"), ("cauliflower", "Цветная капуста"),

    # выпечка и готовая еда
    ("bread", "Хлеб"), ("cake", "Торт"), ("pizza", "Пицца"),

    # транспорт и уличное
    ("car", "Автомобиль"), ("bicycle", "Велосипед"), ("motorcycle", "Мотоцикл"),
    ("bus", "Автобус"), ("truck", "Грузовик"), ("traffic light", "Светофор"), ("bench", "Скамейка"),

    # люди и животные
    ("person", "Человек"), ("dog", "Собака"), ("cat", "Кошка"), ("bird", "Птица"),
    ("horse", "Лошадь"), ("cow", "Корова"), ("sheep", "Овца"),
]


def parse_vocab(text: str) -> List[Tuple[str, str]]:
    items: List[Tuple[str, str]] = []
    for part in text.split(","):
        part = part.strip()
        if not part:
            continue
        en, _, ru = part.partition(":")
        en, ru = en.strip(), ru.strip()
        items.append((en, ru or en.capitalize()))
    return items or list(DEFAULT_VOCAB)


def ru_map(vocab: List[Tuple[str, str]]) -> Dict[str, str]:
    return {en: ru for en, ru in vocab}