# Теория автоматов и формальных языков

Курсовой проект и справочники по теории для VII семестра МАИ.

- [Курсовой проект, части 1–3](coursework/kursovaya.tex). В первой части разобраны регулярное выражение и конечные автоматы, во второй — контекстно-свободная грамматика и магазинный автомат. В [третьей части](coursework/part3.tex) для языка этой грамматики построен LL(1)-анализатор.
- [Справочник, часть 1](theory/teoriya-part1.tex). Регулярные языки, грамматики, конечные автоматы и лемма о накачке. Исходник восстановлен из PDF с сохранением разбиения на страницы. Для правок в нём используются координаты строк, формул и рисунков.
- [Справочник, часть 2](theory/teoriya-part2.tex). Контекстно-свободные грамматики, нормальные формы и магазинные автоматы.
- [Справочник, часть 3](theory/teoriya-part3.tex). Предсказывающий LL(1)-анализ, множества FIRST и FOLLOW, вопросы для защиты.
- [Программы из курсовой](coursework/src/). `ka.py` реализует конечный автомат, `pda.py` — магазинный автомат, `ll1.py` — LL(1)-анализатор. Пример трассировки — `python3 coursework/src/ll1.py ulll --trace`.

## Материалы из учебных чатов

### Задания и оформление

- [Уточнённое задание на курсовой проект](materials/assignments/coursework-requirements.pdf).
- [План практических работ 1–4 с примерами](materials/assignments/practical-work-plan.pdf).
- [28 вариантов КС-грамматик для части 2](materials/assignments/grammar-variants.pdf).
- [Эскиз оформления второй части курсового проекта](materials/assignments/coursework-part2-layout.pdf).

### Лекции

- [Лекция 9. Теория формальных грамматик](materials/lectures/formal-grammars.pdf).
- [Лекция 23 октября. Приведённые и неоднозначные КС-грамматики](materials/lectures/context-free-grammars-23-oct.pdf).
- [Элементы теории трансляции](materials/lectures/translation-theory.pdf).

### Теория и алгоритмы

- [Примеры паттерн-моделей регулярных языков](materials/theory/regular-expression-examples.pdf), [синтаксис регулярных выражений](materials/theory/regular-expression-syntax.pdf) и [справка по C# Regex](materials/theory/regular-expressions-csharp.pdf).
- [Преобразование НКА в ДКА](materials/theory/nfa-to-dfa.pdf) и [лемма о накачке](materials/theory/pumping-lemma.pdf).
- [Алгоритмы для КС-грамматик](materials/theory/context-free-grammar-algorithms.pdf). [Оригинал в библиотеке ЮФУ](https://hub.sfedu.ru/storage/1/870152/eebad569-47c2-4942-a9db-f629a9846351/).
- [Магазинные автоматы. Глава 5](materials/theory/pushdown-automata-ch5.pdf).
- [Конспект алгоритмов по всем частям курсового проекта](materials/theory/grammar-and-parsing-algorithms.pdf).

### Синтаксический разбор

- [LL(k)-грамматики](materials/parsing/ll-k.pdf) и [LR(k)-анализатор](materials/parsing/lr-k.pdf).
- [Пример построения LL- и LR-анализаторов](materials/parsing/ll-lr-worked-example.pdf). Управляющие таблицы и разбор входных цепочек.

### Учебники

- В. А. Соколов. «Введение в теорию формальных языков». ЯрГУ, 2014. [PDF в библиотеке ЯрГУ](http://www.lib.uniyar.ac.ru/edocs/iuni/20140406.pdf).
- [«Теория автоматов и формальных языков»](https://djvu.online/file/20CkMDW5pgFtx). Учебник из загрузок чата с упражнениями, вариантами и примером выполнения курсовой.
- А. Ахо, М. Лам, Р. Сети, Д. Ульман. «Компиляторы. Принципы, технологии и инструментарий». [Библиографическая карточка второго издания](https://rusist.info/book/1235360).

## Сборка PDF

Понадобятся актуальный TeX Live с XeLaTeX, `latexmk` и `minted` 3, шрифты Liberation, Python 3 и GNU Make.

```sh
make pdf
```

Файлы появятся в `build/`. В GitHub Actions их можно скачать в артефакте `pdf` запуска [XeLaTeX PDFs](https://github.com/oryce/mai-sm-7-sem/actions/workflows/pdf.yml).
