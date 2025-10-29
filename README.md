# 🍽️ Sistema de Recomendación de Restaurantes en Chile

## 📖 Descripción general

El presente proyecto corresponde al desarrollo de un **Sistema de Recomendación de Restaurantes en Chile**, cuyo propósito es sugerir al usuario los establecimientos gastronómicos más adecuados de acuerdo con sus preferencias.  
El sistema fue diseñado para **razonar bajo incertidumbre epistémica**, utilizando heurísticas que permiten ofrecer recomendaciones coherentes aun cuando la información de entrada sea incompleta o imprecisa.

La implementación se llevó a cabo en el lenguaje **Python**, empleando un entorno **Jupyter Notebook** con componentes interactivos proporcionados por la librería `ipywidgets`.

---

## ⚙️ Requisitos de ejecución

Para ejecutar correctamente el proyecto, se requiere tener instalado **Python 3.10 o superior** junto con las siguientes librerías:

```bash
pip install pandas numpy ipywidgets

En caso de utilizar el Jupyter Notebook clásico, se recomienda la versión 6.5.4 para un funcionamiento óptimo:

pip install notebook==6.5.4

## ▶️ Instrucciones de uso

Iniciar el entorno de Jupyter Notebook con alguno de los siguientes comandos:

jupyter notebook


o bien:

jupyter tree


Abrir el archivo gadgetrestaurante.ipynb.

Ejecutar todas las celdas del notebook:
Desde el menú superior → Kernel > Restart & Run All.

Utilizar la interfaz gráfica para seleccionar:

Ciudad

Tipo de cocina

Rango de precios (1 a 4)

Presionar el botón “Buscar”.
Las recomendaciones se mostrarán directamente debajo del botón en una tabla interactiva.
