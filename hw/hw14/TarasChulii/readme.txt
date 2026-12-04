# Щоб запустити всі тести, що знаходяться в папці tests

python.exe -m pytest --tb=no -v

# --tb=no - Повністю приховує traceback
# --tb=no -v - Показує назви тестів + їх статус без traceback

# Щоб запусти окремий тест

# python.exe -m pytest .\tests\<test_name>.py --tb=no -v  

# Для прикладу

python.exe -m pytest .\tests\test_functions.py --tb=no -v  
