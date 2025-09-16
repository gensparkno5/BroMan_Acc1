# نظام إدارة العقارات والمحاسبة لشركة BroMan Real Estate

هذا المستودع يحتوي على الكود المصدري الكامل لنظام إدارة العقارات والمحاسبة لشركة BroMan Real Estate.

## نظرة عامة على المشروع

تطبيق ويب شامل لإدارة العمليات المحاسبية والعقارية لشركة وساطة عقارية، بما في ذلك إدارة المصروفات، العمولات، الموظفين، العقارات، العملاء، والمعاملات.

## التقنيات المستخدمة

-   **الواجهة الخلفية (Backend):** Flask (Python), SQLAlchemy, SQLite
-   **الواجهة الأمامية (Frontend):** React.js, Tailwind CSS, Shadcn/UI, Vite

## تشغيل المشروع محليًا

لتشغيل المشروع على جهازك المحلي، اتبع الخطوات التالية:

### 1. استنساخ المستودع (Clone the Repository)

إذا لم تكن قد قمت بذلك بالفعل، قم باستنساخ المستودع إلى جهازك المحلي:

```bash
git clone https://github.com/gensparkno5/BroMan_Acc1.git
cd BroMan_Acc1
```

### 2. إعداد الواجهة الخلفية (Backend Setup)

انتقل إلى مجلد الواجهة الخلفية وقم بإعداد البيئة:

```bash
cd backend
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**ملاحظة:** إذا لم يكن لديك ملف `requirements.txt`، يمكنك إنشاؤه باستخدام الأمر التالي بعد تفعيل البيئة الافتراضية:

```bash
pip freeze > requirements.txt
```

ثم قم بتشغيل التطبيق الخلفي:

```bash
python src/main.py
```

سيتم تشغيل الخادم على `http://127.0.0.1:5000`.

### 3. إعداد الواجهة الأمامية (Frontend Setup)

افتح نافذة طرفية جديدة، ثم انتقل إلى مجلد الواجهة الأمامية وقم بتثبيت التبعيات:

```bash
cd frontend
pnpm install
```

**ملاحظة:** تأكد من تثبيت `pnpm` على جهازك. إذا لم يكن مثبتًا، يمكنك تثبيته باستخدام `npm`:

```bash
npm install -g pnpm
```

بعد تثبيت التبعيات، قم بتشغيل تطبيق الواجهة الأمامية:

```bash
pnpm run dev
```

سيتم تشغيل التطبيق الأمامي على `http://localhost:5173` (أو منفذ مشابه).

### 4. الوصول إلى التطبيق

افتح متصفح الويب الخاص بك وانتقل إلى `http://localhost:5173`.

### بيانات تسجيل الدخول الافتراضية

-   **اسم المستخدم:** `admin`
-   **كلمة المرور:** `admin123`

## هيكل المشروع

```
BroMan_Acc1/
├── backend/                  # كود الواجهة الخلفية (Flask)
│   ├── src/
│   │   ├── models/           # نماذج قاعدة البيانات
│   │   ├── routes/           # مسارات API
│   │   └── main.py           # نقطة الدخول للتطبيق
│   ├── venv/                 # البيئة الافتراضية (مستثناة من Git)
│   └── requirements.txt      # تبعيات Python
├── frontend/                 # كود الواجهة الأمامية (React)
│   ├── src/
│   │   ├── components/       # مكونات React
│   │   ├── App.jsx           # المكون الرئيسي للتطبيق
│   │   └── main.jsx          # نقطة الدخول لتطبيق React
│   ├── public/
│   ├── node_modules/         # تبعيات Node.js (مستثناة من Git)
│   ├── package.json
│   ├── pnpm-lock.yaml
│   ├── tailwind.config.js
│   └── vite.config.js        # إعدادات Vite
└── README.md                 # هذا الملف
```

## المساهمة

للمساهمة في المشروع، يرجى اتباع الخطوات التالية:

1.  Fork المستودع.
2.  أنشئ فرعًا جديدًا للميزة الخاصة بك (`git checkout -b feature/YourFeature`).
3.  قم بإجراء تغييراتك وقم بتثبيتها (`git commit -m 'Add some feature'`).
4.  ادفع إلى الفرع (`git push origin feature/YourFeature`).
5.  افتح طلب سحب (Pull Request).

## الترخيص

هذا المشروع مرخص بموجب ترخيص MIT. انظر ملف `LICENSE` لمزيد من التفاصيل. (ملاحظة: لم يتم إنشاء ملف LICENSE في هذا المشروع، يمكن إضافته لاحقًا.)


