"""Капча игрового сервера (вход в игровой сервис, данж) и её обход без клиента - как в OverBot.

Механика в игре: при входе в сервис сервер присылает метку captchaLevel, клиент рисует окошко с вопросом-числом
и кнопками-числами, игрок нажимает кнопку с нужным числом, после чего уходит CaptchaCommand{captchaLevel, success}.

Обход в OverBot: картинку никто не распознаёт. Шлётся CaptchaCommand с тем уровнем, который назвал сервер, и
success = true - "решено". Без клиента нажимать нечего, поэтому единственный путь - заявить успех.

Уровень (как FarmGame.solveCaptcha в клиенте): max(уровень от сервера, 2 если вариантов больше пяти, иначе 1).
В клиенте это же используется как запасной путь, когда кнопка с нужным числом не нашлась:
"captcha button 'N' not found among M -> command".

Если сервер не поверил, вход в сервис отклоняется (EnterServiceReply.result != SUCCESS) - вызывающий код
пропускает сервис или повторяет заход, см. farm-цикл.
"""
EASY = 1     # до пяти кнопок-вариантов
NORMAL = 2   # больше пяти кнопок
SUCCESS = 0          # EnterServiceResult: вход принят
DELAYED_SUCCESS = 4  # тоже принят, только с задержкой

CAPTCHA_FIELDS = ("captchaLevel", "captcha_level")


def level(server_level=None, choices=None):
    """Уровень капчи: как FarmGame - не ниже 1, а при большом числе вариантов не ниже 2."""
    try:
        n = int(server_level or 0)
    except (TypeError, ValueError):
        n = 0
    return max(n, NORMAL if (choices or 0) > 5 else EASY)


def build(captcha_level, choices=None, success=True):
    """Пакет решения капчи. seqId проставит Connection.send."""
    return {"_t": "CaptchaCommand", "captchaLevel": level(captcha_level, choices), "success": bool(success)}


def requested(msg):
    """Пришла ли от сервера капча: поле captchaLevel в ответе/уведомлении сервиса."""
    if not isinstance(msg, dict):
        return False
    for field in CAPTCHA_FIELDS:
        if msg.get(field) is not None:
            return True
    return False


def _result_id(result):
    """Номер EnterServiceResult: разбор даёт вид "EnterServiceResult#0"."""
    if isinstance(result, int):
        return result
    try:
        return int(str(result).rsplit("#", 1)[-1])
    except (TypeError, ValueError):
        return None


def failed_entry(msg):
    """Сервер отклонил вход в сервис (result_id != 0): капча не засчитана или сервис недоступен."""
    if not isinstance(msg, dict) or msg.get("_t") != "EnterServiceReply":
        return False
    rid = _result_id(msg.get("result"))
    return rid is not None and rid not in (SUCCESS, DELAYED_SUCCESS)
