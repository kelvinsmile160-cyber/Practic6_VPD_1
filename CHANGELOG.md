# Changelog

## [1.1.0] - 2026-12-09
### Changed
- Рефакторинг: общие функции ввода `read_int` и `read_positive_int` вместо повторяющихся блоков `try/except`.
- Функции переименованы по смыслу: `func_4` → `sum_odd_index_elements`, `func_6` → `print_row_col_sums`, `func_9` → `sum_above_main_diagonal`, `func_11` → `count_negatives_below_main_diagonal`, `func_19` → `swap_first_last_columns`.
- Единое сообщение об отсутствии массива (`MSG_NO_MATRIX`), удалён неиспользуемый импорт `sys`.

### Fixed
- Меню функций: латинская `d` запускала пункт «г» вместо «д», из-за чего обмен столбцов был доступен только с кириллической `д`. Теперь пункты меню описаны в таблице `FUNCTION_ITEMS`, у каждого есть кириллический и латинский ключ (a–f).

### Added
- Ограничение размера массива (`MAX_SIZE = 20`).
- Корректный выход по Ctrl+C / Ctrl+D без трассировки ошибки.

## [1.0.1] - 2026-12-08
### Added
- Полное описание проекта и инструкции запуска в `README.md`.
- Файлы `LICENSE` (MIT), `.gitignore` и `CHANGELOG.md`.
- Связь локального репозитория с удалённым репозиторием GitHub (`Practic6_VPD_1`).

## [1.0.0] - Практическая работа №4
### Added
- Реализованы ввод размеров и создание матрицы (`input_size`, `create_matrix`, `print_matrix`).
- Реализованы функции варианта 16 (`func_4`, `func_6`, `func_9`, `func_11`, `func_19`).
- Добавлено консольное меню (`main`, `functions_menu`).
