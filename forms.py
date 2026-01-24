from wtforms  import Form
from wtforms import StringField, PasswordField, BooleanField, SubmitField, EmailField, BooleanField, IntegerField
from wtforms import validators

# Define a user form este es mi formulario
class UserForm(Form):
    matricula = IntegerField('Matricula', [validators.DataRequired("La matricula es requerida")])
    nombre= StringField('Nombre', [validators.DataRequired("El nombre es requerido")])
    apellido= StringField('Apellido', [validators.DataRequired("El apellido es requerido")])
    correo = EmailField('Correo', [validators.Email(message="Ingrese el correo correctamente")])