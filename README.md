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

## Secrets necesarios en GitHub

Configurar estos secretos en el repositorio de GitHub:

| Secret | Descripcion |
| --- | --- |
| `DOCKERHUB_USERNAME` | Usuario de Docker Hub |
| `DOCKERHUB_TOKEN` | Token de acceso de Docker Hub |
| `RENDER_DEPLOY_HOOK_URL` | Deploy hook de Render |

## URL de produccion

Cuando la aplicacion este desplegada, pegar aqui la URL publica:

```text
https://TU-APP.onrender.com
```
