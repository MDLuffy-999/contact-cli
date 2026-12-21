# Запускать из корня проекта
python main.py -i data/input.json -o data/output.json -m process --category работа
python main.py -i data/input.json -o data/output.json -m analyze --search "Иван"
python main.py -i data/input.json -o data/output.json -m stats --domain example.com
python main.py -i data/input.json -o data/output.csv -m process -v