# Debajo de la bandera

El juego y el proyecto están cifrados con AES-256-GCM. La página necesita el enlace completo con su fragmento. Quien tenga ese enlace puede abrir el juego y recuperar los archivos. No lo compartas en incidencias ni commits.

La edición principal es 3D. Para abrir la clásica añade `?2d` antes de la almohadilla.

## Recuperar las fuentes

Con Python 3 y el paquete `cryptography`, ejecuta `python regalo.py abrir` en la raíz e introduce el enlace en el indicador oculto. Descomprime el archivo proyecto.zip fuera del repositorio. Contiene las instrucciones, ilustraciones y fuentes de ambas ediciones. No guardes archivos descifrados en un repositorio público.

GitHub Pages sirve la carpeta docs. El navegador descifra la edición elegida localmente. La clave no se incluye en la petición HTTP. Conserva una copia privada del enlace, ya que el repositorio no permite recuperar una clave perdida.
