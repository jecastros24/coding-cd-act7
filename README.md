# Actividad 7. Taller 1: Creación de un web service en la nube

| Campo | Detalle |
|---|---|
| **Asignatura** | COMPUTACIÓN DISTRIBUIDA Y FRAMEWORKS PARA DESARROLLO DE APLICACIONES INTELIGENTES-750136-01-202608041 |
| **Programa académico** | Maestria CODING |
| **Estudiante** | Julian Enrique Castro Segura |
| **Código** | 2570602-2724 |

---

## Descripción de la actividad

Como parte del **laboratorio o taller No. 1** de la asignatura **Computación Distribuida y Frameworks para Desarrollo de Aplicaciones Inteligentes**, desarrollé un web service básico en Python utilizando el microframework **Flask**, lo empaqueté en un contenedor con **Docker** y lo desplegué en la nube pública de **Amazon Web Services (AWS)** para que quedara accesible desde cualquier lugar a través de una URL pública.

El servicio permite consultar el comportamiento histórico de una acción del mercado (ticker **GOOGL** de Google) para un rango de fechas elegido por el usuario. A través de un formulario web con dos selectores de fecha (*datepicker*) y un botón de consulta, el usuario define la fecha inicial y la fecha final; el servicio consume los datos de **Yahoo Finance** mediante la librería `yfinance`, calcula y presenta la información en una tabla HTML amigable, conservando el encabezado institucional de la Universidad del Valle, la fecha consultada y la fecha de ejecución de la consulta.

### Lo que logré

- **Desarrollo:** Creé un web service en Python con Flask que expone la funcionalidad de consulta de datos bursátiles a través de HTTP (`GET /`), con una interfaz web responsiva que incluye formulario de fechas, validación de datos y presentación tabular.
- **Contenerización:** Empaqueté la aplicación, sus dependencias y su configuración en una imagen Docker reproducible, aislada y portable, definida en el archivo `Dockerfile`.
- **Despliegue:** Desplegué el contenedor en la nube pública de AWS, dejando el servicio disponible mediante una URL pública para su demostración.

---

## Resumen de lo realizado

### Contenerización con Docker

La aplicación se empaquetó en una imagen Docker construida sobre la imagen oficial `python:3.11.3-bullseye`. El `Dockerfile`:

- Define el directorio de trabajo (`WORKDIR /work`).
- Copia e instala las dependencias declaradas en `requirements.txt` (`flask` y `yfinance`) mediante `pip install -r requirements.txt`.
- Copia el código fuente, las plantillas y los archivos estáticos de la aplicación.
- Expone el puerto `5000` (`EXPOSE 5000`).
- Ejecuta el servidor con `CMD ["python3", "app.py"]`.

Construcción y ejecución local:

```bash
docker image build -t stock-market:2.0 .
docker container run --rm --name stock-market -p 5000:5000 stock-market:2.0
```

El servicio queda disponible en `http://localhost:5000`.

### Descripción técnica de la lógica del programa

La aplicación se compone de:

- **`read_value_yf.py`**: módulo responsable de la lógica de datos. Usa `yfinance` para descargar los precios históricos del ticker entre una fecha inicial (`sd`) y una fecha final (`ed`) mediante `get_stock_data(sd, stock, ed)`, que retorna un `DataFrame` de **pandas**. Incluye además `test()` como consulta por defecto para `GOOGL` desde `2020-01-01`, y una ejecución por línea de comandos que acepta el ticker como argumento.
- **`app.py`**: aplicación Flask. Define la ruta `GET /`, lee los parámetros `start_date` y `end_date` enviados desde el formulario (`request.args`), valida el formato ISO y que la fecha inicial no sea posterior a la final, invoca `read_value_yf.get_stock_data(...)`, convierte el `DataFrame` a tabla HTML con `to_html(...)` y renderiza la plantilla `templates/index.html`. Registra la fecha/hora de ejecución de la consulta.
- **`templates/index.html`**: plantilla HTML con el encabezado institucional centrado, el formulario de fechas, la tarjeta de metadatos (fecha de consulta y fecha de ejecución) y la tabla de resultados.
- **`static/style.css`**: hoja de estilos que define la apariencia de la interfaz (tipografía, colores institucionales, formulario, alertas, metadatos y tabla responsive).

**Tecnologías utilizadas:** Python 3.11, Flask, yfinance, pandas, HTML5, CSS3 y Docker.

**Servicios utilizados:** Yahoo Finance (fuente de datos bursátiles), Docker (contenerización), Amazon Web Services — AWS (nube pública para el despliegue), GitHub (repositorio de código y control de versiones).

### Estructura del proyecto

```
stock-market/
├── app.py                # aplicación Flask (rutas y renderizado)
├── read_value_yf.py      # lógica de consulta con yfinance
├── requirements.txt      # dependencias (flask, yfinance)
├── Dockerfile            # definición de la imagen Docker
├── .dockerignore         # archivos excluidos del contexto de build
├── templates/
│   └── index.html        # vista HTML (formulario + resultados)
└── static/
    └── style.css         # estilos de la interfaz
```

### Demostración

- **URL pública:** _pendiente de despliegue en AWS_
- **Repositorio de código:** https://github.com/jecastros24/coding-cd-act7
