"""مولّد تلقائياً — مكتبة einx لـ APL.

مكتبة einx للغة APL.

الأسماء مأخوذة من سطح الحزمة العام einx: كل اسم عام بيترجم لمسار Python كامل
وبيشير لكائن حقيقي في الحزمة، حتى لو كان معرّف في موديول داخلي.
"""

import re

EINX_FUNCS = {
    "اينكس_تينسور": "einx.Tensor",
    "اينكس_أضف": "einx.add",
    "اينكس_أضف_عند": "einx.add_at",
    "اينكس_كل": "einx.all",
    "اينكس_أي": "einx.any",
    "اينكس_ارانج": "einx.arange",
    "اينكس_ارجماكس": "einx.argmax",
    "اينكس_ارجمين": "einx.argmin",
    "اينكس_ارجسورت": "einx.argsort",
    "اينكس_تشيك": "einx.check",
    "اينكس_عدد_نونزيرو": "einx.count_nonzero",
    "اينكس_ديفيد": "einx.divide",
    "اينكس_دوت": "einx.dot",
    "اينكس_يليمينتويس": "einx.elementwise",
    "اينكس_يكوال": "einx.equal",
    "اينكس_فليب": "einx.flip",
    "اينكس_فلور_ديفيد": "einx.floor_divide",
    "اينكس_جلب_عند": "einx.get_at",
    "اينكس_جريتير": "einx.greater",
    "اينكس_جريتير_يكوال": "einx.greater_equal",
    "اينكس_يد": "einx.id",
    "اينكس_ليس": "einx.less",
    "اينكس_ليس_يكوال": "einx.less_equal",
    "اينكس_سجل_سوفتماكس": "einx.log_softmax",
    "اينكس_لوجاديكسب": "einx.logaddexp",
    "اينكس_لوجيكال_اند": "einx.logical_and",
    "اينكس_لوجيكال_ور": "einx.logical_or",
    "اينكس_لوجسوميكسب": "einx.logsumexp",
    "اينكس_مطابقات": "einx.matches",
    "اينكس_أقصى": "einx.max",
    "اينكس_ماكسيموم": "einx.maximum",
    "اينكس_متوسط": "einx.mean",
    "اينكس_أدنى": "einx.min",
    "اينكس_مينيموم": "einx.minimum",
    "اينكس_مولتيبلي": "einx.multiply",
    "اينكس_نوت_يكوال": "einx.not_equal",
    "اينكس_برود": "einx.prod",
    "اينكس_ريرانج": "einx.rearrange",
    "اينكس_ريدوك": "einx.reduce",
    "اينكس_رول": "einx.roll",
    "اينكس_ضبط_عند": "einx.set_at",
    "اينكس_سوفتماكس": "einx.softmax",
    "اينكس_سولف": "einx.solve",
    "اينكس_سولف_اكسيس": "einx.solve_axes",
    "اينكس_سولف_شابيس": "einx.solve_shapes",
    "اينكس_رتّب": "einx.sort",
    "اينكس_ستد": "einx.std",
    "اينكس_سوبتراكت": "einx.subtract",
    "اينكس_سوبتراكت_عند": "einx.subtract_at",
    "اينكس_مجموع": "einx.sum",
    "اينكس_صحيح_ديفيد": "einx.true_divide",
    "اينكس_فار": "einx.var",
    "اينكس_فماب": "einx.vmap",
    "اينكس_فماب_ويث_اكسيس": "einx.vmap_with_axis",
    "اينكس_وهير": "einx.where",
}

EINX_CONSTS = {
}

IMPORT_MODULES = ['einx']
IMPORT_CHECK = r"(?<![\w.])(?:einx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EINX_HELP = [
    "# einx - مكتبة einx للغة APL",
]

_EINX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _einx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EINX_CONSTS:
        return EINX_CONSTS[word]
    if word in EINX_FUNCS:
        return EINX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EINX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EINX_TOKEN.sub(_einx_replace, text)
