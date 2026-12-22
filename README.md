# Puerto Rico News Monitor

1. Crea un repositorio en GitHub y sube todo el contenido de esta carpeta, incluyendo `.github/workflows/monitor.yml`.
2. En Settings > Actions > General permite permisos de escritura para workflows si la politica del repositorio lo permite.
3. En Settings > Pages selecciona Deploy from a branch, main, / (root).
4. En Actions > Actualizar noticias > Run workflow ejecuta la primera recoleccion.
5. Abre la URL que GitHub Pages indica en Settings > Pages.

El recolector consulta Google News RSS por dominio cada 15 minutos (GitHub puede retrasar las ejecuciones). No es una conexion directa a las redacciones ni garantiza cobertura completa. Los enlaces de Google News redirigen a los articulos. Las redes sociales no estan conectadas. Las fuentes sin resultados o con errores se identifican en el panel. Para uso local: `python collect.py` y `python -m http.server 8000`, luego abre http://localhost:8000. No se requieren dependencias externas de Python.
