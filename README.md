
# DocuGestión

## Proyecto DevOps - Unidad 2

**Descripción:** Aplicación web para consultar un catálogo simulado de documentos administrativos, desarrollada mediante una arquitectura de frontend y API, utilizando Docker y automatización con GitHub Actions.

## 1. Objetivo del proyecto

Implementar una solución reproducible que permita consultar documentos administrativos y sus categorías, verificar el estado de la API y automatizar las pruebas y validaciones mediante un pipeline de integración continua.

## 2. Arquitectura del sistema

El proyecto está compuesto por dos servicios principales:

- **Frontend:** utiliza Nginx con la imagen nginx:alpine y permite acceder a la aplicación desde http://localhost:8080.
- **API:** desarrollada con Python y Flask. Proporciona los datos del catálogo y el estado del servicio mediante los endpoints correspondientes.

La comunicación entre ambos servicios se realiza mediante una red interna de Docker Compose. Nginx utiliza el nombre del servicio `api` para comunicarse con Flask.

## 3. Estructura del proyecto

```text
s6-proyecto-devops/
├── .github/
│   └── workflows/
│       └── ci-pipeline.yml
├── .vscode/
├── api/
│   ├── src/
│   │   └── app.py
│   ├── tests/
│   │   └── test_app.py
│   ├── Dockerfile
│   └── requirements.txt
├── config/
├── evidencias/
├── frontend/
│   ├── src/
│   │   └── index.html
│   ├── Dockerfile
│   └── nginx.conf
├── .env.example
├── .gitignore
├── compose.yaml
└── README.md
```

## 4. Requisitos previos

Para ejecutar el proyecto se necesita:

- Docker Desktop.
- Docker Compose.
- Git.
- Navegador web.

## 5. Configuración y ejecución

### Paso 1: clonar el repositorio

```bash
git clone https://github.com/yonny163-coder/s6-proyecto-devops.git
cd s6-proyecto-devops
```

### Paso 2: configurar variables de entorno

El archivo `.env.example` contiene la configuración de ejemplo.

En PowerShell se puede crear el archivo local `.env` mediante:

```powershell
Copy-Item .env.example .env
```

### Paso 3: validar Docker Compose

```bash
docker compose config
```

### Paso 4: construir las imágenes

```bash
docker compose build
```

### Paso 5: iniciar los servicios

```bash
docker compose up -d
```

### Paso 6: comprobar el estado

```bash
docker compose ps
```

### Paso 7: acceder a la aplicación

Abrir en el navegador:

http://localhost:8080

## 6. Endpoints de la API

| Endpoint | Descripción |
|---|---|
| `/health` | Comprueba el estado de la API. |
| `/api/documentos` | Entrega el catálogo de documentos administrativos. |

La API se encuentra disponible internamente en el puerto 5000 y no se expone directamente al host.

## 7. Pruebas automatizadas

El proyecto utiliza pytest para comprobar el funcionamiento de la API.

Para ejecutar las pruebas localmente:

```powershell
.\.venv\Scripts\python.exe -m pytest api\tests -v
```

Se implementaron tres pruebas:

1. Comprobación del endpoint `/health`.
2. Verificación de la entrega del catálogo de documentos.
3. Validación de las categorías de los documentos.

**Resultado obtenido:** 3 pruebas aprobadas.

## 8. Integración continua con GitHub Actions

El archivo `.github/workflows/ci-pipeline.yml` automatiza las siguientes actividades:

- Descarga del código del repositorio.
- Configuración de Python.
- Instalación de dependencias.
- Ejecución de pruebas automáticas.
- Validación de Docker Compose.
- Construcción de imágenes Docker.
- Despliegue simulado.
- Comprobación de los endpoints.
- Detención de los servicios.

El flujo se ejecuta automáticamente cuando se realizan cambios mediante `push` o `pull_request` hacia la rama `main`.

## 9. Detención de los servicios

Para detener y eliminar los contenedores y la red del proyecto se utiliza:

```bash
docker compose down
```

## 10. Seguridad y buenas prácticas

- Se utiliza un archivo `.gitignore` para excluir archivos temporales y configuraciones privadas.
- El archivo `.env` no se publica en GitHub.
- Se mantiene disponible `.env.example` como plantilla.
- La API utiliza un usuario sin privilegios de administrador dentro del contenedor.
- La API no publica directamente su puerto al equipo anfitrión.
- Se utiliza una red interna para la comunicación entre los servicios.

## 11. Resultados

Durante la implementación se logró ejecutar la aplicación mediante Docker Compose, comprobar la comunicación entre frontend y API, validar los endpoints y ejecutar satisfactoriamente el pipeline de GitHub Actions.

Las pruebas automatizadas finalizaron con tres resultados aprobados y el flujo de integración continua terminó correctamente.

## 12. Repositorio

https://github.com/yonny163-coder/s6-proyecto-devops

**Proyecto académico DevOps - Unidad 2.**
