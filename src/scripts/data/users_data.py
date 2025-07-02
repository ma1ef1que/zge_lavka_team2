from src.models.user import UserRole

USERS_DATA = [
    # Администраторы
    {
        'telegram_id': 111111111,
        'username': 'super_admin',
        'role': UserRole.ADMIN,
        'password': 'superadmin123',
    },
    {
        'telegram_id': 123456789,
        'username': 'admin_user',
        'role': UserRole.ADMIN,
        'password': 'admin123',
    },
    # Менеджеры
    {
        'telegram_id': 222222222,
        'username': 'main_manager',
        'role': UserRole.MANAGER,
        'password': 'manager123',
    },
    {
        'telegram_id': 333333333,
        'username': 'hr_manager',
        'role': UserRole.MANAGER,
        'password': 'hr123456',
    },
    {
        'telegram_id': 444444444,
        'username': 'shift_manager',
        'role': UserRole.MANAGER,
        'password': 'shift123',
    },
    # Обычные пользователи
    {
        'telegram_id': 555555555,
        'username': 'ivan_worker',
        'role': UserRole.USER,
        'password': 'ivan123',
    },
    {
        'telegram_id': 666666666,
        'username': 'anna_worker',
        'role': UserRole.USER,
        'password': 'anna456',
    },
    {
        'telegram_id': 777777777,
        'username': 'sergey_worker',
        'role': UserRole.USER,
        'password': 'sergey789',
    },
    {
        'telegram_id': 888888888,
        'username': 'olga_worker',
        'role': UserRole.USER,
        'password': 'olga101112',
    },
    {
        'telegram_id': 999999999,
        'username': 'dmitry_worker',
        'role': UserRole.USER,
        'password': 'dmitry131415',
    },
]
