# مكتبة gast للغة APL

مكتبة gast للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gast`.

## التثبيت

```
عمار مكتبة تحميل gast
```

أو من داخل مشروعك:

```apl
استورد gast
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gast`، فلازم تكون متسطبة:

```
pip install gast
```

## الكلمات اللي بتضيفها

**147 عنصراً عربياً** (الدوال: 147، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جاست_است_3_G_است_إلى_است_3` | `gast.ast3.GAstToAst3` | دالة |
| `جاست_است_3_G_است_إلى_است_3_فيسيت_ارجومينتس` | `gast.ast3.GAstToAst3.visit_arguments` | دالة |
| `جاست_است_3_G_است_إلى_است_3_فيسيت_اسم` | `gast.ast3.GAstToAst3.visit_Name` | دالة |
| `جاست_است_3_G_است_إلى_است_3_فيسيت_اسيجن` | `gast.ast3.GAstToAst3.visit_Assign` | دالة |
| `جاست_است_3_G_است_إلى_است_3_فيسيت_اسينك_فونكتيون_ديف` | `gast.ast3.GAstToAst3.visit_AsyncFunctionDef` | دالة |
| `جاست_است_3_G_است_إلى_است_3_فيسيت_فونكتيون_ديف` | `gast.ast3.GAstToAst3.visit_FunctionDef` | دالة |
| `جاست_است_3_G_است_إلى_است_3_فيسيت_كلاس_ديف` | `gast.ast3.GAstToAst3.visit_ClassDef` | دالة |
| `جاست_است_3_G_است_إلى_است_3_فيسيت_يكسيبت_هاندلير` | `gast.ast3.GAstToAst3.visit_ExceptHandler` | دالة |
| `جاست_است_3_است_3_إلى_G_است` | `gast.ast3.Ast3ToGAst` | دالة |
| `جاست_است_3_است_3_إلى_G_است_فيسيت_ارج` | `gast.ast3.Ast3ToGAst.visit_arg` | دالة |
| `جاست_است_3_است_3_إلى_G_است_فيسيت_اسم` | `gast.ast3.Ast3ToGAst.visit_Name` | دالة |
| `جاست_است_3_است_3_إلى_G_است_فيسيت_اسينك_فونكتيون_ديف` | `gast.ast3.Ast3ToGAst.visit_AsyncFunctionDef` | دالة |
| `جاست_است_3_است_3_إلى_G_است_فيسيت_فونكتيون_ديف` | `gast.ast3.Ast3ToGAst.visit_FunctionDef` | دالة |
| `جاست_است_3_است_3_إلى_G_است_فيسيت_كلاس_ديف` | `gast.ast3.Ast3ToGAst.visit_ClassDef` | دالة |
| `جاست_است_3_است_3_إلى_G_است_فيسيت_يكسيبت_هاندلير` | `gast.ast3.Ast3ToGAst.visit_ExceptHandler` | دالة |
| `جاست_است_3_است_إلى_جاست` | `gast.ast3.ast_to_gast` | دالة |
| `جاست_است_3_جاست_إلى_است` | `gast.ast3.gast_to_ast` | دالة |
| `جاست_جاست_L_شيفت` | `gast.gast.LShift` | دالة |
| `جاست_جاست_R_شيفت` | `gast.gast.RShift` | دالة |
| `جاست_جاست_U_أضف` | `gast.gast.UAdd` | دالة |
| `جاست_جاست_U_سوب` | `gast.gast.USub` | دالة |
| `جاست_جاست_أضف` | `gast.gast.Add` | دالة |
| `جاست_جاست_اتريبوت` | `gast.gast.Attribute` | دالة |
| `جاست_جاست_احذف` | `gast.gast.Delete` | دالة |
| `جاست_جاست_ارجومينتس` | `gast.gast.arguments` | دالة |
| `جاست_جاست_استدعاء` | `gast.gast.Call` | دالة |
| `جاست_جاست_اسم` | `gast.gast.Name` | دالة |
| `جاست_جاست_اسيجن` | `gast.gast.Assign` | دالة |
| `جاست_جاست_اسيرت` | `gast.gast.Assert` | دالة |
| `جاست_جاست_اسينك_فور` | `gast.gast.AsyncFor` | دالة |
| `جاست_جاست_اسينك_فونكتيون_ديف` | `gast.gast.AsyncFunctionDef` | دالة |
| `جاست_جاست_اسينك_ويث` | `gast.gast.AsyncWith` | دالة |
| `جاست_جاست_الياس` | `gast.gast.alias` | دالة |
| `جاست_جاست_ان_اسيجن` | `gast.gast.AnnAssign` | دالة |
| `جاست_جاست_اند` | `gast.gast.And` | دالة |
| `جاست_جاست_انسخ_لوكاتيون` | `gast.gast.copy_location` | دالة |
| `جاست_جاست_اوج_اسيجن` | `gast.gast.AugAssign` | دالة |
| `جاست_جاست_اوج_حمّل` | `gast.gast.AugLoad` | دالة |
| `جاست_جاست_اوج_ستور` | `gast.gast.AugStore` | دالة |
| `جاست_جاست_اويت` | `gast.gast.Await` | دالة |
| `جاست_جاست_بارام` | `gast.gast.Param` | دالة |
| `جاست_جاست_بارام_سبيك` | `gast.gast.ParamSpec` | دالة |
| `جاست_جاست_بارس` | `gast.gast.parse` | دالة |
| `جاست_جاست_باس` | `gast.gast.Pass` | دالة |
| `جاست_جاست_بريك` | `gast.gast.Break` | دالة |
| `جاست_جاست_برينت` | `gast.gast.Print` | دالة |
| `جاست_جاست_بو` | `gast.gast.Pow` | دالة |
| `جاست_جاست_بيت_اند` | `gast.gast.BitAnd` | دالة |
| `جاست_جاست_بيت_كسور` | `gast.gast.BitXor` | دالة |
| `جاست_جاست_بيت_ور` | `gast.gast.BitOr` | دالة |
| `جاست_جاست_بين_وب` | `gast.gast.BinOp` | دالة |
| `جاست_جاست_تري` | `gast.gast.Try` | دالة |
| `جاست_جاست_تري_ستار` | `gast.gast.TryStar` | دالة |
| `جاست_جاست_تيمبلات_نص` | `gast.gast.TemplateStr` | دالة |
| `جاست_جاست_جت` | `gast.gast.Gt` | دالة |
| `جاست_جاست_جت_E` | `gast.gast.GtE` | دالة |
| `جاست_جاست_جلب_دوكسترينج` | `gast.gast.get_docstring` | دالة |
| `جاست_جاست_جلوبال` | `gast.gast.Global` | دالة |
| `جاست_جاست_جوينيد_نص` | `gast.gast.JoinedStr` | دالة |
| `جاست_جاست_جينيراتور_يكسب` | `gast.gast.GeneratorExp` | دالة |
| `جاست_جاست_حمّل` | `gast.gast.Load` | دالة |
| `جاست_جاست_ديف` | `gast.gast.Div` | دالة |
| `جاست_جاست_ديل` | `gast.gast.Del` | دالة |
| `جاست_جاست_ريبر` | `gast.gast.Repr` | دالة |
| `جاست_جاست_ريتورن` | `gast.gast.Return` | دالة |
| `جاست_جاست_ريس` | `gast.gast.Raise` | دالة |
| `جاست_جاست_ستاريد` | `gast.gast.Starred` | دالة |
| `جاست_جاست_ستور` | `gast.gast.Store` | دالة |
| `جاست_جاست_سوب` | `gast.gast.Sub` | دالة |
| `جاست_جاست_سوبسكريبت` | `gast.gast.Subscript` | دالة |
| `جاست_جاست_سويت` | `gast.gast.Suite` | دالة |
| `جاست_جاست_شريحة` | `gast.gast.Slice` | دالة |
| `جاست_جاست_صف` | `gast.gast.Tuple` | دالة |
| `جاست_جاست_ضبط` | `gast.gast.Set` | دالة |
| `جاست_جاست_ضبط_كومب` | `gast.gast.SetComp` | دالة |
| `جاست_جاست_طابق` | `gast.gast.Match` | دالة |
| `جاست_جاست_طابق_اس` | `gast.gast.MatchAs` | دالة |
| `جاست_جاست_طابق_تسلسل` | `gast.gast.MatchSequence` | دالة |
| `جاست_جاست_طابق_ستار` | `gast.gast.MatchStar` | دالة |
| `جاست_جاست_طابق_سينجليتون` | `gast.gast.MatchSingleton` | دالة |
| `جاست_جاست_طابق_قيمة` | `gast.gast.MatchValue` | دالة |
| `جاست_جاست_طابق_كاس` | `gast.gast.match_case` | دالة |
| `جاست_جاست_طابق_كلاس` | `gast.gast.MatchClass` | دالة |
| `جاست_جاست_طابق_مابينج` | `gast.gast.MatchMapping` | دالة |
| `جاست_جاست_طابق_ور` | `gast.gast.MatchOr` | دالة |
| `جاست_جاست_فرّغ` | `gast.gast.dump` | دالة |
| `جاست_جاست_فلور_ديف` | `gast.gast.FloorDiv` | دالة |
| `جاست_جاست_فور` | `gast.gast.For` | دالة |
| `جاست_جاست_فورماتيد_قيمة` | `gast.gast.FormattedValue` | دالة |
| `جاست_جاست_فونكتيون_ديف` | `gast.gast.FunctionDef` | دالة |
| `جاست_جاست_فونكتيون_نوع` | `gast.gast.FunctionType` | دالة |
| `جاست_جاست_فيكس_ميسينج_لوكاتيونس` | `gast.gast.fix_missing_locations` | دالة |
| `جاست_جاست_قائمة` | `gast.gast.List` | دالة |
| `جاست_جاست_قائمة_كومب` | `gast.gast.ListComp` | دالة |
| `جاست_جاست_قاموس` | `gast.gast.Dict` | دالة |
| `جاست_جاست_قاموس_كومب` | `gast.gast.DictComp` | دالة |
| `جاست_جاست_كلاس_ديف` | `gast.gast.ClassDef` | دالة |
| `جاست_جاست_كومبار` | `gast.gast.Compare` | دالة |
| `جاست_جاست_كومبريهينسيون` | `gast.gast.comprehension` | دالة |
| `جاست_جاست_كونتينوي` | `gast.gast.Continue` | دالة |
| `جاست_جاست_كونستانت` | `gast.gast.Constant` | دالة |
| `جاست_جاست_كيورد` | `gast.gast.keyword` | دالة |
| `جاست_جاست_لامبدا` | `gast.gast.Lambda` | دالة |
| `جاست_جاست_لت` | `gast.gast.Lt` | دالة |
| `جاست_جاست_لت_E` | `gast.gast.LtE` | دالة |
| `جاست_جاست_ليتيرال_يفال` | `gast.gast.literal_eval` | دالة |
| `جاست_جاست_مات_مولت` | `gast.gast.MatMult` | دالة |
| `جاست_جاست_منطقي_وب` | `gast.gast.BoolOp` | دالة |
| `جاست_جاست_مود` | `gast.gast.Mod` | دالة |
| `جاست_جاست_مودول` | `gast.gast.Module` | دالة |
| `جاست_جاست_مولت` | `gast.gast.Mult` | دالة |
| `جاست_جاست_ناميد_يكسبر` | `gast.gast.NamedExpr` | دالة |
| `جاست_جاست_نوت` | `gast.gast.Not` | دالة |
| `جاست_جاست_نوت_يق` | `gast.gast.NotEq` | دالة |
| `جاست_جاست_نوت_ين` | `gast.gast.NotIn` | دالة |
| `جاست_جاست_نوع_الياس` | `gast.gast.TypeAlias` | دالة |
| `جاست_جاست_نوع_بارام` | `gast.gast.type_param` | دالة |
| `جاست_جاست_نوع_فار` | `gast.gast.TypeVar` | دالة |
| `جاست_جاست_نوع_فار_صف` | `gast.gast.TypeVarTuple` | دالة |
| `جاست_جاست_نوع_يجنور` | `gast.gast.type_ignore` | دالة |
| `جاست_جاست_نونلوكال` | `gast.gast.Nonlocal` | دالة |
| `جاست_جاست_هل` | `gast.gast.Is` | دالة |
| `جاست_جاست_هل_نوت` | `gast.gast.IsNot` | دالة |
| `جاست_جاست_ور` | `gast.gast.Or` | دالة |
| `جاست_جاست_وناري_وب` | `gast.gast.UnaryOp` | دالة |
| `جاست_جاست_ونبارس` | `gast.gast.unparse` | دالة |
| `جاست_جاست_وهيل` | `gast.gast.While` | دالة |
| `جاست_جاست_ويث` | `gast.gast.With` | دالة |
| `جاست_جاست_ويثيتيم` | `gast.gast.withitem` | دالة |
| `جاست_جاست_يف` | `gast.gast.If` | دالة |
| `جاست_جاست_يف_يكسب` | `gast.gast.IfExp` | دالة |
| `جاست_جاست_يق` | `gast.gast.Eq` | دالة |
| `جاست_جاست_يكسبر` | `gast.gast.Expr` | دالة |
| `جاست_جاست_يكسبريسيون` | `gast.gast.Expression` | دالة |
| `جاست_جاست_يكسيبت_هاندلير` | `gast.gast.ExceptHandler` | دالة |
| `جاست_جاست_يكسيك` | `gast.gast.Exec` | دالة |
| `جاست_جاست_يلد` | `gast.gast.Yield` | دالة |
| `جاست_جاست_يلد_فروم` | `gast.gast.YieldFrom` | دالة |
| `جاست_جاست_يمبورت` | `gast.gast.Import` | دالة |
| `جاست_جاست_يمبورت_فروم` | `gast.gast.ImportFrom` | دالة |
| `جاست_جاست_ين` | `gast.gast.In` | دالة |
| `جاست_جاست_ينتيراكتيف` | `gast.gast.Interactive` | دالة |
| `جاست_جاست_ينتيربولاتيون` | `gast.gast.Interpolation` | دالة |
| `جاست_جاست_ينفيرت` | `gast.gast.Invert` | دالة |
| `جاست_جاست_ينكريمينت_لينينو` | `gast.gast.increment_lineno` | دالة |
| `جاست_ونبارسير_نولكونتيكست` | `gast.unparser.nullcontext` | دالة |
| `جاست_ونبارسير_ونبارس` | `gast.unparser.unparse` | دالة |
