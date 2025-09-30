#!/usr/bin/env python3
"""
Demo script to test Magi-Gen without GUI
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from agents.gemini_agent_system import GeminiAgentSystem
from generator.file_generator import FileGenerator
from utils.logger import setup_logger


def run_demo():
    """Run a demo of the Magi-Gen system"""
    
    # Load environment variables
    load_dotenv()
    
    # Setup logging
    logger = setup_logger()
    
    # Check for API key
    if not os.getenv("GEMINI_API_KEY"):
        print("❌ Error: Please set GEMINI_API_KEY in your .env file")
        sys.exit(1)
    
    print("🤖 Magi-Gen Demo - Task-Magic File Generator")
    print("=" * 50)
    
    # Sample project plans for testing
    sample_plans = {
        "1": {
            "name": "نظام مصادقة المستخدم",
            "plan": """
            بناء نظام مصادقة متكامل للمستخدمين يتضمن:
            - تسجيل الدخول والخروج
            - إنشاء حساب جديد
            - استرجاع كلمة المرور
            - إدارة الجلسات
            - صلاحيات المستخدمين (admin, user, guest)
            """
        },
        "2": {
            "name": "REST API للمدونة",
            "plan": """
            تطوير REST API لنظام مدونة يشمل:
            - CRUD operations للمقالات
            - نظام التعليقات
            - نظام الإعجابات
            - البحث والفلترة
            - التصنيفات والوسوم
            """
        },
        "3": {
            "name": "لوحة تحكم Analytics",
            "plan": """
            بناء لوحة تحكم لعرض البيانات التحليلية:
            - عرض الإحصائيات في رسوم بيانية
            - تقارير يومية وشهرية
            - تصدير البيانات
            - الإشعارات والتنبيهات
            """
        }
    }
    
    print("\nاختر خطة مشروع للاختبار:")
    for key, value in sample_plans.items():
        print(f"{key}. {value['name']}")
    print("4. إدخال خطة مخصصة")
    
    choice = input("\nاختيارك (1-4): ").strip()
    
    if choice in sample_plans:
        plan_text = sample_plans[choice]['plan']
        print(f"\n✅ تم اختيار: {sample_plans[choice]['name']}")
    elif choice == "4":
        print("\nأدخل خطة مشروعك (اضغط Enter مرتين للإنهاء):")
        lines = []
        while True:
            line = input()
            if line == "":
                if len(lines) > 0 and lines[-1] == "":
                    break
            lines.append(line)
        plan_text = "\n".join(lines[:-1])
    else:
        print("❌ اختيار غير صحيح")
        return
    
    if not plan_text.strip():
        print("❌ الخطة فارغة")
        return
    
    print("\n" + "=" * 50)
    print("🚀 بدء عملية التوليد...")
    print("=" * 50)
    
    def progress_callback(message):
        print(f"  {message}")
    
    try:
        # Initialize agent system
        agent_system = GeminiAgentSystem(
            progress_callback=progress_callback,
            use_memory=True
        )
        
        # Process the plan
        generated_files = agent_system.process_plan(plan_text)
        
        if generated_files:
            print("\n" + "=" * 50)
            print(f"✅ تم توليد {len(generated_files)} ملف بنجاح!")
            print("=" * 50)
            
            # Save files
            generator = FileGenerator()
            output_dir = generator.save_files(generated_files)
            
            print(f"\n📁 الملفات محفوظة في: {output_dir}")
            
            # Display file structure
            print("\n📋 هيكل الملفات المولد:")
            for file_path in sorted(generated_files.keys()):
                indent = "  " * (file_path.count('/') - 1)
                file_name = Path(file_path).name
                print(f"{indent}├── {file_name}")
            
            # Show sample content
            print("\n📄 محتوى PLAN.md:")
            print("-" * 40)
            plan_content = generated_files.get('.ai/plans/PLAN.md', '')
            print(plan_content[:500] + "..." if len(plan_content) > 500 else plan_content)
            
        else:
            print("❌ لم يتم توليد أي ملفات")
            
    except Exception as e:
        print(f"\n❌ خطأ: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_demo()
