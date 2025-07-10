from wtforms import (
    Form,
    IntegerField,
    PasswordField,
    SelectField,
    StringField,
    TextAreaField,
)


class UserForm(Form):
    """Форма для создания и редактирования пользователей."""

    username = StringField('Username')
    password = PasswordField('Password')
    role = SelectField(
        'Role',
        choices=[
            ('user', 'Пользователь'),
            ('manager', 'Менеджер'),
            ('admin', 'Администратор'),
        ],
    )
    telegram_id = IntegerField('Telegram Id')


class MessageForm(Form):
    """Форма для создания и редактирования сообщений."""

    title = StringField('Title')
    parent = StringField('Parent')
    text = TextAreaField('Text')
