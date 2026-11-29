# План: подготовка за изпит ASP.NET (Fundamentals + Advanced)

Източник: презентациите в `.github/ASP.NET Fundamantals/` и `.github/ASP.NET Advanced/` (локални, не се публикуват).

## Какво се прави за всяка тема

1. Извличане на текста от PDF-а (`pdftotext -enc UTF-8`).
2. **Въпроси**: `moodle/ASPNET-<код>-<тема>.json` е спецификацията, източникът на истината. От нея `python moodle_xml.py <spec>` прави `.xml` до нея.
   - Въпросите са `multichoice` с 4 отговора и един верен, за да влизат и в играта „Стани Отличник“.
   - `generalfeedback` е краткото обяснение, което водещият прочита след отговора.
   - `feedback[]` към отговорите (по избор) обяснява защо даден грешен отговор е грешен.
3. **Кратки обяснения на темата**: раздел в `moodle/ASPNET-подготовка.md`.
4. Запис в `quizzes/manifest.json` (`"file": "../moodle/ASPNET-....xml"`), за да се появи като категория в играта.
5. Отметка в таблицата долу.

## Напредък

| Код | Тема | Въпроси | Обяснения | В играта |
|-----|------|:------:|:--------:|:-------:|
| F00 | Course Introduction | — | — | — | (само организация на курса – без изпитно съдържание)
| F01 | Internet Explained, HTTP Protocol | ✅ | ✅ | ✅ |
| F02 | Git and Documentation | ✅ | ✅ | ✅ |
| F03 | ASP.NET Core MVC Introduction | ✅ | ✅ | ✅ |
| F04 | Controllers and Routing | ✅ | ✅ | ✅ |
| F05 | Razor Views and Layouts | ✅ | ✅ | ✅ |
| F06 | Model Binding and Validation | ✅ | ✅ | ✅ |
| F06b | Services, Layers, Asynchronous Processing | ✅ | ✅ | ✅ |
| F07 | URLs and Views | ✅ | ✅ | ✅ |
| F08 | ASP.NET Identity | ✅ | ✅ | ✅ |
| A01 | Project Architecture | ✅ | ✅ | ✅ |
| A01b | Routing and Binding, Views, DI and Services | ✅ | ✅ | ✅ |
| A03 | Application Flow and Middleware | ✅ | ✅ | ✅ |
| A05 | Web API | ✅ | ✅ | ✅ |
| A06 | Web Application Security | ✅ | ✅ | ✅ |
| A08 | Advanced Identity | ✅ | ✅ | ✅ |
| A11 | Testing | ✅ | ✅ | ✅ |
| A12 | Advanced Topics | ✅ | ✅ | ✅ |
| A14 | SignalR | ✅ | ✅ | ✅ |
| A15 | Azure Deployment and CI | ✅ | ✅ | ✅ |

## Нови функционалности на играта „Стани Отличник“ (`stani-bogat.html`)

- **Moodle XML като източник на въпроси.** Освен Aiken файлове (`.aiken`), в `manifest.json` може да се посочи и Moodle XML (`.xml`). Форматът се разпознава по разширението или по съдържанието (`<?xml` / `<quiz>`). Пътят е спрямо `quizzes/`, така че `../moodle/X.xml` чете направо банките, генерирани от `moodle_xml.py`.
- **Кои въпроси влизат.** Въпроси `multichoice` с един верен и поне 4 отговора. При повече от 4 отговора остават верният и 3 случайни грешни. Пропускат се `truefalse`, `matching`, `gapselect`, `shortanswer`, въпросите с няколко верни отговора и тези с картинки. HTML форматирането се маха и се показва само текстът.
- **Водещият обяснява.** След разкриване на отговора под въпроса се появява балон „🎙️ Водещият:“. В него има:
  - реакция: „Точно така…“ или „Уви, не е B. Верният отговор е C: „…““;
  - обратната връзка към избрания отговор (`<answer><feedback>`), ако има такава;
  - при грешка и обратната връзка към верния отговор;
  - 💡 общото обяснение на въпроса (`generalfeedback`).

  Играта продължава с бутон („Следващ въпрос“ / „Финал!“ / „Към резултата“), Enter или интервал. Така има време обяснението да се прочете. Въпроси без обратна връзка (например всички Aiken) продължават автоматично след 1,8 секунди, както досега.

## Статус (29.11.2026)

Всички 19 теми са готови: **235 въпроса** с обяснения в 19 банки (`ASPNET-*.xml`) и кратки обяснения по темите в `ASPNET-подготовка.md`.

- **Игра:** `python -m http.server`, отвори `Lessons/Quizzes/IT/stani-bogat.html` и избери една или няколко категории „ASP.NET …“.
- **Moodle:** Банка с въпроси → Импортиране → формат Moodle XML → `ASPNET-<код>-*.xml`. Категориите се създават автоматично, с подкатегории по подтеми.
- **Промяна на въпрос:** редактирай `.json` спецификацията → `python moodle_xml.py "Lessons/Quizzes/IT/moodle/ASPNET-....json"` (или `--all`). Не редактирай `.xml` на ръка.
