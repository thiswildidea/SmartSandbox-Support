# SmartSandbox
Guía del usuario de SmartSandbox · El contenido cambia automáticamente con el idioma de la interfaz

*[English](help-en-US.md) · [Čeština](help-cs.md) · [Deutsch](help-de.md) · [Español](help-es.md) · [Français](help-fr.md) · [Italiano](help-it.md) · [日本語](help-ja.md) · [한국어](help-ko.md) · [Polski](help-pl.md) · [Português (Brasil)](help-pt-BR.md) · [Русский](help-ru.md) · [Türkçe](help-tr.md) · [简体中文](help-zh-Hans.md) · [繁體中文](help-zh-Hant.md)*


## inicio rápido
- Objeto de trama
  - Seleccione la flecha, ruta, área, texto o marca en la barra de herramientas y luego haga clic en el mapa cuando se le solicite para completar el dibujo.
- Cambiar vista
  - Utilice "Ver" para cambiar entre 2D/3D/pantalla dividida; En 3D, puedes ajustar el terreno, la iluminación y el clima.
- Mesa de corte de arena
  - Abra el "Sandbox físico", corte el rango del mapa actual en una escena 3D parcial y ajuste el factor de exageración y el estilo base.
- Deducción de juego
  - Establezca el período del objeto y los fotogramas clave de la lente en la línea de tiempo, haga clic en el botón de reproducción o presione la barra espaciadora para iniciar la deducción.

![Descripción general de la interfaz](media/overview.png)


## Descripción general de la interfaz
La ventana está dividida en cinco partes de arriba a abajo. Familiarizarse con ellos puede ayudarle a completar el trazado y la deducción más rápido.
- Barra de título: ícono de la aplicación, página Anterior/Inicio/Siguiente, Configuración, Ayuda y botón de actualización que solo aparece cuando hay una nueva versión disponible.
- Barra de herramientas: Archivo, Deshacer y Rehacer, Herramientas de dibujo, Línea de tiempo, Presentación, Posicionamiento, Sandbox y Entorno.
- Espacio de trabajo del mapa: mapa 2D en la parte superior y escena 3D en la parte inferior. Puede utilizar "Ver" para cambiar a pantalla única o pantalla dividida.
- Panel de propiedades derecho y línea de tiempo: edite las propiedades después de seleccionar un objeto; la línea de tiempo controla el período de aparición del objeto y los fotogramas clave de la lente.

## Revisión rápida de la barra de herramientas
La siguiente imagen muestra la barra de herramientas en la parte superior de la aplicación. La tabla presenta cada icono en orden de izquierda a derecha; para herramientas de dibujo, haga clic en el mapa cuando se le solicite elegir un punto, presione Esc para cancelar y presione Entrar para finalizar.

![Revisión rápida de la barra de herramientas](media/toolbar.png)

### Archivos y datos
- Archivo
  - Nuevo, abrir, guardar, importar y exportar
- Guardar / Deshacer / Rehacer
  - Guarde la zona de pruebas actual; Deshacer o restaurar la operación anterior (Ctrl+S / Ctrl+Z / Ctrl+Y).

### herramientas de dibujo
- Seleccionar
  - Seleccione y mueva el objeto; presione Eliminar para eliminar el objeto seleccionado.
- flecha
  - Haga clic primero en la cola de la flecha y luego en la punta de la flecha, que es adecuada para indicar la dirección de acción unidireccional.
  - Haga clic en más de 3 puntos de control en secuencia para dibujar un camino curvo.
- cola de milano / pinza
  - Utilice múltiples puntos de control para dibujar flechas especiales para expresar significados tácticos como cerco y flanqueo.
- ruta
  - Haga clic en varios puntos en secuencia para formar una polilínea, adecuada para representar rutas de viaje y líneas de suministro.
- zona
  - Haga clic en más de 3 vértices para formar una cara, que se utiliza para marcar el área de responsabilidad, alcance o situación.
- texto
  - Haga clic para colocar la etiqueta en el mapa y el contenido y el estilo del texto se podrán modificar en el panel derecho.
- marca
  - Haga clic para colocar una marca de punto y cambiar el estilo del icono de la biblioteca de símbolos.
- Pista GPX
  - Importe archivos GPX y superponga trayectorias recopiladas externamente en el mapa.

### Cronograma y deducción
- línea de tiempo
  - Muestre u oculte la línea de tiempo de deducción y establezca períodos de objetos y fotogramas clave de toma.
- Presentación
  - Reproduzca la deducción en pantalla completa, adecuada para informes y presentaciones.

### Vistas y escenas
- Posicionamiento
  - El menú de posicionamiento proporciona tres métodos: obtener la ubicación del dispositivo, ingresar coordenadas de latitud y longitud y buscar por nombre de lugar (servicio gratuito, no se requiere clave API).
- mesa de arena
  - Abra el "Sandbox físico", corte el rango del mapa actual en una escena 3D parcial y ajuste el factor de exageración y el estilo base.
- Entorno
  - Ajuste la iluminación, las sombras y el clima en escenas 3D.
- mapa base
  - Cambie entre terreno, imágenes, calles, mapas base oscuros o personalizados.
- modo de visualización
  - Utilice "Ver" para cambiar entre 2D/3D/pantalla dividida; En 3D, puedes ajustar el terreno, la iluminación y el clima.

![herramientas de dibujo](media/draw.png)


## Tres métodos de posicionamiento
- Ubicación del dispositivo
  - Obtenga la ubicación actual y acceda al servicio de posicionamiento del sistema. La primera vez que lo use, deberá autorizar el permiso de ubicación.
- Posicionamiento coordinado
  - Ingrese la latitud y longitud para saltar al objetivo, o cambie al modo de colocación de marcador para crear un marcador en las coordenadas especificadas.
- Posicionamiento del nombre del lugar
  - Ingrese el nombre de un lugar para buscar y saltar; La búsqueda de nombres de lugares depende de los servicios de ArcGIS y requiere una conexión de red disponible.

![Tres métodos de posicionamiento](media/locate.png)


## Vistas y escenas
Presione la tecla V para recorrer mapas 2D, escenas 3D y vistas de pantalla dividida; Los rangos de la cámara en ambos lados permanecen sincronizados cuando se divide la pantalla.
- mapa 2D
- escena 3D
- Vista de pantalla dividida
La escena 3D admite relieves del terreno, imágenes y mapas de calles; El paso y la orientación de la cámara se pueden ajustar en el área de visualización de posición de la barra de herramientas.

## Mesa de arena física
La mesa de arena corta el rango del mapa 2D actual en una escena 3D parcial, lo que facilita la observación de la relación espacial entre el terreno y el trazado.
- Cambiar: después de encenderlo, la zona de pruebas se genera de acuerdo con el rango del mapa actual; cambiar el rango puede volver a recortarlo. Exageración del terreno: amplifica las diferencias de elevación de 1 a 5 veces.
- Base: Las paredes laterales se pueden mostrar y seleccionar el color; El color de fondo se utiliza para resaltar la trama. Después del ajuste, la barra de estado mostrará la elevación del centro de la mesa de arena para una fácil verificación.
- Nota: Al cambiar la zona de pruebas se reconstruirá la escena 3D y es posible que sea necesario realinear la cámara.

![Mesa de arena física](media/table.png)


## medio ambiente y clima
- Iluminación: establece la fecha y la hora, y la posición del sol cambia con la fecha y la hora; puedes activar sombras y ajustar la intensidad, y establecer animaciones de períodos de tiempo.
- Clima: cinco efectos: soleado, nublado, lluvia, nieve, niebla, intensidad regulable. La escena global en 3D utiliza el clima nativo; La zona de pruebas física se simula mediante superposición de pantalla.
- El clima y la iluminación solo afectan el paisaje de la escena y no cambiarán los datos del trazado ni la ubicación geográfica.

## Cronograma y deducción
- Período del objeto: Después de seleccionar el objeto, establezca la hora de inicio y finalización. Durante la reproducción, el objeto aparecerá u ocultará según el período establecido.
- Fotogramas clave de la lente: registre la posición, el tono y la orientación de la lente en un momento específico y realice una transición automática y suave entre fotogramas clave durante la reproducción.
- Para reproducir/pausar, presione la barra espaciadora; el botón de parada vuelve al punto de partida; "Demostración" se reproduce en modo de pantalla completa, adecuado para presentaciones.

![Cronograma y deducción](media/timeline.png)


## Archivos y datos
- Cree uno nuevo para borrar el entorno limitado actual; abrir y cargar un proyecto guardado; guardar (Ctrl+S) para escribir los objetos de trazado, la zona de pruebas y la configuración del entorno en un archivo local.
- Admite la importación de archivos de trayectoria GPX; los datos se guardan localmente y no se cargarán automáticamente en el servidor.

## Se requiere suscripción
La suscripción mensual de SmartSandbox incluye: guardar y abrir sandbox, maquetas de impresión y grabación de vídeo. Suscríbete para seguir usando esta función.
- Sin suscripción, la marca de agua no se puede desactivar y permanece al máximo. Suscríbete para desactivarla o atenuarla.
- Microsoft Store no está disponible ahora (versión de desarrollo o aún no publicada). Instala la versión de la tienda e inténtalo de nuevo.
- Suscripción activada
- La suscripción no se completó. Inténtalo más tarde.

## Configuración y personalización
Haga clic en el engranaje en la barra de título para ingresar a la configuración: puede cambiar el idioma y el tema de la interfaz, configurar marcas de agua, configurar íconos de inicio y bandeja, y ver información de diagnóstico.
El cambio de idioma y tema tiene efecto inmediatamente; El texto de la interfaz (incluida esta página) cambiará según el idioma seleccionado.

![Configuración y personalización](media/settings.png)


## Teclas de acceso directo
- Ctrl + Z
  - Deshacer la acción anterior
- Ctrl + Y
  - Rehacer una acción deshecha
- Ctrl + S
  - Guardar proyecto actual
- Delete
  - Eliminar objetos seleccionados
- R
  - Dirección de flecha inversa
- Enter
  - Finalizar dibujo actual
- Esc
  - Cancelar dibujo o selección
- Space
  - Deducción de reproducción/pausa
- V
  - Recorrer las vistas

## Preguntas frecuentes

### ¿Los mapas se cargan lentamente por primera vez?
Es normal descargar el mapa base y los datos del terreno al iniciar por primera vez; se acelerará significativamente después de eso.

### ¿No se puede mostrar la búsqueda por nombre de lugar o el mapa base?
Verifique la conexión de red; Tanto las búsquedas de mapas base como de nombres de lugares utilizan servicios gratuitos en la red pública y no requieren la configuración de una clave API.

### ¿No ves el cambio después del ajuste de exageración del terreno?
Confirme que la mesa de arena esté encendida; La exageración actúa sobre los mosaicos de elevación y el cambio en las áreas planas no es obvio. El valor de elevación en la barra de estado se puede utilizar para verificación.

### ¿El efecto del clima en la caja de arena no es obvio?
La mesa de arena es una escena local, el clima local no está disponible y las imágenes del clima se simulan de manera superpuesta; Puedes intentar aumentar la intensidad.

### ¿Por qué no hay ningún botón de actualización en la barra de título?
Sólo aparecerá si la tienda de aplicaciones detecta una nueva versión; el botón estará oculto si la última versión ya está disponible.

![ayuda](media/help.png)


---
[Support home](../index.md) · [隐私政策](../privacy.md)
