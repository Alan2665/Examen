from models.horario_model import Horario, db

class HorarioRepository:

    @staticmethod
    def listar():
        return Horario.query.all()


    @staticmethod
    def obtener_por_id(id):

        return Horario.query.get(id)


    @staticmethod
    def crear(data):

        nuevo = Horario(
            materia=data.get('materia'),
            hora=data.get('hora'),
            profesor_id=data.get('profesor_id')
        )

        db.session.add(nuevo)
        db.session.commit()

        return nuevo


    @staticmethod
    def actualizar(id, data):

        horario = Horario.query.get(id)

        if horario:

            horario.materia = data.get('materia')
            horario.hora = data.get('hora')
            horario.profesor_id = data.get('profesor_id')

            db.session.commit()

        return horario


    @staticmethod
    def eliminar(id):

        horario = Horario.query.get(id)

        if horario:

            db.session.delete(horario)
            db.session.commit()

        return horario