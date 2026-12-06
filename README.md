# Прогноз почасовой нагрузки сети электроснабжения (Вариант 6)

Репозиторий итогового проекта по дисциплине «Инжиниринг компьютерных систем на основе искусственного интеллекта».

## Быстрый запуск одной командой
```bash
docker-compose up --build
```
После запуска API доступен по адресу `http://localhost:8000`, документация Swagger — `http://localhost:8000/docs`.

## Локальный запуск конвейера
```bash
pip install -r requirements.txt
python src/data_check.py
python src/train.py
python src/evaluate.py
python src/gate2.py reports/metrics.json
pytest -q
```
