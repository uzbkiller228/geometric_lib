# Geometric Lib

## Общее описание

**Geometric Lib** — учебная библиотека на языке Python для вычисления площади и периметра геометрических фигур.

Библиотека содержит функции для работы с кругом, квадратом, прямоугольником и треугольником.

## Структура проекта

```text
geometric_lib/
├── circle.py
├── square.py
├── rectangle.py
├── triangle.py
└── docs/
    └── README.md
```

## Описание функций

### Модуль circle.py

#### Функция `area(r)`

Вычисляет площадь круга.

**Параметр:**

- `r` — радиус круга.

**Формула:**

```text
S = π × r²
```

**Пример вызова:**

```python
from circle import area

result = area(5)
print(result)
```

#### Функция `perimeter(r)`

Вычисляет длину окружности.

**Параметр:**

- `r` — радиус круга.

**Формула:**

```text
P = 2 × π × r
```

**Пример вызова:**

```python
from circle import perimeter

result = perimeter(5)
print(result)
```

### Модуль square.py

#### Функция `area(a)`

Вычисляет площадь квадрата.

**Параметр:**

- `a` — длина стороны квадрата.

**Формула:**

```text
S = a²
```

**Пример вызова:**

```python
from square import area

result = area(4)
print(result)
```

#### Функция `perimeter(a)`

Вычисляет периметр квадрата.

**Параметр:**

- `a` — длина стороны квадрата.

**Формула:**

```text
P = 4 × a
```

**Пример вызова:**

```python
from square import perimeter

result = perimeter(4)
print(result)
```

### Модуль rectangle.py

#### Функция `area(a, b)`

Вычисляет площадь прямоугольника.

**Параметры:**

- `a` — длина прямоугольника;
- `b` — ширина прямоугольника.

**Формула:**

```text
S = a × b
```

**Пример вызова:**

```python
from rectangle import area

result = area(4, 5)
print(result)
```

**Результат:**

```text
20
```

#### Функция `perimeter(a, b)`

Вычисляет периметр прямоугольника.

**Параметры:**

- `a` — длина прямоугольника;
- `b` — ширина прямоугольника.

**Формула:**

```text
P = 2 × (a + b)
```

**Пример вызова:**

```python
from rectangle import perimeter

result = perimeter(4, 5)
print(result)
```

**Результат:**

```text
18
```

### Модуль triangle.py

#### Функция `area(a, h)`

Вычисляет площадь треугольника.

**Параметры:**

- `a` — длина основания треугольника;
- `h` — высота треугольника.

**Формула:**

```text
S = (a × h) / 2
```

**Пример вызова:**

```python
from triangle import area

result = area(6, 4)
print(result)
```

**Результат:**

```text
12
```

#### Функция `perimeter(a, b, c)`

Вычисляет периметр треугольника.

**Параметры:**

- `a` — длина первой стороны;
- `b` — длина второй стороны;
- `c` — длина третьей стороны.

**Формула:**

```text
P = a + b + c
```

**Пример вызова:**

```python
from triangle import perimeter

result = perimeter(3, 4, 5)
print(result)
```

**Результат:**

```text
12
```

## История изменений проекта

В таблице указаны хеши коммитов и соответствующие изменения проекта.

| Хеш коммита | Описание изменения |
|---|---|
| `b10ad95` | fix rectangle.py |
| `fa788c5` | add rectangle.py |
| `d078c8d` | (origin/main, origin/HEAD, main) L-03: Docs added |
| `8ba9aeb` |  L-03: Circle and square added |

