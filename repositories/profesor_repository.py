from models.profesor_model import Profesor, db

class ProfesorRepository:

    @staticmethod
    def listar():
        return Profesor.query.all()


    @staticmethod
    def obtener_por_id(id):

        return Profesor.query.get(id)


    @staticmethod
    def crear(data):

        nuevo = Profesor(
            nombre=data.get('nombre'),
            especialidad=data.get('especialidad')
        )

        db.session.add(nuevo)
        db.session.commit()

        return nuevo


    @staticmethod
    def actualizar(id, data):

        profesor = Profesor.query.get(id)

        if profesor:

            profesor.nombre = data.get('nombre')
            profesor.especialidad = data.get('especialidad')

            db.session.commit()

        return profesor


    @staticmethod
    def eliminar(id):

        profesor = Profesor.query.get(id)

        if profesor:

            db.session.delete(profesor)
            db.session.commit()

        return profesor