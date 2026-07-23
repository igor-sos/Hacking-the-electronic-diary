from datacenter.models import (
    Schoolkid,
    Mark,
    Commendation,
    Lesson,
    Chastisement
)
import random


def fix_marks(child_name):
    try:
        schoolkid = Schoolkid.objects.get(full_name__contains=child_name)
    except Schoolkid.DoesNotExist:
        print(f"Ученик {child_name} не найден")
        return
    except Schoolkid.MultipleObjectsReturned:
        print(f"Найдено несколько учеников с именем {child_name}")
        return

    bad_marks = [2, 3]
    good_mark = 5
    Mark.objects.filter(
        schoolkid=schoolkid,
        points__in=bad_marks
    ).update(points=good_mark)


def remove_chastisements(child_name):
    try:
        schoolkid = Schoolkid.objects.get(full_name__contains=child_name)
        chastisements = Chastisement.objects.filter(schoolkid=schoolkid)
        chastisements.delete()
    except Schoolkid.DoesNotExist:
        print(f"Ученик {child_name} не найден")
        return
    except Schoolkid.MultipleObjectsReturned:
        print(f"Найдено несколько учеников с именем {child_name}")
        return


def create_commendation(
        child_name,
        subject,
        year_of_study=6,
        group_letter="А"
):
    try:
        schoolkid = Schoolkid.objects.get(full_name__contains=child_name)
        lessons = Lesson.objects.filter(
            year_of_study=year_of_study,
            subject__title=subject,
            group_letter=group_letter
        ).order_by('-date', '-timeslot')[:5]
        lesson = random.choice(lessons)
        if not lesson:
            print(f"Урок по предмету «{subject}» для {child_name} не найден.")
            return
    except Schoolkid.DoesNotExist:
        print(f"Ученик {child_name} не найден")
        return
    except Schoolkid.MultipleObjectsReturned:
        print(f"Найдено несколько учеников с именем {child_name}")
        return

    texts_praise = [
        "Молодец!",
        "Отлично!",
        "Хорошо!",
        "Гораздо лучше, чем я ожидал!",
        "Ты меня приятно удивил!",
        "Великолепно!",
        "Прекрасно!",
        "Ты меня очень обрадовал!",
        "Именно этого я давно ждал от тебя!",
        "Сказано здорово – просто и ясно!",
        "Ты, как всегда, точен!",
        "Очень хороший ответ!",
        "Талантливо!",
        "Ты сегодня прыгнул выше головы!",
        "Я поражен!",
        "Уже существенно лучше!",
        "Потрясающе!",
        "Замечательно!",
        "Прекрасное начало!",
        "Так держать!",
        "Ты на верном пути!",
        "Здорово!",
        "Это как раз то, что нужно!",
        "Я тобой горжусь!",
        "С каждым разом у тебя получается всё лучше!",
        "Мы с тобой не зря поработали!",
        "Я вижу, как ты стараешься!",
        "Ты растешь над собой!",
        "Ты многое сделал, я это вижу!",
        "Теперь у тебя точно все получится!"
    ]

    Commendation.objects.create(
        schoolkid=schoolkid,
        subject=lesson.subject,
        teacher=lesson.teacher,
        created=lesson.date,
        text=random.choice(texts_praise)
    )
