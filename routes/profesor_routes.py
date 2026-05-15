from flask import Blueprint, request, jsonify
from repositories.profesor_repository import ProfesorRepository

profesor_bp = Blueprint('profesor_bp', __name__)

# GET TODOS
@profesor_bp.route('/profesores', methods=['GET'])
def listar_profesores():

    profesores = ProfesorRepository.listar()

    return jsonify([p.to_dict() for p in profesores])


# GET POR ID
@profesor_bp.route('/profesores/<int:id>', methods=['GET'])
def obtener_profesor(id):

    profesor = ProfesorRepository.obtener_por_id(id)

    if not profesor:
        return jsonify({
            'mensaje': 'Profesor no encontrado'
        }), 404

    return jsonify(profesor.to_dict())


# POST
@profesor_bp.route('/profesores', methods=['POST'])
def crear_profesor():

    data = request.json

    nuevo = ProfesorRepository.crear(data)

    return jsonify(nuevo.to_dict()), 201


# PUT
@profesor_bp.route('/profesores/<int:id>', methods=['PUT'])
def actualizar_profesor(id):

    data = request.json

    profesor = ProfesorRepository.actualizar(id, data)

    if not profesor:
        return jsonify({
            'mensaje': 'Profesor no encontrado'
        }), 404

    return jsonify({
        'mensaje': 'Profesor actualizado',
        'profesor': profesor.to_dict()
    })


# DELETE
@profesor_bp.route('/profesores/<int:id>', methods=['DELETE'])
def eliminar_profesor(id):

    profesor = ProfesorRepository.eliminar(id)

    if not profesor:
        return jsonify({
            'mensaje': 'Profesor no encontrado'
        }), 404

    return jsonify({
        'mensaje': 'Profesor eliminado'
    })