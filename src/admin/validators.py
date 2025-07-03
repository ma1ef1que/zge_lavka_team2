from fastapi import HTTPException, Request


def validate_admin_change(request: Request) -> None:
    """Разрешает изменение пользователя только админу."""
    if request.session.get('role') != 'admin':
        raise HTTPException(
            status_code=403,
            detail=(
                'Только админ может изменять и добавлять пользователей'
            ),
        )


def validate_admin_delete(request: Request) -> None:
    """Разрешает удаление пользователя только админу."""
    if request.session.get('role') != 'admin':
        raise HTTPException(
            status_code=403,
            detail=(
                'Только админ может удалять пользователей'
            ),
        )
