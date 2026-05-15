from models.profesor_model import db

class Horario(db.Model):

    __tablename__ = 'horarios'

    id = db.Column(db.Integer, primary_key=True)

    materia = db.Column(db.String(100), nullable=False)

    hora = db.Column(db.String(50), nullable=False)

    profesor_id = db.Column(
        db.Integer,
        db.ForeignKey('profesores.id'),
        nullable=False
    )

    def to_dict(self):

        return {
            'id': self.id,
            'materia': self.materia,
            'hora': self.hora,
            'profesor_id': self.profesor_id
        }