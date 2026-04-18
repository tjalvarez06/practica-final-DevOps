# Practica Final DevOps CI/CD con GitHub Actions

Aplicacion web minimalista en Python que responde:

```text
Hola mundo desde DevOps CI/CD con GitHub Actions
```

## Ejecutar localmente

```bash
python app.py
```

Luego abrir:

```text
http://localhost:8000
```

## Ejecutar pruebas

```bash
python -m unittest
```

## Ejecutar con Docker

```bash
docker build -t practica-final-devops .
docker run --rm -p 8000:8000 practica-final-devops
```

## CI/CD con GitHub Actions

El workflow en `.github/workflows/ci-cd.yml` hace lo siguiente en cada push a `main`:

1. Instala dependencias.
2. Ejecuta la prueba unitaria.
3. Construye y sube la imagen Docker a Docker Hub.
4. Dispara un deploy en Render usando un deploy hook.

El archivo `render.yaml` permite crear el servicio en Render como Blueprint usando Docker.

## Secrets necesarios en GitHub

Configurar estos secretos en el repositorio de GitHub:

| Secret | Descripcion |
| --- | --- |
| `DOCKERHUB_USERNAME` | Usuario de Docker Hub |
| `DOCKERHUB_TOKEN` | Token de acceso de Docker Hub |
| `RENDER_DEPLOY_HOOK_URL` | Deploy hook de Render |

## Pasos para publicar

1. Crear un repositorio publico en GitHub.
2. Subir este proyecto al repositorio.
3. Crear un repositorio en Docker Hub llamado `practica-final-devops`.
4. En GitHub, crear los secrets `DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN` y `RENDER_DEPLOY_HOOK_URL`.
5. En Render, crear un Web Service o Blueprint conectado al repositorio.
6. Hacer push a `main` para ejecutar el pipeline.

## URL de produccion

Cuando la aplicacion este desplegada, pegar aqui la URL publica:

```text
https://TU-APP.onrender.com
```
