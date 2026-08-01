from datacenter.models import (
    Schoolkid,
    Mark,
    Commendation,
    Lesson,
    Chastisement
)
import random


TEXTS_PRAISE = [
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


def get_child(child_name):
    try:
        schoolkid = Schoolkid.objects.get(full_name__contains=child_name)
        return schoolkid
    except Schoolkid.DoesNotExist:
        print(f"Ученик {child_name} не найден")
        return
    except Schoolkid.MultipleObjectsReturned:
        print(f"Найдено несколько учеников с именем {child_name}")
        return


def fix_marks(child_name):
    bad_marks = [2, 3]
    good_mark = 5
    Mark.objects.filter(
        schoolkid=get_child(child_name),
        points__in=bad_marks
    ).update(points=good_mark)


def remove_chastisements(child_name):
    chastisements = Chastisement.objects.filter(schoolkid=get_child(child_name))
    chastisements.delete()


def create_commendation(
        child_name,
        subject,
        year_of_study=6,
        group_letter="А"
):
    schoolkid = get_child(child_name)
    if schoolkid is None:
        return
    
    lessons = list(
        Lesson.objects.filter(
            year_of_study=year_of_study,
            subject__title=subject,
            group_letter=group_letter
        ).order_by('-date', '-timeslot')[:5]
    )
    
    if not lessons:
        print(f"Урок по предмету «{subject}» для {child_name} не найден.")
        return
    lesson = random.choice(lessons)
    
    Commendation.objects.create(
        schoolkid=schoolkid,
        subject=lesson.subject,
        teacher=lesson.teacher,
        created=lesson.date,
        text=random.choice(TEXTS_PRAISE)
    )
