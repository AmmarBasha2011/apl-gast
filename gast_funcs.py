"""مولّد تلقائياً — مكتبة gast لـ APL.

مكتبة gast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GAST_FUNCS = {
    "جاست_است_3_G_است_إلى_است_3": "gast.ast3.GAstToAst3",
    "جاست_است_3_G_است_إلى_است_3_فيسيت_ارجومينتس": "gast.ast3.GAstToAst3.visit_arguments",
    "جاست_است_3_G_است_إلى_است_3_فيسيت_اسم": "gast.ast3.GAstToAst3.visit_Name",
    "جاست_است_3_G_است_إلى_است_3_فيسيت_اسيجن": "gast.ast3.GAstToAst3.visit_Assign",
    "جاست_است_3_G_است_إلى_است_3_فيسيت_اسينك_فونكتيون_ديف": "gast.ast3.GAstToAst3.visit_AsyncFunctionDef",
    "جاست_است_3_G_است_إلى_است_3_فيسيت_فونكتيون_ديف": "gast.ast3.GAstToAst3.visit_FunctionDef",
    "جاست_است_3_G_است_إلى_است_3_فيسيت_كلاس_ديف": "gast.ast3.GAstToAst3.visit_ClassDef",
    "جاست_است_3_G_است_إلى_است_3_فيسيت_يكسيبت_هاندلير": "gast.ast3.GAstToAst3.visit_ExceptHandler",
    "جاست_است_3_است_3_إلى_G_است": "gast.ast3.Ast3ToGAst",
    "جاست_است_3_است_3_إلى_G_است_فيسيت_ارج": "gast.ast3.Ast3ToGAst.visit_arg",
    "جاست_است_3_است_3_إلى_G_است_فيسيت_اسم": "gast.ast3.Ast3ToGAst.visit_Name",
    "جاست_است_3_است_3_إلى_G_است_فيسيت_اسينك_فونكتيون_ديف": "gast.ast3.Ast3ToGAst.visit_AsyncFunctionDef",
    "جاست_است_3_است_3_إلى_G_است_فيسيت_فونكتيون_ديف": "gast.ast3.Ast3ToGAst.visit_FunctionDef",
    "جاست_است_3_است_3_إلى_G_است_فيسيت_كلاس_ديف": "gast.ast3.Ast3ToGAst.visit_ClassDef",
    "جاست_است_3_است_3_إلى_G_است_فيسيت_يكسيبت_هاندلير": "gast.ast3.Ast3ToGAst.visit_ExceptHandler",
    "جاست_است_3_است_إلى_جاست": "gast.ast3.ast_to_gast",
    "جاست_است_3_جاست_إلى_است": "gast.ast3.gast_to_ast",
    "جاست_جاست_L_شيفت": "gast.gast.LShift",
    "جاست_جاست_R_شيفت": "gast.gast.RShift",
    "جاست_جاست_U_أضف": "gast.gast.UAdd",
    "جاست_جاست_U_سوب": "gast.gast.USub",
    "جاست_جاست_أضف": "gast.gast.Add",
    "جاست_جاست_اتريبوت": "gast.gast.Attribute",
    "جاست_جاست_احذف": "gast.gast.Delete",
    "جاست_جاست_ارجومينتس": "gast.gast.arguments",
    "جاست_جاست_استدعاء": "gast.gast.Call",
    "جاست_جاست_اسم": "gast.gast.Name",
    "جاست_جاست_اسيجن": "gast.gast.Assign",
    "جاست_جاست_اسيرت": "gast.gast.Assert",
    "جاست_جاست_اسينك_فور": "gast.gast.AsyncFor",
    "جاست_جاست_اسينك_فونكتيون_ديف": "gast.gast.AsyncFunctionDef",
    "جاست_جاست_اسينك_ويث": "gast.gast.AsyncWith",
    "جاست_جاست_الياس": "gast.gast.alias",
    "جاست_جاست_ان_اسيجن": "gast.gast.AnnAssign",
    "جاست_جاست_اند": "gast.gast.And",
    "جاست_جاست_انسخ_لوكاتيون": "gast.gast.copy_location",
    "جاست_جاست_اوج_اسيجن": "gast.gast.AugAssign",
    "جاست_جاست_اوج_حمّل": "gast.gast.AugLoad",
    "جاست_جاست_اوج_ستور": "gast.gast.AugStore",
    "جاست_جاست_اويت": "gast.gast.Await",
    "جاست_جاست_بارام": "gast.gast.Param",
    "جاست_جاست_بارام_سبيك": "gast.gast.ParamSpec",
    "جاست_جاست_بارس": "gast.gast.parse",
    "جاست_جاست_باس": "gast.gast.Pass",
    "جاست_جاست_بريك": "gast.gast.Break",
    "جاست_جاست_برينت": "gast.gast.Print",
    "جاست_جاست_بو": "gast.gast.Pow",
    "جاست_جاست_بيت_اند": "gast.gast.BitAnd",
    "جاست_جاست_بيت_كسور": "gast.gast.BitXor",
    "جاست_جاست_بيت_ور": "gast.gast.BitOr",
    "جاست_جاست_بين_وب": "gast.gast.BinOp",
    "جاست_جاست_تري": "gast.gast.Try",
    "جاست_جاست_تري_ستار": "gast.gast.TryStar",
    "جاست_جاست_تيمبلات_نص": "gast.gast.TemplateStr",
    "جاست_جاست_جت": "gast.gast.Gt",
    "جاست_جاست_جت_E": "gast.gast.GtE",
    "جاست_جاست_جلب_دوكسترينج": "gast.gast.get_docstring",
    "جاست_جاست_جلوبال": "gast.gast.Global",
    "جاست_جاست_جوينيد_نص": "gast.gast.JoinedStr",
    "جاست_جاست_جينيراتور_يكسب": "gast.gast.GeneratorExp",
    "جاست_جاست_حمّل": "gast.gast.Load",
    "جاست_جاست_ديف": "gast.gast.Div",
    "جاست_جاست_ديل": "gast.gast.Del",
    "جاست_جاست_ريبر": "gast.gast.Repr",
    "جاست_جاست_ريتورن": "gast.gast.Return",
    "جاست_جاست_ريس": "gast.gast.Raise",
    "جاست_جاست_ستاريد": "gast.gast.Starred",
    "جاست_جاست_ستور": "gast.gast.Store",
    "جاست_جاست_سوب": "gast.gast.Sub",
    "جاست_جاست_سوبسكريبت": "gast.gast.Subscript",
    "جاست_جاست_سويت": "gast.gast.Suite",
    "جاست_جاست_شريحة": "gast.gast.Slice",
    "جاست_جاست_صف": "gast.gast.Tuple",
    "جاست_جاست_ضبط": "gast.gast.Set",
    "جاست_جاست_ضبط_كومب": "gast.gast.SetComp",
    "جاست_جاست_طابق": "gast.gast.Match",
    "جاست_جاست_طابق_اس": "gast.gast.MatchAs",
    "جاست_جاست_طابق_تسلسل": "gast.gast.MatchSequence",
    "جاست_جاست_طابق_ستار": "gast.gast.MatchStar",
    "جاست_جاست_طابق_سينجليتون": "gast.gast.MatchSingleton",
    "جاست_جاست_طابق_قيمة": "gast.gast.MatchValue",
    "جاست_جاست_طابق_كاس": "gast.gast.match_case",
    "جاست_جاست_طابق_كلاس": "gast.gast.MatchClass",
    "جاست_جاست_طابق_مابينج": "gast.gast.MatchMapping",
    "جاست_جاست_طابق_ور": "gast.gast.MatchOr",
    "جاست_جاست_فرّغ": "gast.gast.dump",
    "جاست_جاست_فلور_ديف": "gast.gast.FloorDiv",
    "جاست_جاست_فور": "gast.gast.For",
    "جاست_جاست_فورماتيد_قيمة": "gast.gast.FormattedValue",
    "جاست_جاست_فونكتيون_ديف": "gast.gast.FunctionDef",
    "جاست_جاست_فونكتيون_نوع": "gast.gast.FunctionType",
    "جاست_جاست_فيكس_ميسينج_لوكاتيونس": "gast.gast.fix_missing_locations",
    "جاست_جاست_قائمة": "gast.gast.List",
    "جاست_جاست_قائمة_كومب": "gast.gast.ListComp",
    "جاست_جاست_قاموس": "gast.gast.Dict",
    "جاست_جاست_قاموس_كومب": "gast.gast.DictComp",
    "جاست_جاست_كلاس_ديف": "gast.gast.ClassDef",
    "جاست_جاست_كومبار": "gast.gast.Compare",
    "جاست_جاست_كومبريهينسيون": "gast.gast.comprehension",
    "جاست_جاست_كونتينوي": "gast.gast.Continue",
    "جاست_جاست_كونستانت": "gast.gast.Constant",
    "جاست_جاست_كيورد": "gast.gast.keyword",
    "جاست_جاست_لامبدا": "gast.gast.Lambda",
    "جاست_جاست_لت": "gast.gast.Lt",
    "جاست_جاست_لت_E": "gast.gast.LtE",
    "جاست_جاست_ليتيرال_يفال": "gast.gast.literal_eval",
    "جاست_جاست_مات_مولت": "gast.gast.MatMult",
    "جاست_جاست_منطقي_وب": "gast.gast.BoolOp",
    "جاست_جاست_مود": "gast.gast.Mod",
    "جاست_جاست_مودول": "gast.gast.Module",
    "جاست_جاست_مولت": "gast.gast.Mult",
    "جاست_جاست_ناميد_يكسبر": "gast.gast.NamedExpr",
    "جاست_جاست_نوت": "gast.gast.Not",
    "جاست_جاست_نوت_يق": "gast.gast.NotEq",
    "جاست_جاست_نوت_ين": "gast.gast.NotIn",
    "جاست_جاست_نوع_الياس": "gast.gast.TypeAlias",
    "جاست_جاست_نوع_بارام": "gast.gast.type_param",
    "جاست_جاست_نوع_فار": "gast.gast.TypeVar",
    "جاست_جاست_نوع_فار_صف": "gast.gast.TypeVarTuple",
    "جاست_جاست_نوع_يجنور": "gast.gast.type_ignore",
    "جاست_جاست_نونلوكال": "gast.gast.Nonlocal",
    "جاست_جاست_هل": "gast.gast.Is",
    "جاست_جاست_هل_نوت": "gast.gast.IsNot",
    "جاست_جاست_ور": "gast.gast.Or",
    "جاست_جاست_وناري_وب": "gast.gast.UnaryOp",
    "جاست_جاست_ونبارس": "gast.gast.unparse",
    "جاست_جاست_وهيل": "gast.gast.While",
    "جاست_جاست_ويث": "gast.gast.With",
    "جاست_جاست_ويثيتيم": "gast.gast.withitem",
    "جاست_جاست_يف": "gast.gast.If",
    "جاست_جاست_يف_يكسب": "gast.gast.IfExp",
    "جاست_جاست_يق": "gast.gast.Eq",
    "جاست_جاست_يكسبر": "gast.gast.Expr",
    "جاست_جاست_يكسبريسيون": "gast.gast.Expression",
    "جاست_جاست_يكسيبت_هاندلير": "gast.gast.ExceptHandler",
    "جاست_جاست_يكسيك": "gast.gast.Exec",
    "جاست_جاست_يلد": "gast.gast.Yield",
    "جاست_جاست_يلد_فروم": "gast.gast.YieldFrom",
    "جاست_جاست_يمبورت": "gast.gast.Import",
    "جاست_جاست_يمبورت_فروم": "gast.gast.ImportFrom",
    "جاست_جاست_ين": "gast.gast.In",
    "جاست_جاست_ينتيراكتيف": "gast.gast.Interactive",
    "جاست_جاست_ينتيربولاتيون": "gast.gast.Interpolation",
    "جاست_جاست_ينفيرت": "gast.gast.Invert",
    "جاست_جاست_ينكريمينت_لينينو": "gast.gast.increment_lineno",
    "جاست_ونبارسير_نولكونتيكست": "gast.unparser.nullcontext",
    "جاست_ونبارسير_ونبارس": "gast.unparser.unparse",
}

GAST_CONSTS = {
}

IMPORT_MODULES = ['gast', 'gast.ast3', 'gast.gast', 'gast.unparser']
IMPORT_CHECK = r"(?<![\w.])(?:gast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GAST_HELP = [
    "# gast - مكتبة gast للغة APL",
]

_GAST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gast_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GAST_CONSTS:
        return GAST_CONSTS[word]
    if word in GAST_FUNCS:
        return GAST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GAST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GAST_TOKEN.sub(_gast_replace, text)
