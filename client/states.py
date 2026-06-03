import config

import json
from backend.models import Questions

# Barcha savollarni o'chirish
Questions.objects.all().delete()

# JSON faylni ochish va o'qish
# with open("test.json", encoding="utf-8") as f:
#     data = json.load(f)

#     for item in data["questions"]:
#         Questions.objects.create(
#             question=item["savol"],
#             a_answer=item["variantlar"]["A"],
#             b_answer=item["variantlar"]["B"],
#             c_answer=item["variantlar"]["C"],
#             d_answer=item["variantlar"]["D"],
#             t_answer=item["javob"]
#         )

# print("Barcha savollar muvaffaqiyatli qo'shildi!")

