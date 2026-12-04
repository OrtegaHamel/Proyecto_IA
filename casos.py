"""Casos de contrato HTTP para la API del Copiloto de YouTube."""


CASOS = [
    {
        "id": "V-01",
        "descripcion": "Consulta cubierta sobre títulos de YouTube",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "¿Qué caracteriza a un buen título para YouTube?"},
        "estado": 200,
        "contiene": "respuesta",
    },
    {
        "id": "V-02",
        "descripcion": "Consulta fuera del conocimiento disponible",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "¿Cuál es la capital de Islandia?"},
        "estado": 200,
        "contiene": "informacion suficiente",
    },
    {
        "id": "V-03",
        "descripcion": "Comprobación de disponibilidad de la API",
        "metodo": "GET",
        "ruta": "/salud",
        "estado": 200,
        "contiene": "ok",
    },
    {
        "id": "I-01",
        "descripcion": "Falta el campo obligatorio pregunta",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {},
        "estado": 422,
        "contiene": "entrada_invalida",
    },
    {
        "id": "I-02",
        "descripcion": "Pregunta demasiado corta",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "a"},
        "estado": 422,
        "contiene": "entrada_invalida",
    },
    {
        "id": "I-03",
        "descripcion": "Pregunta compuesta solo por espacios",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "   "},
        "estado": 422,
        "contiene": "entrada_invalida",
    },
    {
        "id": "I-04",
        "descripcion": "Pregunta supera el máximo de 500 caracteres",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "a" * 501},
        "estado": 422,
        "contiene": "entrada_invalida",
    },
    {
        "id": "I-05",
        "descripcion": "Pregunta con tipo de dato incorrecto",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": 123},
        "estado": 422,
        "contiene": "entrada_invalida",
    },
    {
        "id": "I-06",
        "descripcion": "Cuerpo que no contiene JSON válido",
        "metodo": "POST",
        "ruta": "/consultas",
        "contenido": '{"pregunta":',
        "estado": 422,
        "contiene": "entrada_invalida",
    },
    {
        "id": "I-07",
        "descripcion": "Cantidad de fragmentos inferior al mínimo permitido",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "¿Qué caracteriza a un buen título para YouTube?"},
        "params": {"k": 0},
        "estado": 422,
        "contiene": "entrada_invalida",
    },
    {
        "id": "I-08",
        "descripcion": "Método HTTP no permitido para consultas",
        "metodo": "GET",
        "ruta": "/consultas",
        "estado": 405,
        "contiene": "metodo_no_permitido",
    },
    {
        "id": "I-09",
        "descripcion": "Ruta que no existe",
        "metodo": "GET",
        "ruta": "/ruta-inexistente",
        "estado": 404,
        "contiene": "no_encontrado",
    },
]


def ejecutar_caso(cliente, caso):
    """Envía un caso con cualquier cliente que implemente request()."""
    argumentos = {}
    if "params" in caso:
        argumentos["params"] = caso["params"]
    if "contenido" in caso:
        argumentos["content"] = caso["contenido"]
        argumentos["headers"] = {"Content-Type": "application/json"}
    else:
        argumentos["json"] = caso.get("json")
    respuesta = cliente.request(caso["metodo"], caso["ruta"], **argumentos)
    texto = respuesta.text
    correcto = (
        respuesta.status_code == caso["estado"]
        and caso["contiene"] in texto
    )
    return correcto, respuesta.status_code, texto
