# HW6 — статический анализ и CI

## Локальный запуск

Для повторения проверки нужны Python 3.12 и Java 25 в `PATH`. Запускайте команды из корня проекта.

```bash
python -m venv .venv
```

Активируйте окружение через `.venv\Scripts\Activate.ps1` в PowerShell или `source .venv/bin/activate` в Bash.

```bash
python -m pip install -r requirements-dev.txt
python scripts/check.py
```

Команда выполняет анализаторы и `pytest` в порядке из задания. Консольный вывод и коды возврата записываются в `static-analysis.md`. Системные тесты запускают приложенный Java-сервер автоматически.

## Отчёт

- [Аналитическая часть](docs/report.md)
- [Вывод до исправлений](docs/before.md)
- [Вывод итогового локального запуска](docs/after.md)
- [Дополнительный анализ тестов](docs/tests-analysis.md)

GitHub Actions запускает проверки при push и pull request. После успешного запуска отчёт доступен в сводке задачи и в артефакте `static-analysis`.
