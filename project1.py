import numpy as np
import matplotlib.pyplot as pltx

student_number = [4, 4, 8, 0, 0, 0, 0, 5, 7]  # الرقم الجامعي (9 أرقام)
N = len(student_number)

# المجموعات الرئيسية
A = set(student_number)  # {0, 4, 5, 7, 8}
B = {0, 2, 4, 6, 8}      # الأرقام الزوجية
C = {1, 3, 5, 7, 9}      # الأرقام الفردية
D = {0, 1, 2, 3, 4}
E = {5, 6, 7, 8, 9}

# السؤال 1: العمليات على المجموعات (طول المجموعات)
q1_lens = [
    len(A & B),  # A ∩ B = {0, 4, 8} -> 3
    len(A | C),  # A ∪ C = {0, 1, 3, 4, 5, 7, 8, 9} -> 8
    len(A & D),  # A ∩ D = {0, 4} -> 2
    len(A | E)   # A ∪ E = {0, 4, 5, 6, 7, 8, 9} -> 7
]

# السؤال 2: الاحتمالات للرقم الواحد
q2_probs = [
    sum(1 for x in student_number if x > 5) / N,  # > 5 (2/9)
    sum(1 for x in student_number if x < 5) / N,  # < 5 (6/9)
    sum(1 for x in student_number if x in D) / N, # in D (6/9)
    sum(1 for x in student_number if x in E) / N  # in E (3/9)
]

# السؤال 3: احتمالات اختيار رقمين بدون إرجاع
evens = [x for x in student_number if x % 2 == 0]
odds = [x for x in student_number if x % 2 != 0]
less5 = [x for x in student_number if x < 5]

q3_probs = [
    (len(evens)/N) * ((len(evens)-1)/(N-1)),      # كلا الرقمين زوجي (7/12)
    (len(odds)/N) * ((len(odds)-1)/(N-1)),        # كلا الرقمين فردي (1/36)
    2 * (len(evens)/N) * (len(odds)/(N-1)),        # أحدهما زوجي والأخر فردي (7/18)
    (len(less5)/N) * ((len(less5)-1)/(N-1))       # كلاهما أصغر من 5 (5/12)
]

# السؤال 4: الاحتمالات الشرطية والأحداث
q4_probs = [
    len(evens) / N,                                # P(B) = 7/9
    sum(1 for x in student_number if x in B and x in E) / N,  # P(B ∩ E) = 1/9
    1.0,                                           # P(B | D) = 1
    1 / 3                                          # P(B | E) = 1/3
]

# ==========================================
# 2. تمثيل النتائج في رسم بياني  (أعمدة)
# ==========================================

labels = [
    'Q2.a', 'Q2.b', 'Q2.c', 'Q2.d', 
    'Q3.a', 'Q3.b', 'Q3.c', 'Q3.d', 
    'Q4.a', 'Q4.b', 'Q4.c', 'Q4.d'
]
values = q2_probs + q3_probs + q4_probs

# إعداد النافذة البيانية 
pltx.figure(figsize=(12, 6))
pltx.bar(labels, values, color='royalblue', edgecolor='black')

# إضافة العناوين والمسميات للمحاور
pltx.xlabel('Questions (الأسئلة)', fontsize=12)
pltx.ylabel('Probability Value (قيمة الاحتمال)', fontsize=12)
pltx.title('Assignment Results - Student ID: 448000057', fontsize=14, fontweight='bold')

# كتابة القيمة الرقمية فوق كل عمود لتكون واضحة
for i, v in enumerate(values):
    pltx.text(i, v + 0.02, f"{v:.2f}", ha='center', fontsize=9)

pltx.ylim(0, 1.15)
pltx.grid(axis='y', linestyle='--', alpha=0.7)

# عرض الرسم البياني العادي
pltx.show()