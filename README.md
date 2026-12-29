Last updated: 2026-12-04

# مكتبة mmdb_writer للغة APL

مكتبة mmdb_writer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mmdb_writer`.

## التثبيت

```
عمار مكتبة تحميل mmdb_writer
```

أو من داخل مشروعك:

```apl
استورد mmdb_writer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mmdb_writer`، فلازم تكون متسطبة:

```
pip install mmdb_writer
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 22، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مدب_وريتير_MMDB_نوع_ID` | `mmdb_writer.MMDBTypeID` | دالة |
| `مدب_وريتير_MMDB_وريتير` | `mmdb_writer.MMDBWriter` | دالة |
| `مدب_وريتير_MMDB_وريتير_أدرج_نيتورك` | `mmdb_writer.MMDBWriter.insert_network` | دالة |
| `مدب_وريتير_MMDB_وريتير_إلى_دب_ملف` | `mmdb_writer.MMDBWriter.to_db_file` | دالة |
| `مدب_وريتير_بيتس_رستريب` | `mmdb_writer.bits_rstrip` | دالة |
| `مدب_وريتير_تري_وريتير` | `mmdb_writer.TreeWriter` | دالة |
| `مدب_وريتير_تري_وريتير_اكتب` | `mmdb_writer.TreeWriter.write` | دالة |
| `مدب_وريتير_سيرتش_تري_ليف` | `mmdb_writer.SearchTreeLeaf` | دالة |
| `مدب_وريتير_سيرتش_تري_نود` | `mmdb_writer.SearchTreeNode` | دالة |
| `مدب_وريتير_سيرتش_تري_نود_جلب_ور_إنشاء` | `mmdb_writer.SearchTreeNode.get_or_create` | دالة |
| `مدب_وريتير_مدب_F_32` | `mmdb_writer.MmdbF32` | دالة |
| `مدب_وريتير_مدب_F_64` | `mmdb_writer.MmdbF64` | دالة |
| `مدب_وريتير_مدب_I_32` | `mmdb_writer.MmdbI32` | دالة |
| `مدب_وريتير_مدب_U_128` | `mmdb_writer.MmdbU128` | دالة |
| `مدب_وريتير_مدب_U_16` | `mmdb_writer.MmdbU16` | دالة |
| `مدب_وريتير_مدب_U_32` | `mmdb_writer.MmdbU32` | دالة |
| `مدب_وريتير_مدب_U_64` | `mmdb_writer.MmdbU64` | دالة |
| `مدب_وريتير_مدب_أساس_نوع` | `mmdb_writer.MmdbBaseType` | دالة |
| `مدب_وريتير_ينكودير` | `mmdb_writer.Encoder` | دالة |
| `مدب_وريتير_ينكودير_بيثون_نوع_يد` | `mmdb_writer.Encoder.python_type_id` | دالة |
| `مدب_وريتير_ينكودير_ينكود` | `mmdb_writer.Encoder.encode` | دالة |
| `مدب_وريتير_ينكودير_ينكود_ميتا` | `mmdb_writer.Encoder.encode_meta` | دالة |
| `مدب_وريتير_MMDB_نوع_ID_ARRAY` | `mmdb_writer.MMDBTypeID.ARRAY` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_BYTES` | `mmdb_writer.MMDBTypeID.BYTES` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_DATA_CACHE` | `mmdb_writer.MMDBTypeID.DATA_CACHE` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_END_ماركير` | `mmdb_writer.MMDBTypeID.END_MARKER` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_FLOAT` | `mmdb_writer.MMDBTypeID.FLOAT` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_INT32` | `mmdb_writer.MMDBTypeID.INT32` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_MAP` | `mmdb_writer.MMDBTypeID.MAP` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_بولين` | `mmdb_writer.MMDBTypeID.BOOLEAN` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_بوينتير` | `mmdb_writer.MMDBTypeID.POINTER` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_داوبل` | `mmdb_writer.MMDBTypeID.DOUBLE` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_نص` | `mmdb_writer.MMDBTypeID.STRING` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_وينت128` | `mmdb_writer.MMDBTypeID.UINT128` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_وينت16` | `mmdb_writer.MMDBTypeID.UINT16` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_وينت32` | `mmdb_writer.MMDBTypeID.UINT32` | ثابت |
| `مدب_وريتير_MMDB_نوع_ID_وينت64` | `mmdb_writer.MMDBTypeID.UINT64` | ثابت |
| `مدب_وريتير_ميتاداتا_MAGIC` | `mmdb_writer.METADATA_MAGIC` | ثابت |
| `مدب_وريتير_وينت16_MAX` | `mmdb_writer.UINT16_MAX` | ثابت |
| `مدب_وريتير_وينت32_MAX` | `mmdb_writer.UINT32_MAX` | ثابت |
| `مدب_وريتير_وينت64_MAX` | `mmdb_writer.UINT64_MAX` | ثابت |
