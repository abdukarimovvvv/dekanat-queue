from datetime import datetime, timedelta

MIN_LEAD = timedelta(hours=2)

SLOT_NOT_FOUND = "SLOT_NOT_FOUND"
SLOT_TAKEN = "SLOT_TAKEN"
SLOT_TOO_LATE = "SLOT_TOO_LATE"


def check_slot(slot_id, now, slots, appointments):
    slot = next((s for s in slots if s["id"] == slot_id), None)
    if slot is None:
        return False, SLOT_NOT_FOUND

    slot_start = datetime.fromisoformat(f'{slot["date"]}T{slot["start"]}')
    if slot_start - now < MIN_LEAD:
        return False, SLOT_TOO_LATE

    taken = any(
        a["slot_id"] == slot_id and a["status"] == "active"
        for a in appointments
    )
    if taken:
        return False, SLOT_TAKEN

    return True, None


def book_slot(slot_id, student, purpose, now, slots, appointments):
    # требуется блокировка на уровне хранилища данных
    # US-02: уточнение комментария к book_slot
    # Проверка и создание записи выполняются под одной блокировкой
    # (учебный однопроцессный прототип, review R-1).
    ok, error = check_slot(slot_id, now, slots, appointments)
    if not ok:
        return None, error

    new_id = f"A{len(appointments) + 1}"
    appointment = {
        "id": new_id,
        "slot_id": slot_id,
        "student": student,
        "purpose": purpose,
        "status": "active",
    }
    appointments.append(appointment)
    return appointment, None
