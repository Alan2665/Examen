from flask import Blueprint, request, jsonify
from repositories.horario_repository import HorarioRepository

horario_bp = Blueprint('horario_bp', __name__)

# GET TODOS
@horario_bp.route('/horarios', methods=['GET'])
def listar_horarios():

    horarios = HorarioRepository.listar()

    return jsonify([h.to_dict() for h in horarios])


# GET POR ID
@horario_bp.route('/horarios/<int:id>', methods=['GET'])
def obtener_horario(id):

    horario = HorarioRepository.obtener_por_id(id)

    if not horario:
        return jsonify({
            'mensaje': 'Horario no encontrado'
        }), 404

    return jsonify(horario.to_dict())


# POST
@horario_bp.route('/horarios', methods=['POST'])
def crear_horario():

    data = request.json

    nuevo = HorarioRepository.crear(data)

    return jsonify(nuevo.to_dict()), 201


# PUT
@horario_bp.route('/horarios/<int:id>', methods=['PUT'])
def actualizar_horario(id):

    data = request.json

    horario = HorarioRepository.actualizar(id, data)

    if not horario:
        return jsonify({
            'mensaje': 'Horario no encontrado'
        }), 404

    return jsonify({
        'mensaje': 'Horario actualizado',
        'horario': horario.to_dict()
    })


# DELETE
@horario_bp.route('/horarios/<int:id>', methods=['DELETE'])
def eliminar_horario(id):

    horario = HorarioRepository.eliminar(id)

    if not horario:
        return jsonify({
            'mensaje': 'Horario no encontrado'
        }), 404

    return jsonify({
        'mensaje': 'Horario eliminado'
    })