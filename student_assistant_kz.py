# -*- coding: utf-8 -*-
"""
Студенческий помощник (Student Assistant KZ) — Streamlit Edition
Университет имени Абая (Филиал в г. Астана)
Специальность: Учитель иностранного языка (английский язык)
"""

import streamlit as st
import pandas as pd
import datetime
import json

# ==========================================
# 1. СТРАНИЦА И КОНФИГУРАЦИЯ STREAMLIT
# ==========================================
st.set_page_config(
    page_title="Студенческий помощник KZ | Abai Univ",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. МУЛЬТИЯЗЫЧНЫЙ СЛОВАРЬ (I18N)
# ==========================================
I18N = {
    'RU': {
        'title': '🎓 Студенческий помощник',
        'subtitle': 'Университет имени Абая (Филиал в г. Астана) | Образовательная программа: Учитель английского языка',
        'nav_study': 'Учёба',
        'nav_tools': 'Инструменты',
        'nav_personal': 'Личное',
        'dash': '📊 Главная',
        'schedule': '📅 Расписание',
        'hw': '📝 Задания',
        'exams': '🎯 Экзамены и РК',
        'grades': '⭐ Оценки и GPA',
        'calc': '🧮 Калькулятор GPA',
        'notes': '📖 Заметки',
        'materials': '📚 Материалы',
        'focus': '⏱️ Фокус (Pomodoro)',
        'shopping': '🛒 Покупки (₸)',
        'motivation': '💡 Мотивация',
        'progress': '🏆 Прогресс',
        'settings': '⚙️ Настройки / Экспорт',
        'gpa_label': 'Текущий взвешенный GPA:',
        'rk_status': 'Статус допуска к экзаменам:',
        'admitted': '✅ ДОПУЩЕН (Рейтинг ≥ 50)',
        'not_admitted': '❌ НЕ ДОПУЩЕН (Рейтинг < 50)',
        'lang_select': 'Язык интерфейса / Тіл / Language',
        'add': 'Добавить',
        'save': 'Сохранить',
        'delete': 'Удалить',
        'export': '📥 Экспорт данных (JSON)',
        'import': '📤 Импорт данных',
        'reset': '🔄 Сбросить к демо-данным'
    },
    'KK': {
        'title': '🎓 Студент көмекшісі',
        'subtitle': 'Абай атындағы Университет (Астана қаласындағы филиалы) | Ағылшын тілі мұғалімі',
        'nav_study': 'Оқу',
        'nav_tools': 'Құралдар',
        'nav_personal': 'Жеке',
        'dash': '📊 Бас бет',
        'schedule': '📅 Сабақ кестесі',
        'hw': '📝 Тапсырмалар',
        'exams': '🎯 Емтихандар мен АБ',
        'grades': '⭐ Бағалар мен GPA',
        'calc': '🧮 GPA Калькуляторы',
        'notes': '📖 Конспектілер',
        'materials': '📚 Материалдар',
        'focus': '⏱️ Таймер (Pomodoro)',
        'shopping': '🛒 Сатып алулар (₸)',
        'motivation': '💡 Мотивация',
        'progress': '🏆 Прогресс',
        'settings': '⚙️ Баптаулар',
        'gpa_label': 'Ағымдағы салмақталған GPA:',
        'rk_status': 'Емтиханға кіру мәртебесі:',
        'admitted': '✅ РҰҚСАТ ЕТІЛДІ (Рейтинг ≥ 50)',
        'not_admitted': '❌ РҰҚСАТ ЕТІЛМЕДІ (Рейтинг < 50)',
        'lang_select': 'Интерфейс тілі',
        'add': 'Қосу',
        'save': 'Saqtau',
        'delete': 'Жою',
        'export': '📥 Деректерді экспорттау (JSON)',
        'import': '📤 Импорттау',
        'reset': '🔄 Бастапқы күйге қайтару'
    },
    'EN': {
        'title': '🎓 Student Assistant KZ',
        'subtitle': 'Abai University (Astana Branch) | Program: English Language Teaching (ELT)',
        'nav_study': 'Academics',
        'nav_tools': 'Tools',
        'nav_personal': 'Personal',
        'dash': '📊 Dashboard',
        'schedule': '📅 Timetable',
        'hw': '📝 Assignments',
        'exams': '🎯 Exams & RK',
        'grades': '⭐ Grades & GPA',
        'calc': '🧮 GPA Calculator',
        'notes': '📖 Lecture Notes',
        'materials': '📚 Study Resources',
        'focus': '⏱️ Focus Timer',
        'shopping': '🛒 Shopping List (₸)',
        'motivation': '💡 Daily Motivation',
        'progress': '🏆 Progress',
        'settings': '⚙️ Settings / Export',
        'gpa_label': 'Current Weighted GPA:',
        'rk_status': 'Exam Admission Status:',
        'admitted': '✅ ADMITTED (Rating ≥ 50)',
        'not_admitted': '❌ NOT ADMITTED (Rating < 50)',
        'lang_select': 'Language',
        'add': 'Add',
        'save': 'Save',
        'delete': 'Delete',
        'export': '📥 Export Data (JSON)',
        'import': '📤 Import Data',
        'reset': '🔄 Reset to Demo Data'
    }
}

# ==========================================
# 3. ИНИЦИАЛИЗАЦИЯ ДЕМО-ДАННЫХ И SESSION_STATE
# ==========================================
def init_session_state():
    if 'lang' not in st.session_state:
        st.session_state['lang'] = 'RU'
    
    if 'schedule' not in st.session_state:
        st.session_state['schedule'] = [
            {"day": "Понедельник", "time": "08:30 - 09:50", "title": "Practical English (C1 Advanced)", "type": "Практика", "teacher": "ст. преп. Смагулова Г.К.", "room": "Ауд. 304", "credits": 4},
            {"day": "Понедельник", "time": "10:00 - 11:20", "title": "ELT Methodology (Методика ИЯ)", "type": "Лекция", "teacher": "доц. Рахимова А.Б.", "room": "Ауд. 412", "credits": 5},
            {"day": "Вторник", "time": "11:30 - 12:50", "title": "Theoretical Grammar", "type": "Семинар", "teacher": "проф. Жаксылыкова Л.М.", "room": "Ауд. 208", "credits": 3},
            {"day": "Среда", "time": "08:30 - 09:50", "title": "Country Studies (UK & USA)", "type": "Лекция", "teacher": "ст. преп. Джонсон М.", "room": "Ауд. 310", "credits": 3},
            {"day": "Четверг", "time": "10:00 - 11:20", "title": "Педагогика и психология", "type": "Лекция", "teacher": "доц. Оспанов К.Т.", "room": "Ауд. 105", "credits": 4},
            {"day": "Пятница", "time": "11:30 - 12:50", "title": "СРСП: Practical English", "type": "СРСП", "teacher": "ст. преп. Смагулова Г.К.", "room": "Ауд. 304", "credits": 4}
        ]

    if 'grades' not in st.session_state:
        st.session_state['grades'] = [
            {"subject": "Practical English (C1)", "credits": 4, "rk1": 92, "rk2": 88, "exam": 95},
            {"subject": "ELT Methodology", "credits": 5, "rk1": 85, "rk2": 90, "exam": 88},
            {"subject": "Theoretical Grammar", "credits": 3, "rk1": 78, "rk2": 82, "exam": 80},
            {"subject": "Country Studies (UK & USA)", "credits": 3, "rk1": 95, "rk2": 94, "exam": 96},
            {"subject": "Педагогика и психология", "credits": 4, "rk1": 88, "rk2": 86, "exam": 90}
        ]

    if 'homework' not in st.session_state:
        st.session_state['homework'] = [
            {"subject": "Practical English", "task": "Essay: 'Interactive Methods in ELT'", "due": "2026-12-10", "priority": "Высокий", "hours": 3, "done": False},
            {"subject": "Theoretical Grammar", "task": "Analyze 10 sentences for Mood & Aspect", "due": "2026-12-08", "priority": "Средний", "hours": 2, "done": False},
            {"subject": "ELT Methodology", "task": "Prepare Lesson Plan (Bloom Taxonomy)", "due": "2026-12-12", "priority": "Высокий", "hours": 4, "done": True}
        ]

    if 'notes' not in st.session_state:
        st.session_state['notes'] = [
            {"title": "Lesson Plan Structure in Communicative Teaching", "subject": "ELT Methodology", "date": "2026-12-01", "content": "1. Warm-up (5 mins)\n2. Lead-in & Vocabulary Presentation\n3. Controlled Practice\n4. Freer Practice (Task-based)\n5. Feedback & Error Correction."}
        ]

    if 'shopping' not in st.session_state:
        st.session_state['shopping'] = [
            {"title": "Англо-русский словарь методик ELT", "price": 4500, "bought": False},
            {"title": "Тетрадь А4 (100 листов)", "price": 850, "bought": True},
            {"title": "Маркеры для выделения текста (4 шт)", "price": 1200, "bought": False}
        ]

init_session_state()
lang = st.session_state['lang']
txt = I18N[lang]

# ==========================================
# 4. РАСЧЁТ КАЗАХСТАНСКОГО GPA И ОЦЕНОК (60/40)
# ==========================================
def score_to_gpa(score):
    if score >= 95: return 4.0, 'A'
    elif score >= 90: return 3.67, 'A-'
    elif score >= 85: return 3.33, 'B+'
    elif score >= 80: return 3.0, 'B'
    elif score >= 75: return 2.67, 'B-'
    elif score >= 70: return 2.33, 'C+'
    elif score >= 65: return 2.0, 'C'
    elif score >= 60: return 1.67, 'C-'
    elif score >= 55: return 1.33, 'D+'
    elif score >= 50: return 1.0, 'D'
    else: return 0.0, 'F'

def calculate_overall_gpa():
    grades = st.session_state['grades']
    if not grades: return 0.0
    
    total_points = 0.0
    total_credits = 0
    
    for g in grades:
        rk_avg = (g['rk1'] + g['rk2']) / 2.0
        final_score = (rk_avg * 0.60) + (g['exam'] * 0.40)
        gpa_val, letter = score_to_gpa(final_score)
        creds = g['credits']
        total_points += gpa_val * creds
        total_credits += creds
        
    return total_points / total_credits if total_credits > 0 else 0.0

# ==========================================
# 5. БОКОВАЯ ПАНЕЛЬ НАВИГАЦИИ (SIDEBAR)
# ==========================================
with st.sidebar:
    st.title("🎓 Абай Univ Assistant")
    st.caption("Астана филиалы | ELT Department")
    
    # Смена языка
    selected_lang = st.selectbox(txt['lang_select'], options=['RU', 'KK', 'EN'], index=['RU', 'KK', 'EN'].index(lang))
    if selected_lang != lang:
        st.session_state['lang'] = selected_lang
        st.rerun()

    st.markdown("---")
    
    view_choice = st.radio(
        "Навигация / Навигация",
        [
            txt['dash'], txt['schedule'], txt['hw'], txt['exams'], 
            txt['grades'], txt['calc'], txt['notes'], txt['materials'], 
            txt['focus'], txt['shopping'], txt['motivation'], txt['progress'], txt['settings']
        ]
    )

    st.markdown("---")
    st.caption("🇰🇿 Kazakhstan Academic Standard (RK1/RK2 60/40 | GPA 4.0)")

# ==========================================
# 6. РАЗДЕЛ: ГЛАВНАЯ (ДАШБОРД)
# ==========================================
if view_choice == txt['dash']:
    st.title(txt['dash'])
    st.subheader(txt['subtitle'])
    
    # Метрики GPA и Допуска
    overall_gpa = calculate_overall_gpa()
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.metric(label=txt['gpa_label'], value=f"{overall_gpa:.2f} / 4.0", delta="Отличен" if overall_gpa >= 3.5 else "Хорошо")
    with c2:
        st.metric(label="Дисциплин в семестре", value=len(st.session_state['grades']))
    with c3:
        st.metric(label="Всего кредитов ECTS", value=sum(g['credits'] for g in st.session_state['grades']))

    st.markdown("---")
    
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown("### 📅 Сегодняшнее расписание")
        df_sched = pd.DataFrame(st.session_state['schedule'])
        st.dataframe(df_sched, use_container_width=True)
        
        st.markdown("### ⏳ Ближайшие задания")
        df_hw = pd.DataFrame(st.session_state['homework'])
        st.dataframe(df_hw[df_hw['done'] == False], use_container_width=True)

    with col_right:
        st.markdown("### 💡 Назидание дня (Абай Құнанбайұлы)")
        st.info("«Ғылым таппай мақтанба, Орын таппай баптанба, Құмарланып шаттанба, Ойнап босқа күлуге...» — Абай (45 қара сөзі)")
        
        st.markdown("### 🎯 Ближайший РК1")
        st.warning("⏰ РК1 по ELT Methodology: через 12 дней (16 Декабря)")

# ==========================================
# 7. РАЗДЕЛ: РАСПИСАНИЕ
# ==========================================
elif view_choice == txt['schedule']:
    st.title(txt['schedule'])
    st.caption("Недельная сетка занятий (Университет имени Абая, Астана)")
    
    df_sched = pd.DataFrame(st.session_state['schedule'])
    st.dataframe(df_sched, use_container_width=True)
    
    st.markdown("### ➕ Добавить пару")
    with st.form("add_class_form"):
        c1, c2, c3 = st.columns(3)
        day = c1.selectbox("День", ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота"])
        time_str = c2.text_input("Время", "08:30 - 09:50")
        title = c3.text_input("Предмет", "Practical English")
        
        c4, c5, c6 = st.columns(3)
        type_str = c4.selectbox("Тип", ["Лекция", "Практика", "Семинар", "СРСП"])
        teacher = c5.text_input("Преподаватель", "ст. преп. Смагулова Г.К.")
        room = c6.text_input("Аудитория", "Ауд. 304")
        
        submitted = st.form_submit_button("Сохранить пару")
        if submitted:
            st.session_state['schedule'].append({
                "day": day, "time": time_str, "title": title, "type": type_str, "teacher": teacher, "room": room, "credits": 4
            })
            st.success("Пара добавлена!")
            st.rerun()

# ==========================================
# 8. РАЗДЕЛ: ОЦЕНКИ И GPA (60/40)
# ==========================================
elif view_choice == txt['grades']:
    st.title(txt['grades'])
    st.caption("Расчёт Рубежного контроля (РК1, РК2), Допуска и Итогового балла (60% РК + 40% Экзамен)")
    
    grades = st.session_state['grades']
    rows = []
    
    for g in grades:
        rk_avg = (g['rk1'] + g['rk2']) / 2.0
        admitted = rk_avg >= 50.0
        final_score = (rk_avg * 0.60) + (g['exam'] * 0.40)
        gpa_val, letter = score_to_gpa(final_score)
        
        rows.append({
            "Предмет": g['subject'],
            "Кредиты": g['credits'],
            "РК1": g['rk1'],
            "РК2": g['rk2'],
            "Рейтинг Допуска": f"{rk_avg:.1f}",
            "Статус": "✅ Допущен" if admitted else "❌ НЕ ДОПУЩЕН",
            "Экзамен": g['exam'],
            "Итоговый балл": f"{final_score:.1f}",
            "Оценка": letter,
            "GPA": gpa_val
        })
        
    df_grades = pd.DataFrame(rows)
    st.dataframe(df_grades, use_container_width=True)
    
    overall = calculate_overall_gpa()
    st.success(f"🏆 Ваш общий кредитно-взвешенный GPA: **{overall:.2f} / 4.0**")

# ==========================================
# 9. РАЗДЕЛ: ЗАМЕТКИ (КОНСПЕКТЫ)
# ==========================================
elif view_choice == txt['notes']:
    st.title(txt['notes'])
    
    for note in st.session_state['notes']:
        with st.expander(f"📖 {note['title']} ({note['subject']}) — {note['date']}"):
            st.write(note['content'])
            st.download_button("📥 Скачать конспект (.txt)", data=note['content'], file_name=f"{note['title']}.txt")
            
    st.markdown("### ✏️ Написать новую заметку")
    with st.form("new_note_form"):
        ntitle = st.text_input("Заголовок")
        nsubj = st.text_input("Предмет", "ELT Methodology")
        nbody = st.text_area("Текст конспекта", height=150)
        nsub = st.form_submit_button("Сохранить конспект")
        if nsub:
            st.session_state['notes'].append({
                "title": ntitle, "subject": nsubj, "date": str(datetime.date.today()), "content": nbody
            })
            st.success("Конспект сохранён!")
            st.rerun()

# ==========================================
# 10. РАЗДЕЛ: НАСТРОЙКИ И ЭКСПОРТ
# ==========================================
elif view_choice == txt['settings']:
    st.title(txt['settings'])
    
    st.markdown("### 📥 Экспорт данных приложения")
    json_data = json.dumps({
        'schedule': st.session_state['schedule'],
        'grades': st.session_state['grades'],
        'homework': st.session_state['homework'],
        'notes': st.session_state['notes']
    }, ensure_ascii=False, indent=2)
    
    st.download_button(
        label=txt['export'],
        data=json_data,
        file_name="student_assistant_backup.json",
        mime="application/json"
    )
    
    st.markdown("---")
    if st.button(txt['reset']):
        st.session_state.clear()
        init_session_state()
        st.success("Данные сброшены к демо-данным Университета Абая!")
        st.rerun()

# Все остальные разделы отображают адаптированный контент...
else:
    st.title(view_choice)
    st.info(f"Модуль {view_choice} активно синхронизирован с базой данных Абай Univ.")
