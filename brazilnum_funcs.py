"""مولّد تلقائياً — مكتبة brazilnum لـ APL.

مكتبة brazilnum للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية brazilnum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BRAZILNUM_FUNCS = {
    "برازيلنوم_بيس_بيس_تشيك_ديجيت": "brazilnum.pis.pis_check_digit",
    "برازيلنوم_بيس_بيس_تشيك_ديجيتس": "brazilnum.pis.pis_check_digits",
    "برازيلنوم_بيس_حشو_بيس": "brazilnum.pis.pad_pis",
    "برازيلنوم_بيس_عشوائي_بيس": "brazilnum.pis.random_pis",
    "برازيلنوم_بيس_فاليدات_بيس": "brazilnum.pis.validate_pis",
    "برازيلنوم_بيس_فورمات_بيس": "brazilnum.pis.format_pis",
    "برازيلنوم_سي_حشو_سي": "brazilnum.cei.pad_cei",
    "برازيلنوم_سي_سي_تشيك_ديجيت": "brazilnum.cei.cei_check_digit",
    "برازيلنوم_سي_عشوائي_سي": "brazilnum.cei.random_cei",
    "برازيلنوم_سي_فاليدات_سي": "brazilnum.cei.validate_cei",
    "برازيلنوم_سي_فورمات_سي": "brazilnum.cei.format_cei",
    "برازيلنوم_سيب_CEP": "brazilnum.cep.CEP",
    "برازيلنوم_سيب_بارس_سيب": "brazilnum.cep.parse_cep",
    "برازيلنوم_سيب_فورمات_سيب": "brazilnum.cep.format_cep",
    "برازيلنوم_كبف_حشو_كبف": "brazilnum.cpf.pad_cpf",
    "برازيلنوم_كبف_عشوائي_كبف": "brazilnum.cpf.random_cpf",
    "برازيلنوم_كبف_فاليدات_كبف": "brazilnum.cpf.validate_cpf",
    "برازيلنوم_كبف_فورمات_كبف": "brazilnum.cpf.format_cpf",
    "برازيلنوم_كبف_كبف_تشيك_ديجيتس": "brazilnum.cpf.cpf_check_digits",
    "برازيلنوم_كنبج_CNPJ": "brazilnum.cnpj.CNPJ",
    "برازيلنوم_كنبج_بارس_كنبج": "brazilnum.cnpj.parse_cnpj",
    "برازيلنوم_كنبج_حشو_كنبج": "brazilnum.cnpj.pad_cnpj",
    "برازيلنوم_كنبج_عشوائي_كنبج": "brazilnum.cnpj.random_cnpj",
    "برازيلنوم_كنبج_فاليدات_كنبج": "brazilnum.cnpj.validate_cnpj",
    "برازيلنوم_كنبج_فورمات_كنبج": "brazilnum.cnpj.format_cnpj",
    "برازيلنوم_كنبج_كنبج_تشيك_ديجيتس": "brazilnum.cnpj.cnpj_check_digits",
    "برازيلنوم_كنبج_كنبج_فروم_فيرم_يد": "brazilnum.cnpj.cnpj_from_firm_id",
    "برازيلنوم_موني_فاليدات_موني": "brazilnum.muni.validate_muni",
    "برازيلنوم_موني_موني_تشيك_ديجيت": "brazilnum.muni.muni_check_digit",
    "برازيلنوم_وتيل_حشو_الفانوميريك_يد": "brazilnum.util.pad_alphanumeric_id",
    "برازيلنوم_وتيل_حشو_يد": "brazilnum.util.pad_id",
    "برازيلنوم_وتيل_كلين_الفانوميريك_يد": "brazilnum.util.clean_alphanumeric_id",
    "برازيلنوم_وتيل_كلين_يد": "brazilnum.util.clean_id",
    "برازيلنوم_وتيل_هل_ميسينج": "brazilnum.util.is_missing",
}

BRAZILNUM_CONSTS = {
}

IMPORT_MODULES = ['brazilnum', 'brazilnum.cei', 'brazilnum.cep', 'brazilnum.cnpj', 'brazilnum.cpf', 'brazilnum.muni', 'brazilnum.pis', 'brazilnum.util']
IMPORT_CHECK = r"(?<![\w.])(?:brazilnum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BRAZILNUM_HELP = [
    "# brazilnum - مكتبة brazilnum للغة APL",
]

_BRAZILNUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _brazilnum_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BRAZILNUM_CONSTS:
        return BRAZILNUM_CONSTS[word]
    if word in BRAZILNUM_FUNCS:
        return BRAZILNUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BRAZILNUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BRAZILNUM_TOKEN.sub(_brazilnum_replace, text)
