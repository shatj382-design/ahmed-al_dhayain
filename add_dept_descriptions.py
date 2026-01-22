"""
Script to add descriptions to existing departments.
Run with: python add_dept_descriptions.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'asad.settings')
django.setup()

from asadapp.models import Department

# Department descriptions dictionary
DEPARTMENT_DESCRIPTIONS = {
    # Common medical departments (Arabic names)
    'الباطنة': 'قسم متخصص في تشخيص وعلاج أمراض الأعضاء الداخلية مثل الجهاز الهضمي والكبد والكلى والغدد الصماء.',
    'الأسنان': 'قسم متخصص في علاج وتجميل الأسنان واللثة، ويشمل الحشو والتركيبات وزراعة الأسنان.',
    'العيون': 'قسم متخصص في فحص وعلاج أمراض العين والمشاكل البصرية وعمليات تصحيح النظر.',
    'الأطفال': 'قسم متخصص في رعاية صحة الأطفال من الولادة حتى مرحلة المراهقة، ويشمل التطعيمات والفحوصات الدورية.',
    'الجراحة': 'قسم متخصص في العمليات الجراحية بمختلف أنواعها باستخدام أحدث التقنيات الطبية.',
    'العظام': 'قسم متخصص في علاج أمراض وإصابات الجهاز العضلي والهيكلي والمفاصل.',
    'القلب': 'قسم متخصص في تشخيص وعلاج أمراض القلب والأوعية الدموية.',
    'النساء والتوليد': 'قسم متخصص في رعاية صحة المرأة والحمل والولادة.',
    'الأنف والأذن والحنجرة': 'قسم متخصص في علاج مشاكل الأنف والأذن والحنجرة والجيوب الأنفية.',
    'الجلدية': 'قسم متخصص في علاج أمراض الجلد والشعر والأظافر.',
    # Generic fallback
    'عام': 'قسم الاستشارات الطبية العامة والفحص الشامل.',
}

def update_department_descriptions():
    departments = Department.objects.all()
    updated = 0
    
    for dept in departments:
        # Check if department has no description
        if not dept.description:
            # Try to find a matching description
            description = DEPARTMENT_DESCRIPTIONS.get(dept.name)
            if description:
                dept.description = description
                dept.save()
                updated += 1
            else:
                # Use a generic description if not found
                dept.description = f"قسم {dept.name} في العيادة."
                dept.save()
                updated += 1
    
    # Write result to file instead of console
    with open('update_result.txt', 'w', encoding='utf-8') as f:
        f.write(f"Total updated: {updated} departments\n")
        for dept in Department.objects.all():
            f.write(f"{dept.name}: {dept.description}\n")
    
    return updated

if __name__ == "__main__":
    update_department_descriptions()
