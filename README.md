# cpp-project-template
Yet another C++ project template (mostly for personal usage, so decisions might be controversial) 

# Развертывание окружения для разработки

```shell
pre-commit install
```

# Code Quality

## Complexity

Взято по подобию [https://daniel.haxx.se/blog/2025/05/29/decomplexification/](curl) и считается с помощью [https://gitlab.com/pmccabe/pmccabe](pmccabe) (есть альтернативы вроде lizard, но pmccabe выглядит как наиболее зарекомендовавший себя временем и более надежный).

### Скрипт complexity.py

Расчитывает цикломатическую сложность функций из всех сорсов (*.cpp, *.c) и хедеров (*.hpp, *.h), входящих в репозиторий и сохраняет csv с результатами в файл.

### Скрипт complexity-warn.py

Принимает на вход файл с результатами расчетов цикломатической сложности от complexity.py и максимальную допустимую цикломатическую сложность, после чего выводит ошибку, если сложность хоть одной функции выше допустимой.

### Скрипт complexity-ci.sh

Вызывает complexity.py, после чего вызывает complexity-warn.py (результат complexity.py сохраняется в build/complexity.sh).