from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Profesor(db.Model):

    __tablename__ = 'profesores'

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    especialidad = db.Column(db.String(100), nullable=False)

    horarios = db.relationship(
        'Horario',
        backref='profesor',
        lazy=True
    )

    def to_dict(self):

        return {
            'id': self.id,
            'nombre': self.nombre,
            'especialidad': self.especialidad
        }