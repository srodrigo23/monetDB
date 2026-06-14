# monetDB

## Ejemplo de uso monetDB
base de datos por columna.

Comandos:

* Para instalar :
  ```
  shell> brew install monetdb
  ```
* Crear directorio para almacenar la granja de datos:
  ```
  shell> monetdbd create <farm_path>
  ```
* Obtener información sobre el contenedor
  ```
  shell> monetdbd get all <farm_path>
  ```
* Lanzar la ejecución de monetDB en el almacén
  ```
  shell> monetdbd start <farm_path>
  ```
* Crear la base de datos del almacén
  ```
  shell> monetdb create <db_name>
  ```
* Iniciar la base de datos del almacén
  ```
  shell> monetdb start <db_name>
  ```
* Obtener información sobre la execución del servidor
  ```
  shell> monetdb -p500000 status
  ```
* Activar el servidor para permitir registros
  ```
  shell> monetdb release <db_name>
  ```
* Ingresar al shell de la base de datos
  ```
  shell> mclient -u monetdb -d <db_name>
  ```
* Parar la ejecución del servidor
  ```
  shell> monetdb stop <db_name>
  ```
* Ejecutar script de llenado de datos en la BD
  ```
  shell> mclient -u voc -d voc <path_sql_file>
  ```
