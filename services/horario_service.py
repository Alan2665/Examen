from repositories.horario_repository import HorarioRepository

class HorarioService:

    @staticmethod
    def listar_horarios():
        return HorarioRepository.obtener_todos()

    @staticmethod
    def obtener_horario(id):
        return HorarioRepository.obtener_por_id(id)

    @staticmethod
    def crear_horario(data):
        return HorarioRepository.crear(data)

    @staticmethod
    def actualizar_horario(id, data):
        return HorarioRepository.actualizar(id, data)

    @staticmethod
    def eliminar_horario(id):
        return HorarioRepository.eliminar(id)