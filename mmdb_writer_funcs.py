"""مولّد تلقائياً — مكتبة mmdb_writer لـ APL.

مكتبة mmdb_writer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mmdb_writer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MMDB_WRITER_FUNCS = {
    "مدب_وريتير_MMDB_نوع_ID": "mmdb_writer.MMDBTypeID",
    "مدب_وريتير_MMDB_وريتير": "mmdb_writer.MMDBWriter",
    "مدب_وريتير_MMDB_وريتير_أدرج_نيتورك": "mmdb_writer.MMDBWriter.insert_network",
    "مدب_وريتير_MMDB_وريتير_إلى_دب_ملف": "mmdb_writer.MMDBWriter.to_db_file",
    "مدب_وريتير_بيتس_رستريب": "mmdb_writer.bits_rstrip",
    "مدب_وريتير_تري_وريتير": "mmdb_writer.TreeWriter",
    "مدب_وريتير_تري_وريتير_اكتب": "mmdb_writer.TreeWriter.write",
    "مدب_وريتير_سيرتش_تري_ليف": "mmdb_writer.SearchTreeLeaf",
    "مدب_وريتير_سيرتش_تري_نود": "mmdb_writer.SearchTreeNode",
    "مدب_وريتير_سيرتش_تري_نود_جلب_ور_إنشاء": "mmdb_writer.SearchTreeNode.get_or_create",
    "مدب_وريتير_مدب_F_32": "mmdb_writer.MmdbF32",
    "مدب_وريتير_مدب_F_64": "mmdb_writer.MmdbF64",
    "مدب_وريتير_مدب_I_32": "mmdb_writer.MmdbI32",
    "مدب_وريتير_مدب_U_128": "mmdb_writer.MmdbU128",
    "مدب_وريتير_مدب_U_16": "mmdb_writer.MmdbU16",
    "مدب_وريتير_مدب_U_32": "mmdb_writer.MmdbU32",
    "مدب_وريتير_مدب_U_64": "mmdb_writer.MmdbU64",
    "مدب_وريتير_مدب_أساس_نوع": "mmdb_writer.MmdbBaseType",
    "مدب_وريتير_ينكودير": "mmdb_writer.Encoder",
    "مدب_وريتير_ينكودير_بيثون_نوع_يد": "mmdb_writer.Encoder.python_type_id",
    "مدب_وريتير_ينكودير_ينكود": "mmdb_writer.Encoder.encode",
    "مدب_وريتير_ينكودير_ينكود_ميتا": "mmdb_writer.Encoder.encode_meta",
}

MMDB_WRITER_CONSTS = {
    "مدب_وريتير_MMDB_نوع_ID_ARRAY": "mmdb_writer.MMDBTypeID.ARRAY",
    "مدب_وريتير_MMDB_نوع_ID_BYTES": "mmdb_writer.MMDBTypeID.BYTES",
    "مدب_وريتير_MMDB_نوع_ID_DATA_CACHE": "mmdb_writer.MMDBTypeID.DATA_CACHE",
    "مدب_وريتير_MMDB_نوع_ID_END_ماركير": "mmdb_writer.MMDBTypeID.END_MARKER",
    "مدب_وريتير_MMDB_نوع_ID_FLOAT": "mmdb_writer.MMDBTypeID.FLOAT",
    "مدب_وريتير_MMDB_نوع_ID_INT32": "mmdb_writer.MMDBTypeID.INT32",
    "مدب_وريتير_MMDB_نوع_ID_MAP": "mmdb_writer.MMDBTypeID.MAP",
    "مدب_وريتير_MMDB_نوع_ID_بولين": "mmdb_writer.MMDBTypeID.BOOLEAN",
    "مدب_وريتير_MMDB_نوع_ID_بوينتير": "mmdb_writer.MMDBTypeID.POINTER",
    "مدب_وريتير_MMDB_نوع_ID_داوبل": "mmdb_writer.MMDBTypeID.DOUBLE",
    "مدب_وريتير_MMDB_نوع_ID_نص": "mmdb_writer.MMDBTypeID.STRING",
    "مدب_وريتير_MMDB_نوع_ID_وينت128": "mmdb_writer.MMDBTypeID.UINT128",
    "مدب_وريتير_MMDB_نوع_ID_وينت16": "mmdb_writer.MMDBTypeID.UINT16",
    "مدب_وريتير_MMDB_نوع_ID_وينت32": "mmdb_writer.MMDBTypeID.UINT32",
    "مدب_وريتير_MMDB_نوع_ID_وينت64": "mmdb_writer.MMDBTypeID.UINT64",
    "مدب_وريتير_ميتاداتا_MAGIC": "mmdb_writer.METADATA_MAGIC",
    "مدب_وريتير_وينت16_MAX": "mmdb_writer.UINT16_MAX",
    "مدب_وريتير_وينت32_MAX": "mmdb_writer.UINT32_MAX",
    "مدب_وريتير_وينت64_MAX": "mmdb_writer.UINT64_MAX",
}

IMPORT_MODULES = ['mmdb_writer']
IMPORT_CHECK = r"(?<![\w.])(?:mmdb_writer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MMDB_WRITER_HELP = [
    "# mmdb_writer - مكتبة mmdb_writer للغة APL",
]

_MMDB_WRITER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mmdb_writer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MMDB_WRITER_CONSTS:
        return MMDB_WRITER_CONSTS[word]
    if word in MMDB_WRITER_FUNCS:
        return MMDB_WRITER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MMDB_WRITER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MMDB_WRITER_TOKEN.sub(_mmdb_writer_replace, text)
