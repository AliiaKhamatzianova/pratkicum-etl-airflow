# Задание 1: фикстура с датой теста
@pytest.fixture(scope='class')
def test_date():
    """Возвращает дату для тестов."""
    return '2024-09-01'