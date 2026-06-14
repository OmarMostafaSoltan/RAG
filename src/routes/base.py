import os
from pathlib import Path
from fastapi import FastAPI, APIRouter, Depends
from helpers.config import get_settings, settings


base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)


@base_router.get("/")
async def welcome(app_settings : settings = Depends(get_settings)):
    
    # app_settings = get_settings()
    app_name = app_settings.APP_NAME
    app_version = app_settings.APP_VERSION
    
    return {
        "app_name": app_name,
        "app_version": app_version,
    }
    # # ---- 🛠️ كود التشخيص السحري (مؤقت) ----
    # print("\n" + "="*50)
    # print("🚀 بدء تشخيص مشكلة الـ .env 🚀")
    
    # # 1. اختبار المسار اللي البايثون شغال منه حالياً
    # print("المسار الحالي للتيرمينال (CWD):", os.getcwd())
    
    # # 2. حساب المسار اللي المفروض الملف يكون فيه بناءً على مكان الكود
    # calculated_env = Path(__file__).resolve().parent.parent / ".env"
    # print("المسار المحسوب لملف الـ .env هو:", calculated_env)
    # print("هل ملف الـ .env موجود في المسار ده؟:", calculated_env.exists())
    
    # # 3. لو الملف موجود، تعال نشوف جواه إيه!
    # if calculated_env.exists():
    #     print("محتوى ملف الـ .env الفعلي:")
    #     print(repr(calculated_env.read_text()))
    # else:
    #     # لو مش موجود، تعال نشوف إيه الملفات اللي جنبه بره
    #     print("الملفات الموجودة في الفولدر الرئيسي حالياً هي:")
    #     print(os.listdir(calculated_env.parent))
        
    # print("="*50 + "\n")
    # # ----------------------------------------

