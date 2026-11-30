"""
Проверка по плану из отчёта (раздел 6):
- занятый слот S1 (10:00) -> SLOT_TAKEN
- слот S2 (10:15) с отменённой записью -> доступен
- отсутствующий слот S3 -> SLOT_NOT_FOUND
- два одновременных запроса на свободный слот -> успевает только один
"""
import json
from datetime import datetime
from slot_check import check_slot, book_slot, SLOT_TAKEN, SLOT_NOT_FOUND

with open("../data/slots.json", encoding="utf-8") as f:
    slots = json.load(f)
with open("../data/appointments.json", encoding="utf-8") as f:
    appointments = json.load(f)

now = datetime(2026, 12, 1, 8, 0)  # 2+ часа до любого слота из примера

ok, err = check_slot("S1", now, slots, appointments)
assert (ok, err) == (False, SLOT_TAKEN), (ok, err)
print("S1 (занят):", ok, err)

ok, err = check_slot("S2", now, slots, appointments)
assert (ok, err) == (True, None), (ok, err)
print("S2 (отменённая запись, свободен):", ok, err)

ok, err = check_slot("S3", now, slots, appointments)
assert (ok, err) == (False, SLOT_NOT_FOUND), (ok, err)
print("S3 (нет в расписании):", ok, err)

# Два "одновременных" запроса на S2 в учебном однопроцессном прототипе:
# book_slot вызывается последовательно, но имитирует конкурентный сценарий —
# второй вызов должен получить отказ, т.к. после первого слот уже занят.
appointment1, error1 = book_slot("S2", "Сидоров С.С.", "ведомость", now, slots, appointments)
appointment2, error2 = book_slot("S2", "Кузнецова А.А.", "справка", now, slots, appointments)
assert appointment1 is not None and error1 is None
assert appointment2 is None and error2 == SLOT_TAKEN
print("Конкурентная запись на S2: первый =", appointment1["id"], " второй =", error2)

print("\nВсе проверки пройдены.")
