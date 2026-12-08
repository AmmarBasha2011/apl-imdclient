# مكتبة imdclient للغة APL

مكتبة imdclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `imdclient`.

## التثبيت

```
عمار مكتبة تحميل imdclient
```

أو من داخل مشروعك:

```apl
استورد imdclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `imdclient`، فلازم تكون متسطبة:

```
pip install imdclient
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 15، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمدكلينت_IMD_بروتوكول_IMD_سيسيون_معلومات` | `imdclient.IMDProtocol.IMDSessionInfo` | دالة |
| `يمدكلينت_IMD_بروتوكول_IMD_هيدير` | `imdclient.IMDProtocol.IMDHeader` | دالة |
| `يمدكلينت_IMD_بروتوكول_IMD_هيدير_نوع` | `imdclient.IMDProtocol.IMDHeaderType` | دالة |
| `يمدكلينت_IMD_بروتوكول_IMD_وقت` | `imdclient.IMDProtocol.IMDTime` | دالة |
| `يمدكلينت_IMD_بروتوكول_إنشاء_هيدير_بايتات` | `imdclient.IMDProtocol.create_header_bytes` | دالة |
| `يمدكلينت_IMD_بروتوكول_إنشاء_ينيرجي_بايتات` | `imdclient.IMDProtocol.create_energy_bytes` | دالة |
| `يمدكلينت_IMD_بروتوكول_بارس_بوكس_بايتات` | `imdclient.IMDProtocol.parse_box_bytes` | دالة |
| `يمدكلينت_IMD_بروتوكول_بارس_هيدير_بايتات` | `imdclient.IMDProtocol.parse_header_bytes` | دالة |
| `يمدكلينت_IMD_بروتوكول_بارس_يمدف_3_سيسيون_معلومات` | `imdclient.IMDProtocol.parse_imdv3_session_info` | دالة |
| `يمدكلينت_IMD_بروتوكول_بارس_ينيرجي_بايتات` | `imdclient.IMDProtocol.parse_energy_bytes` | دالة |
| `يمدكلينت_وتيلس_ابروكسيمات_تيميستيب_ميمسيز` | `imdclient.utils.approximate_timestep_memsize` | دالة |
| `يمدكلينت_وتيلس_اقرأ_ينتو_بوف` | `imdclient.utils.read_into_buf` | دالة |
| `يمدكلينت_وتيلس_بارس_هوست_بورت` | `imdclient.utils.parse_host_port` | دالة |
| `يمدكلينت_وتيلس_تيميت` | `imdclient.utils.timeit` | دالة |
| `يمدكلينت_وتيلس_سوك_يحتوي_بيانات` | `imdclient.utils.sock_contains_data` | دالة |
| `يمدكلينت_IMD_بروتوكول_يمداويتجوتيم` | `imdclient.IMDProtocol.IMDAWAITGOTIME` | ثابت |
| `يمدكلينت_IMD_بروتوكول_يمدبوكسباكيتلينجث` | `imdclient.IMDProtocol.IMDBOXPACKETLENGTH` | ثابت |
| `يمدكلينت_IMD_بروتوكول_يمدتيميباكيتلينجث` | `imdclient.IMDProtocol.IMDTIMEPACKETLENGTH` | ثابت |
| `يمدكلينت_IMD_بروتوكول_يمدهيديرسيز` | `imdclient.IMDProtocol.IMDHEADERSIZE` | ثابت |
| `يمدكلينت_IMD_بروتوكول_يمدينيرجيباكيتلينجث` | `imdclient.IMDProtocol.IMDENERGYPACKETLENGTH` | ثابت |
