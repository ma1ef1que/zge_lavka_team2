from wtforms import (
    Form,
    IntegerField,
    MultipleFileField,
    PasswordField,
    SelectField,
    StringField,
    TextAreaField,
    validators,
)

REQUIRED_FIELD = 'Обязательное поле'
NUMBER_TOO_LARGE = 'Число слишком большое.'
MAX_ID = 9223372036854775807


class UserForm(Form):
    """Форма для создания и редактирования пользователей."""

    username = StringField(
        'Имя',
        [
            validators.InputRequired(
                message=REQUIRED_FIELD,
            ),
        ],
    )
    password = PasswordField(
        'Пароль',
        [
            validators.InputRequired(
                message=REQUIRED_FIELD,
            ),
        ],
    )
    role = SelectField(
        'Роль',
        [validators.InputRequired(message=REQUIRED_FIELD)],
        choices=[
            ('user', 'Пользователь'),
            ('manager', 'Менеджер'),
            ('admin', 'Администратор'),
        ],
    )
    telegram_id = IntegerField(
        'Telegram Id',
        validators=[
            validators.InputRequired(message=REQUIRED_FIELD),
            validators.NumberRange(
                max=MAX_ID,
                message=NUMBER_TOO_LARGE,
            ),
        ],
    )


class MessageForm(Form):
    """Форма для создания и редактирования сообщений."""

    title = StringField(
        'Тема',
        [validators.InputRequired(message=REQUIRED_FIELD)],
    )
    text = TextAreaField(
        'Текст',
        [validators.InputRequired(message=REQUIRED_FIELD)],
    )
    images = MultipleFileField('Изображения (до 10 файлов)')
    parent_id = SelectField(
        'Родительское сообщение',
        coerce=int,
        choices=[(0, 'Нет родителя')],
        default=0,
        validate_choice=False,
    )
