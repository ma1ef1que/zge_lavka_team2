from wtforms import (
    Form,
    IntegerField,
    MultipleFileField,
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
    text = TextAreaField('Text')
    images = MultipleFileField('Изображения (до 10 файлов)')
    parent_id = SelectField(
        'Родительское сообщение',
        coerce=int,
        choices=[],
        default=0,
        validate_choice=False,
    )
