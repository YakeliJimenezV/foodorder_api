#  FoodOrder API

API REST desarrollada con Django y Django REST Framework para la gestión de pedidos y platos de un restaurante. El sistema permite realizar operaciones CRUD completas mediante endpoints, incluyendo la creación, edición, eliminación y búsqueda de pedidos, además de la relación entre pedidos y platos mediante una relación ManyToMany.

---

#  Tecnologías utilizadas

- Python
- Django
- Django REST Framework
- SQLite
- Thunder Client

---

#  Estructura del Proyecto

- Platos
- Pedidos
- Relación entre pedidos y platos
- CRUD completo mediante API REST

---

#  Instalación del Proyecto

## Instalación de Django y Django REST Framework

![Instalación Django](docs/instalacion-django.png)

---

#  Evidencias de Funcionamiento

##  Crear Plato

Se utiliza el método POST para registrar un nuevo plato en el sistema.

![Crear Plato](docs/crear-plato.png)

---

##  Crear Pedido

Se utiliza el método POST para registrar un nuevo pedido relacionado a uno o más platos.

![Crear Pedido](docs/crear-pedido.png)

---

##  Relación entre Pedidos y Platos

Se utiliza el método GET para visualizar los pedidos junto con sus platos asociados.

![Método GET](docs/metodo-get.png)

---

##  Método PATCH

Se utiliza PATCH para actualizar información de un pedido, como su estado.

![Método PATCH](docs/metodo-patch.png)

---

##  Método DELETE

Se utiliza DELETE para eliminar un pedido existente.

![Método DELETE](docs/metodo-delete.png)

---

##  Búsqueda por Estado

Se utiliza el parámetro search para filtrar pedidos por su estado.

![Búsqueda Estado](docs/busqueda-estado.png)

---

# 🔗 Endpoints Principales

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /api/platos/ | Listar platos |
| POST | /api/platos/ | Crear plato |
| GET | /api/pedidos/ | Listar pedidos |
| POST | /api/pedidos/ | Crear pedido |
| PATCH | /api/pedidos/id/ | Editar pedido |
| DELETE | /api/pedidos/id/ | Eliminar pedido |

---

# 👨‍💻 Autor

Yakeli Jiménez Villalobos 